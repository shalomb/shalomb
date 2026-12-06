#!/usr/bin/env python3
"""CV Builder Toolkit — pure-Python compiler, multi-view emitter, and verification gates.

One canonical YAML career store (`cv/source/`) -> multiple tailored views:
  - cv.md + cv.html / index.html  (public British CV for shalomb.id/cv/, fast zero-Pandoc HTML)
  - linkedin-raw.md               (paste-ready plain-text LinkedIn view)
  - linkedin-sync.html            (local one-click copy & deep-link sync dashboard, gitignored)
  - applications/<req>/           (bespoke CV + 4-beat Story Spine cover note, gitignored)

Zero template-engine dependencies (Python stdlib + PyYAML). Inspired by docs-system's
declarative view manifests, document workspaces, story spines, and P13 zero-leak gates.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path
from typing import Any

import yaml

CV_DIR = Path(__file__).resolve().parent.parent
SOURCE_DIR = CV_DIR / "source"
VIEWS_DIR = CV_DIR / "views"
APPS_DIR = CV_DIR / "applications"

# ---------------------------------------------------------------------------
# Loading & merging
# ---------------------------------------------------------------------------


def load_yaml(path: Path) -> dict[str, Any]:
    if not path.exists():
        sys.exit(f"error: missing file {path}")
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        sys.exit(f"error: expected YAML mapping in {path}")
    return data


def load_store(*, include_private: bool = False) -> dict[str, Any]:
    store = {
        "profile": load_yaml(SOURCE_DIR / "profile.yaml"),
        "career": load_yaml(SOURCE_DIR / "career.yaml"),
        "credentials": load_yaml(SOURCE_DIR / "credentials.yaml"),
        "private": {},
    }
    private_path = Path(
        os.environ.get("CV_PRIVATE_SOURCE", str(SOURCE_DIR / "private.local.yaml"))
    )
    if private_path.exists():
        store["private"] = load_yaml(private_path)
    if include_private and store["private"]:
        _apply_private_overlay(store)
    return store


def _apply_private_overlay(store: dict[str, Any]) -> None:
    priv = store["private"]
    overrides: dict[str, dict[str, Any]] = priv.get("bullet_overrides", {}) or {}
    extra_bullets: dict[str, list[dict[str, Any]]] = priv.get("extra_bullets", {}) or {}
    for company in store["career"].get("companies", []):
        for role in company.get("roles", []):
            for bullet in role.get("bullets", []):
                ov = overrides.get(bullet["id"])
                if ov:
                    bullet.update(ov)
            extras = extra_bullets.get(role["id"], [])
            if extras:
                role["bullets"].extend(dict(b) for b in extras)


def git_build_id() -> str:
    env_id = os.environ.get("BUILD_ID")
    if env_id:
        return env_id
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=CV_DIR,
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        if out:
            return out
    except Exception:
        pass
    return "dev"


# ---------------------------------------------------------------------------
# Text helpers (Markdown -> plain text & inline Markdown -> HTML)
# ---------------------------------------------------------------------------

_MD_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
_MD_CODE_RE = re.compile(r"`([^`]+)`")
_MD_BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")
_MD_ITALIC_RE = re.compile(r"(?<!\*)\*([^*]+)\*(?!\*)")


def strip_markdown(text: str) -> str:
    """Convert inline CV Markdown to plain LinkedIn-safe text."""
    s = _MD_LINK_RE.sub(r"\1", text)
    s = _MD_CODE_RE.sub(r"\1", s)
    s = _MD_BOLD_RE.sub(r"\1", s)
    s = _MD_ITALIC_RE.sub(r"\1", s)
    return s


def inline_md_to_html(text: str) -> str:
    """Render minimal inline Markdown (links, code, bold, italic) to escaped HTML."""
    tokens: list[str] = []

    def stash(fragment: str) -> str:
        idx = len(tokens)
        tokens.append(fragment)
        return f"\x00TOK{idx}\x00"

    def repl_code(m: re.Match[str]) -> str:
        return stash(f"<code>{html.escape(m.group(1))}</code>")

    def repl_link(m: re.Match[str]) -> str:
        label = inline_md_to_html(m.group(1))
        href = html.escape(m.group(2), quote=True)
        return stash(f'<a href="{href}">{label}</a>')

    s = _MD_CODE_RE.sub(repl_code, text)
    s = _MD_LINK_RE.sub(repl_link, s)
    s = html.escape(s)
    s = _MD_BOLD_RE.sub(r"<strong>\1</strong>", s)
    s = _MD_ITALIC_RE.sub(r"<em>\1</em>", s)
    for idx, frag in enumerate(tokens):
        s = s.replace(f"\x00TOK{idx}\x00", frag)
    return s


def slugify(heading: str) -> str:
    s = heading.lower()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[\s_]+", "-", s.strip())
    return s


def wrap_yaml_folded(text: str, width: int = 76, indent: str = "  ") -> str:
    words = text.split()
    lines: list[str] = []
    cur: list[str] = []
    cur_len = 0
    for w in words:
        add = len(w) + (1 if cur else 0)
        if cur and cur_len + add > width:
            lines.append(indent + " ".join(cur))
            cur = [w]
            cur_len = len(w)
        else:
            cur.append(w)
            cur_len += add
    if cur:
        lines.append(indent + " ".join(cur))
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Role / bullet selection shared across CV views & bespoke packs
# ---------------------------------------------------------------------------


def select_experience(
    career: dict[str, Any],
    role_specs: list[dict[str, Any]] | None = None,
    include_tags: list[str] | None = None,
) -> list[dict[str, Any]]:
    """Return filtered companies -> roles -> bullets preserving requested order."""
    if not role_specs and not include_tags:
        return career["companies"]

    # Map role_id -> (company, role)
    role_index: dict[str, tuple[dict[str, Any], dict[str, Any]]] = {}
    for company in career["companies"]:
        for role in company["roles"]:
            role_index[role["id"]] = (company, role)

    if role_specs:
        grouped: dict[str, dict[str, Any]] = {}
        order: list[str] = []
        for spec in role_specs:
            rid = spec["id"]
            if rid not in role_index:
                sys.exit(f"error: unknown role id {rid!r} in view/pack")
            comp, role = role_index[rid]
            bullets = list(role["bullets"])
            if "bullet_ids" in spec:
                bmap = {b["id"]: b for b in bullets}
                picked = []
                for bid in spec["bullet_ids"]:
                    if bid not in bmap:
                        sys.exit(f"error: unknown bullet id {bid!r} in role {rid!r}")
                    picked.append(bmap[bid])
                bullets = picked
            elif "tags" in spec:
                want = set(spec["tags"])
                bullets = [b for b in bullets if want.intersection(b.get("tags", []))]

            role_copy = dict(role)
            role_copy["bullets"] = bullets
            if "title" in spec:
                role_copy["title"] = spec["title"]
            cid = comp["id"]
            if cid not in grouped:
                c_copy = dict(comp)
                c_copy["roles"] = []
                grouped[cid] = c_copy
                order.append(cid)
            grouped[cid]["roles"].append(role_copy)
        return [grouped[cid] for cid in order]

    want_tags = set(include_tags or [])
    result = []
    for comp in career["companies"]:
        roles_out = []
        for role in comp["roles"]:
            bullets = [
                b for b in role["bullets"] if want_tags.intersection(b.get("tags", []))
            ]
            if bullets:
                r_copy = dict(role)
                r_copy["bullets"] = bullets
                roles_out.append(r_copy)
        if roles_out:
            c_copy = dict(comp)
            c_copy["roles"] = roles_out
            result.append(c_copy)
    return result


def cv_shown(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Drop items marked `cv_hide: true`; they stay in the LinkedIn export."""
    return [x for x in items if not x.get("cv_hide", False)]


# ---------------------------------------------------------------------------
# CV Markdown emitter (cv.md and bespoke cv-<req>.md)
# ---------------------------------------------------------------------------


def build_author_line(
    profile: dict[str, Any],
    private: dict[str, Any],
    *,
    location_in_header: bool = False,
    include_phone: bool = False,
) -> str:
    parts: list[str] = []
    if location_in_header:
        parts.append(private.get("identity", {}).get("location") or profile["location"])
    for link in profile["header_links"]:
        parts.append(f"[{link['label']}]({link['url']})")
    if include_phone:
        phone = private.get("identity", {}).get("phone")
        if phone:
            parts.append(phone)
    return " ◦ ".join(parts)


def render_cv_markdown(store: dict[str, Any], view: dict[str, Any]) -> str:
    profile = store["profile"]
    creds = store["credentials"]
    private = store["private"]
    sections = set(
        view.get(
            "include_sections",
            [
                "pillars",
                "experience",
                "education",
                "skills",
                "qualifications",
                "recommendations",
                "profiles",
                "hobbies",
                "pgp_stamp",
            ],
        )
    )
    bold_leads = bool(view.get("bold_leads", False))
    author_line = build_author_line(
        profile,
        private,
        location_in_header=bool(view.get("location_in_header", False)),
        include_phone=bool(view.get("include_phone", False)),
    )

    lines: list[str] = [
        "---",
        f"title: {profile['name']}",
        f"pagetitle: {profile['pagetitle']}",
        f'author: "{author_line}"',
        "abstract: >",
        wrap_yaml_folded(view["abstract"]),
        "---",
        "",
        f"# {profile['name']}",
        "",
        f"*{view.get('tagline', 'Principal Platform Engineer & Solutions Architect')}*",
        "",
        f"{private.get('identity', {}).get('location') or profile['location']} ◦ {author_line}",
        "",
    ]

    if view.get("masthead_facts"):
        for f in view["masthead_facts"]:
            lines.append(f"- {f['label']}: {f['value']}")
        lines.append("")

    lines.append(view["abstract"])
    lines.append("")

    if "pillars" in sections and view.get("pillars"):
        lines.append(f"## {view.get('pillars_heading', 'Core Capabilities')}")
        lines.append("")
        for p in view["pillars"]:
            if bold_leads:
                lines.append(f"- **{p['label']}:** {p['text']}")
            else:
                lines.append(f"- {p['label']}: {p['text']}")
        lines.append("")

    if "experience" in sections:
        lines.append("## Professional Experience")
        lines.append("")
        companies = select_experience(
            store["career"],
            role_specs=view.get("roles"),
            include_tags=view.get("include_tags"),
        )
        for comp in companies:
            if comp.get("url"):
                lines.append(f"### [{comp['name']}]({comp['url']})")
            else:
                lines.append(f"### {comp['name']}")
            lines.append("")
            lines.append(f"{comp['location']} ◦ {comp['industry']}")
            lines.append("")
            if comp.get("summary"):
                lines.append(comp["summary"])
                lines.append("")
            for role in comp["roles"]:
                lines.append(f"#### {role['title']}")
                lines.append("")
                lines.append(f"*{role['start']} – {role['end']}*")
                lines.append("")
                for b in role["bullets"]:
                    lead = b.get("lead")
                    if bold_leads and lead:
                        lines.append(f"- **{lead}:** {b['cv']}")
                    else:
                        lines.append(f"- {b['cv']}")
                lines.append("")
                if role.get("skills") and view.get("role_skills", True):
                    lines.append(f"*Skills:* {', '.join(role['skills'])}")
                    lines.append("")

    if "open_source" in sections and creds.get("open_source"):
        lines.append("## Selected Open Source")
        lines.append("")
        for repo in cv_shown(creds["open_source"]):
            if repo.get("url"):
                lines.append(f"- [{repo['name']}]({repo['url']}) ({repo['stack']}): {repo['summary']}")
            else:
                lines.append(f"- {repo['name']} ({repo['stack']}): {repo['summary']}")
        lines.append("")

    if "skills" in sections:
        lines.append("## Skills")
        lines.append("")
        for grp in creds["skills_groups"]:
            lines.append(f"### {grp['heading']}")
            lines.append("")
            lines.append(grp["body"])
            lines.append("")
        if creds.get("skills_footer"):
            lines.append(creds["skills_footer"])
            lines.append("")

    if "education" in sections:
        lines.append("## Education")
        lines.append("")
        for ed in creds["education"]:
            lines.append(f"### {ed['degree']}")
            lines.append("")
            inst = f"[{ed['institution']}]({ed['url']})" if ed.get("url") else ed["institution"]
            lines.append(f"*{ed['start']} – {ed['end']}* ◦ {inst}, {ed['location']}")
            lines.append("")

    if "languages" in sections and profile.get("languages"):
        lines.append("## Languages")
        lines.append("")
        lang_str = " · ".join(f"{l['name']} ({l['proficiency']})" for l in profile["languages"])
        lines.append(lang_str)
        lines.append("")

    if "qualifications" in sections:
        lines.append("## Certifications and Selected Training")
        lines.append("")
        for qgrp in creds["qualifications"]:
            lines.append(f"### {qgrp['group']}")
            lines.append("")
            for item in cv_shown(qgrp["items"]):
                prefix = f"{item['prefix']} " if item.get("prefix") else ""
                title = f"[{item['title']}]({item['url']})" if item.get("url") else item["title"]
                lines.append(f"- {prefix}{title}, {item['date']}")
            lines.append("")

    if "recommendations" in sections:
        lines.append("## Professional Recommendations")
        lines.append("")
        for rec in cv_shown(creds["recommendations"]):
            lines.append(f'> "{rec["quote"]}"')
            lines.append(">")
            lines.append(f"> {rec['author']}")
            lines.append("")
        lines.append(
            f"[View all recommendations on LinkedIn]({profile['linkedin_recommendations_url']})"
        )
        lines.append("")

    if "profiles" in sections:
        lines.append("## Professional Profiles")
        lines.append("")
        prof_lines = [f"[{p['label']}]({p['url']})" for p in profile["profiles"]]
        lines.append(" · ".join(prof_lines))
        lines.append("")

    if "hobbies" in sections:
        lines.append("## Interests")
        lines.append("")
        lines.append(creds["hobbies"]["prose"])
        lines.append("")
        lines.append(creds["hobbies"]["tagline"])
        lines.append("")

    if "pgp_stamp" in sections and profile.get("pgp_fingerprint"):
        lines.append(f"<!-- Verified: {profile['pgp_fingerprint']} -->")

    return "\n".join(lines).rstrip() + "\n"


# ---------------------------------------------------------------------------
# Fast zero-Pandoc CV HTML emitter (matches cv/default.html5 + style.css)
# ---------------------------------------------------------------------------


def path_sketch_svg(points: list[dict]) -> str:
    """Tiny inline SVG 'golden path': a winding dotted line with one milestone per
    employer, newest at the top. Purely decorative on screen; text alternative given."""
    if not points:
        return ""
    step, top, w = 30, 12, 196
    h = top * 2 + step * (len(points) - 1)
    xs = [16 if i % 2 == 0 else 30 for i in range(len(points))]
    ys = [top + i * step for i in range(len(points))]
    d = f"M{xs[0]},{ys[0]}"
    for i in range(1, len(points)):
        my = (ys[i - 1] + ys[i]) / 2
        d += f" C{xs[i-1]},{my} {xs[i]},{my} {xs[i]},{ys[i]}"
    marks = []
    for i, (pt, x, y) in enumerate(zip(points, xs, ys)):
        cls = "now" if i == 0 else "stop"
        marks.append(
            f'<circle class="{cls}" cx="{x}" cy="{y}" r="{4.5 if i == 0 else 3.5}"/>'
            f'<text x="46" y="{y + 4}"><tspan class="yr">{html.escape(str(pt["year"]))}</tspan>'
            f' {html.escape(pt["label"])}</text>'
        )
    label = "Career path: " + ", ".join(f'{p["label"]} ({p["year"]})' for p in points)
    return (
        f'<figure class="path-sketch"><svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{html.escape(label, quote=True)}">'
        f'<path class="trail" d="{d}"/>{"".join(marks)}</svg>'
        '<figcaption>the path so far</figcaption></figure>'
    )


def verify_snippet_html(identity_url: str) -> str:
    """Copyable one-liner that fetches id.json and shows the OpenPGP block, so a
    reader can match the fingerprint in the footer. Works without JS (selectable)."""
    if not identity_url:
        return ""
    cmd = f"curl -sL {identity_url} | jq .openpgp"
    # Break only after '/' and before the pipe, never mid-word.
    url_shown = "/<wbr>".join(html.escape(part) for part in identity_url.split("/"))
    shown = (
        f'<span class="nw">curl -sL</span> {url_shown} '
        '<span class="nw">| jq .openpgp</span>'
    )
    return (
        '<div class="verify-me">'
        '<span class="verify-label">verify me</span>'
        '<button class="verify-copy" type="button" data-copy="verify-cmd" hidden>Copy</button>'
        f'<code id="verify-cmd" data-cmd="{html.escape(cmd, quote=True)}">{shown}</code>'
        "</div>"
    )

_DESK_SCRIPT = """<script data-cfasync="false">
// Optional extras. The page works without them: the rail is a plain list of links.
(function () {
  var root = document.documentElement;
  var tbtn = document.getElementById('theme-toggle');
  if (tbtn) {
    var modes = ['auto', 'light', 'dark'];
    var themeLabels = { auto: 'Theme: Auto', light: 'Theme: Light', dark: 'Theme: Dark' };
    var saved = localStorage.getItem('cv-theme') || 'auto';
    var idx = Math.max(0, modes.indexOf(saved));
    function applyTheme(m) {
      if (m === 'auto') root.removeAttribute('data-theme');
      else root.setAttribute('data-theme', m);
      tbtn.textContent = themeLabels[m];
    }
    applyTheme(modes[idx]);
    tbtn.addEventListener('click', function () {
      idx = (idx + 1) % modes.length;
      localStorage.setItem('cv-theme', modes[idx]);
      applyTheme(modes[idx]);
    });
  }

  document.querySelectorAll('[data-copy]').forEach(function (b) {
    if (!navigator.clipboard) return;
    b.hidden = false;
    b.addEventListener('click', function () {
      var src = document.getElementById(b.getAttribute('data-copy'));
      navigator.clipboard.writeText(src.getAttribute('data-cmd') || src.textContent).then(function () {
        b.textContent = 'Copied';
        setTimeout(function () { b.textContent = 'Copy'; }, 1500);
      });
    });
  });

  var toc = document.getElementById('TOC');
  var keys = document.getElementById('keys');
  if (!toc) return;
  var labels = {
    'what-i-do': 'What I do',
    'core-capabilities': 'Capabilities',
    'professional-experience': 'Experience',
    'selected-open-source': 'Open source',
    'technical-skills': 'Skills',
    'skills': 'Skills',
    'education': 'Education',
    'languages': 'Languages',
    'certifications-and-selected-training': 'Certifications',
    'training-and-qualifications': 'Training',
    'professional-recommendations': 'Recommendations',
    'professional-profiles': 'Profiles',
    'interests': 'Interests',
    'hobbies-and-interests': 'Interests'
  };
  var links = [].slice.call(toc.querySelectorAll('a'));
  var secs = links.map(function (a) {
    var id = a.getAttribute('href').slice(1);
    if (labels[id]) { a.title = a.textContent; a.textContent = labels[id]; }
    return document.getElementById(id);
  });
  function current() {
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) return secs.length - 1;
    var c = 0;
    secs.forEach(function (s, i) { if (s && s.getBoundingClientRect().top < window.innerHeight * 0.4) c = i; });
    return c;
  }
  function paint() {
    var c = current();
    links.forEach(function (a, i) {
      a.parentNode.classList.toggle('on', i === c);
      a.parentNode.classList.toggle('done', i < c);
      if (i === c) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
    });
  }
  window.addEventListener('scroll', paint, { passive: true });
  window.addEventListener('resize', paint);
  paint();
  var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.addEventListener('keydown', function (e) {
    if (e.ctrlKey || e.metaKey || e.altKey || /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) return;
    if (e.key === 'j' || e.key === 'k') {
      var c = current();
      if (e.key === 'k' && c === 0) { window.scrollTo({ top: 0, behavior: calm ? 'auto' : 'smooth' }); return; }
      var n = Math.max(0, Math.min(secs.length - 1, c + (e.key === 'j' ? 1 : -1)));
      secs[n].scrollIntoView({ behavior: calm ? 'auto' : 'smooth' });
      e.preventDefault();
    } else if (e.key === '?') {
      keys.hidden = !keys.hidden;
    } else if (e.key === 'Escape') {
      keys.hidden = true;
    }
  });
})();
</script>"""


def render_cv_html(
    store: dict[str, Any],
    view: dict[str, Any],
    *,
    build_id: str,
    css_href: str = "style.css",
    pdf_href: str = "cv.pdf",
    md_href: str = "cv.md",
    include_desk: bool = True,
) -> str:
    """Fast pure-Python Broadsheet Serif HTML5 emitter (~15ms, zero Pandoc)."""
    profile = store["profile"]
    creds = store["credentials"]
    private = store["private"]
    sections_on = set(
        view.get(
            "include_sections",
            [
                "pillars",
                "experience",
                "open_source",
                "skills",
                "education",
                "languages",
                "qualifications",
                "recommendations",
                "profiles",
                "hobbies",
                "pgp_stamp",
            ],
        )
    )
    bold_leads = bool(view.get("bold_leads", False))
    tagline = view.get("tagline", "Principal Platform Engineer & Solutions Architect")
    seo_desc = view.get(
        "seo_description",
        f"{profile['name']} — {tagline}. Regulated AWS, Terraform, Kubernetes, Go, Python, and DevSecOps.",
    )
    masthead_facts = view.get("masthead_facts", [])
    loc = private.get("identity", {}).get("location") or profile["location"]

    toc_entries: list[tuple[str, str]] = []
    body_sections: list[str] = []

    def add_section(heading: str, inner_html: str) -> None:
        sid = slugify(heading)
        toc_entries.append((sid, heading))
        body_sections.append(
            f'<section id="{sid}">\n<h2>{html.escape(heading)}</h2>\n{inner_html}\n</section>'
        )

    if "pillars" in sections_on and view.get("pillars"):
        cards = []
        for p in view["pillars"]:
            cards.append(
                f'<div class="pillar-card"><h3>{html.escape(p["label"])}</h3>'
                f'<p>{inline_md_to_html(p["text"])}</p></div>'
            )
        add_section(
            view.get("pillars_heading", "Core Capabilities"),
            '<div class="pillars-grid">\n' + "\n".join(cards) + "\n</div>",
        )

    if "experience" in sections_on:
        companies = select_experience(
            store["career"],
            role_specs=view.get("roles"),
            include_tags=view.get("include_tags"),
        )
        comp_blocks: list[str] = []
        for comp in companies:
            if comp.get("url"):
                ch3 = f'<h3><a href="{html.escape(comp["url"], quote=True)}">{html.escape(comp["name"])}</a></h3>'
            else:
                ch3 = f"<h3>{html.escape(comp['name'])}</h3>"
            summary = (
                f'<p class="company-summary">{inline_md_to_html(comp["summary"])}</p>'
                if comp.get("summary")
                else ""
            )
            cparts = [
                '<div class="company">',
                '<div class="rail-row">',
                f'<div class="rail-left">{html.escape(comp["location"])}<br>{html.escape(comp["industry"])}</div>',
                f"<div>{ch3}{summary}</div>",
                "</div>",
            ]
            for role in comp["roles"]:
                blis = []
                for b in role["bullets"]:
                    lead = b.get("lead")
                    bhtml = inline_md_to_html(b["cv"])
                    if bold_leads and lead:
                        blis.append(f"<li><strong>{html.escape(lead)}:</strong> {bhtml}</li>")
                    else:
                        blis.append(f"<li>{bhtml}</li>")
                sk_html = ""
                if role.get("skills") and view.get("role_skills", True):
                    sk = ", ".join(inline_md_to_html(s) for s in role["skills"])
                    sk_html = f'<p class="skills-line"><strong>Skills:</strong> {sk}</p>'
                cparts.append(
                    '<div class="role rail-row">'
                    f'<div class="rail-left">{html.escape(role["start"])} –<br>{html.escape(role["end"])}</div>'
                    f'<div><h4>{html.escape(role["title"])}</h4><ul>{"".join(blis)}</ul>{sk_html}</div>'
                    "</div>"
                )
            cparts.append("</div>")
            comp_blocks.append("\n".join(cparts))
        add_section("Professional Experience", "\n".join(comp_blocks))

    if "open_source" in sections_on and creds.get("open_source"):
        oss_blocks = []
        for repo in cv_shown(creds["open_source"]):
            if repo.get("url"):
                title_html = f'<a href="{html.escape(repo["url"], quote=True)}"><strong>{html.escape(repo["name"])}</strong></a>'
            else:
                title_html = f'<strong>{html.escape(repo["name"])}</strong>'
            oss_blocks.append(
                '<div class="rail-row oss-row">'
                f'<div class="rail-left">{title_html}<br>'
                f'<span class="oss-stack">{html.escape(repo["stack"])}</span></div>'
                f'<div><p>{inline_md_to_html(repo["summary"])}</p></div>'
                "</div>"
            )
        add_section("Selected Open Source", "\n".join(oss_blocks))

    if "skills" in sections_on:
        sg_blocks = []
        for grp in creds["skills_groups"]:
            sg_blocks.append(
                '<div class="rail-row skill-row">'
                f'<div class="rail-left">{html.escape(grp["heading"])}</div>'
                f'<div><p>{inline_md_to_html(grp["body"])}</p></div>'
                "</div>"
            )
        if creds.get("skills_footer"):
            sg_blocks.append(
                '<div class="rail-row">'
                '<div class="rail-left"></div>'
                f'<div class="skills-line">{inline_md_to_html(creds["skills_footer"])}</div>'
                "</div>"
            )
        add_section("Skills", "\n".join(sg_blocks))

    if "education" in sections_on:
        ed_blocks = []
        for ed in creds["education"]:
            inst = (
                f'<a href="{html.escape(ed["url"], quote=True)}">{html.escape(ed["institution"])}</a>'
                if ed.get("url")
                else html.escape(ed["institution"])
            )
            ed_blocks.append(
                '<div class="rail-row">'
                f'<div class="rail-left">{html.escape(ed["start"])} – {html.escape(ed["end"])}</div>'
                f'<div><strong>{html.escape(ed["degree"])}</strong><br>{inst}, {html.escape(ed["location"])}</div>'
                "</div>"
            )
        add_section("Education", "\n".join(ed_blocks))

    if "languages" in sections_on and profile.get("languages"):
        lang_html = " · ".join(
            f'<strong>{html.escape(l["name"])}</strong> ({html.escape(l["proficiency"])})'
            for l in profile["languages"]
        )
        add_section("Languages", f"<p>{lang_html}</p>")

    if "qualifications" in sections_on:
        q_blocks = []
        for qgrp in creds["qualifications"]:
            qitems = []
            for item in cv_shown(qgrp["items"]):
                prefix = f"{html.escape(item['prefix'])} " if item.get("prefix") else ""
                title = (
                    f'<a href="{html.escape(item["url"], quote=True)}">{html.escape(item["title"])}</a>'
                    if item.get("url")
                    else html.escape(item["title"])
                )
                qitems.append(
                    f'<li>{prefix}{title} <span class="qual-date">({html.escape(item["date"])})</span></li>'
                )
            q_blocks.append(
                '<div class="rail-row qual-row">'
                f'<div class="rail-left">{html.escape(qgrp["group"])}</div>'
                f'<div><ul>{"".join(qitems)}</ul></div>'
                "</div>"
            )
        add_section("Certifications and Selected Training", "\n".join(q_blocks))

    if "recommendations" in sections_on:
        rec_blocks = []
        for rec in cv_shown(creds["recommendations"]):
            rec_blocks.append(
                "<blockquote>\n"
                f"&ldquo;{html.escape(rec['quote'])}&rdquo;\n"
                f"<footer>— {html.escape(rec['author'])}</footer>\n"
                "</blockquote>"
            )
        rec_blocks.append(
            f'<p><a href="{html.escape(profile["linkedin_recommendations_url"], quote=True)}">View all recommendations on LinkedIn</a></p>'
        )
        add_section("Professional Recommendations", "\n".join(rec_blocks))

    if "profiles" in sections_on:
        links_html = " · ".join(
            f'<a href="{html.escape(p["url"], quote=True)}">{html.escape(p["label"])}</a>'
            for p in profile["profiles"]
        )
        add_section("Professional Profiles", f"<p>{links_html}</p>")

    if "hobbies" in sections_on:
        h_html = (
            f"<p>{inline_md_to_html(creds['hobbies']['prose'])}</p>\n"
            f"<p>{inline_md_to_html(creds['hobbies']['tagline'])}</p>"
        )
        if "pgp_stamp" in sections_on and profile.get("pgp_fingerprint"):
            h_html += f"\n<!-- Verified: {profile['pgp_fingerprint']} -->"
        add_section("Interests", h_html)

    # Masthead right-hand aside (Location, Links, optional Phone, Principal Archi-Engineer facts)
    aside_links = "".join(
        f'<a href="{html.escape(l["url"], quote=True)}">{html.escape(l["label"])}</a>'
        for l in profile["header_links"]
    )
    phone_html = ""
    if view.get("include_phone") and private.get("identity", {}).get("phone"):
        phone_html = f'<div>{html.escape(private["identity"]["phone"])}</div>'
    facts_html = ""
    if masthead_facts:
        f_items = "".join(
            f"<div><dt>{html.escape(f['label'])}</dt><dd>{html.escape(f['value'])}</dd></div>"
            for f in masthead_facts
        )
        facts_html = f'<dl class="masthead-facts">{f_items}</dl>'

    masthead_html = (
        '<header class="masthead">\n'
        "<div>\n"
        f'<h1 class="title">{html.escape(profile["name"])}</h1>\n'
        f'<div class="role-kicker">{html.escape(tagline)}</div>\n'
        f'<div class="abstract"><p>{inline_md_to_html(view["abstract"])}</p></div>\n'
        "</div>\n"
        '<aside class="contact-aside">\n'
        f'<span class="loc">{html.escape(loc)}</span>\n'
        f'<div class="contact-links">{aside_links}{phone_html}</div>\n'
        f"{facts_html}\n"
        f"{path_sketch_svg(view.get('path_sketch') or [])}\n"
        f"{verify_snippet_html(profile.get('identity_url', ''))}\n"
        "</aside>\n"
        "</header>\n"
    )

    desk_bar_html = ""
    prov = view.get("provenance") or {}
    prov_btn = prov_html = ""
    if include_desk and prov.get("body"):
        prov_btn = (
            '  <div class="desk-group">'
            '<button class="desk-btn note" type="button" popovertarget="provenance">'
            f'{html.escape(prov.get("button", "How this CV was created"))}</button>'
            "</div>\n"
        )
        paras = "".join(
            f"<p>{inline_md_to_html(para.strip())}</p>\n"
            for para in prov["body"].split("\n\n")
            if para.strip()
        )
        prov_html = (
            '<div id="provenance" popover role="dialog" aria-labelledby="provenance-title">\n'
            '<button class="close" type="button" popovertarget="provenance" '
            'popovertargetaction="hide" aria-label="Close">&times;</button>\n'
            f'<h2 id="provenance-title">{html.escape(prov.get("title", prov.get("button", "")))}</h2>\n'
            f"{paras}</div>\n"
        )
    toc_html = ""
    stamp_html = ""
    keys_html = ""
    script_html = ""
    if include_desk:
        desk_bar_html = (
            '<aside class="desk-bar" aria-label="Page actions">\n'
            '  <div class="desk-group">'
            f'<a class="desk-btn" href="{html.escape(profile["website"], quote=True)}">&larr; shalomb.id</a>'
            "</div>\n"
            '  <div class="desk-group">\n'
            f'    <a class="desk-btn primary" href="{html.escape(pdf_href, quote=True)}" download="shalom-bhooshi-cv.pdf">Download PDF</a>\n'
            f'    <a class="desk-btn" href="{html.escape(md_href, quote=True)}" download="shalom-bhooshi-cv.md">Download Markdown</a>\n'
            '    <button class="desk-btn" type="button" onclick="window.print()">Print</button>\n'
            '    <a class="desk-btn" href="https://github.com/shalomb/shalomb/tree/main/cv" target="_blank" rel="noopener">GitHub</a>\n'
            '    <button class="desk-btn" id="theme-toggle" type="button">Theme: Auto</button>\n'
            "  </div>\n"
            f"{prov_btn}"
            "</aside>\n"
        )
        toc_lis = "\n".join(
            f'<li><a href="#{sid}" id="toc-{sid}">{html.escape(title)}</a></li>'
            for sid, title in toc_entries
        )
        toc_html = f'<nav id="TOC" role="doc-toc" aria-label="Sections">\n<ul>\n{toc_lis}\n</ul>\n</nav>\n'
        pgp_short = " ".join(profile.get("pgp_fingerprint", "").split()[-2:])
        id_url = profile.get("identity_url") or profile.get("keybase_proof_url", "")
        sec_url = profile.get("security_txt_url", "")
        pgp_link = (
            f' · <a href="{html.escape(id_url, quote=True)}" title="PGP {html.escape(profile["pgp_fingerprint"], quote=True)}">PGP: {html.escape(pgp_short)}</a>'
            if pgp_short and id_url
            else ""
        )
        sec_link = (
            f' · <a href="{html.escape(sec_url, quote=True)}">security.txt</a>'
            if sec_url
            else ""
        )
        sums_link = ' · <a href="SHA256SUMS">SHA256SUMS</a>'
        commit_url = (
            f"https://github.com/shalomb/shalomb/commit/{urllib.parse.quote(build_id)}"
            if build_id and build_id != "dev"
            else "https://github.com/shalomb/shalomb/tree/main/cv"
        )
        stamp_html = (
            f'<p class="stamp">Built from <a href="{commit_url}">source ({html.escape(build_id)})</a>'
            f'{pgp_link}{sec_link}{sums_link} · Apache-2.0</p>\n'
        )
        keys_html = (
            '<div id="keys" role="dialog" aria-label="Keyboard shortcuts" hidden>\n'
            "<p><kbd>j</kbd> next section</p>\n"
            "<p><kbd>k</kbd> previous section</p>\n"
            "<p><kbd>?</kbd> show or hide this</p>\n"
            "<p><kbd>Esc</kbd> close</p>\n"
            "</div>\n"
        )
        script_html = _DESK_SCRIPT + "\n"

    pgp_compact = profile.get("pgp_fingerprint", "").replace(" ", "")
    # Structured schema.org/Person data for LinkedIn, ATS, and job-site scrapers
    person_ld = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": profile["name"],
        "jobTitle": tagline,
        "description": seo_desc,
        "url": profile["cv_url"],
        "email": f"mailto:{profile['email']}",
        "identifier": f"openpgp4fpr:{pgp_compact}" if pgp_compact else None,
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Bratislava",
            "addressCountry": "SK",
        },
        "worksFor": {
            "@type": "Organization",
            "name": "Takeda Innovations Slovakia",
        },
        "alumniOf": {
            "@type": "CollegeOrUniversity",
            "name": "Sheffield Hallam University",
        },
        "knowsLanguage": [l["name"] for l in profile.get("languages", [])],
        "knowsAbout": [
            "Platform Engineering",
            "Solution Architecture",
            "Amazon Web Services",
            "Terraform",
            "Kubernetes",
            "Go",
            "Python",
            "DevSecOps",
            "Infrastructure as Code",
            "Regulated Cloud Compliance",
            "Generative AI Workflows",
        ],
        "sameAs": [p["url"] for p in profile.get("profiles", []) if p["url"] != profile["website"]],
    }
    if person_ld["identifier"] is None:
        del person_ld["identifier"]
    json_ld = json.dumps(person_ld, ensure_ascii=False, indent=2)

    pgp_key_link = (
        f'  <link rel="pgpkey" href="{html.escape(profile["pgp_key_url"], quote=True)}">\n'
        if profile.get("pgp_key_url")
        else ""
    )
    provenance_comment = (
        f"<!-- Provenance: source=https://github.com/shalomb/shalomb/commit/{html.escape(build_id)} | "
        f"openpgp4fpr:{html.escape(pgp_compact)} | "
        f"identity={html.escape(profile.get('identity_url', 'https://shalomb.id/.well-known/id.json'))} -->\n"
    )

    css_link = f"{css_href}?v={urllib.parse.quote(build_id)}" if build_id else css_href
    return (
        "<!DOCTYPE html>\n"
        f"{provenance_comment}"
        '<html lang="en-GB">\n'
        "<head>\n"
        '  <meta charset="utf-8">\n'
        '  <meta name="generator" content="cvbuild">\n'
        '  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
        '  <meta name="robots" content="noindex, nofollow">\n'
        f'  <meta name="description" content="{html.escape(seo_desc, quote=True)}">\n'
        '  <meta name="keywords" content="Principal Platform Engineer, Staff Engineer, Solutions Architect, AWS, Terraform, OpenTofu, Kubernetes, EKS, Go, Python, DevSecOps, Infrastructure as Code, Regulated Cloud Compliance, Remote EU, DACH, CEE">\n'
        f'  <meta name="author" content="{html.escape(profile["name"], quote=True)}">\n'
        f'  <link rel="canonical" href="{html.escape(profile["cv_url"], quote=True)}">\n'
        '  <link rel="author" href="https://shalomb.id/.well-known/humans.txt">\n'
        f"{pgp_key_link}"
        '  <meta property="og:type" content="profile">\n'
        f'  <meta property="og:title" content="{html.escape(profile["pagetitle"], quote=True)}">\n'
        f'  <meta property="og:description" content="{html.escape(seo_desc, quote=True)}">\n'
        f'  <meta property="og:url" content="{html.escape(profile["cv_url"], quote=True)}">\n'
        '  <meta property="og:site_name" content="shalomb.id">\n'
        '  <meta property="og:locale" content="en_GB">\n'
        '  <meta property="og:image" content="https://avatars.githubusercontent.com/u/733435?v=4">\n'
        f'  <meta property="og:image:alt" content="{html.escape(profile["name"], quote=True)}">\n'
        '  <meta name="twitter:card" content="summary">\n'
        f'  <meta name="twitter:title" content="{html.escape(profile["pagetitle"], quote=True)}">\n'
        f'  <meta name="twitter:description" content="{html.escape(seo_desc, quote=True)}">\n'
        '  <meta name="twitter:image" content="https://avatars.githubusercontent.com/u/733435?v=4">\n'
        f'  <title>{html.escape(profile["pagetitle"])}</title>\n'
        f'  <link rel="stylesheet" href="{html.escape(css_link, quote=True)}">\n'
        f'  <script type="application/ld+json">\n{json_ld}\n  </script>\n'
        "</head>\n"
        "<body>\n"
        f"{desk_bar_html}"
        f"{toc_html}"
        '<main class="paper">\n'
        f"{masthead_html}"
        + "\n".join(body_sections)
        + "\n</main>\n"
        f"{stamp_html}"
        f"{keys_html}"
        f"{prov_html}"
        f"{script_html}"
        "</body>\n"
        "</html>\n"
    )


# ---------------------------------------------------------------------------
# LinkedIn emitters (linkedin-raw.md + local linkedin-sync.html)
# ---------------------------------------------------------------------------


def collect_linkedin_fields(store: dict[str, Any], li_view: dict[str, Any]) -> dict[str, Any]:
    """Assemble plain-text LinkedIn field payloads for markdown, HTML sync, and linting."""
    career = store["career"]
    creds = store["credentials"]
    profile = store["profile"]

    roles_out: list[dict[str, Any]] = []
    for comp in career["companies"]:
        comp_name = comp.get("linkedin_name") or comp["name"]
        for role in comp["roles"]:
            title = role.get("linkedin_title") or role["title"]
            body_parts: list[str] = []
            if role.get("linkedin_intro"):
                body_parts.append(role["linkedin_intro"].strip())
                body_parts.append("")
            for b in role["bullets"]:
                text = (b.get("linkedin") or strip_markdown(b["cv"])).strip()
                body_parts.append(f"• {text}")
            body = "\n".join(body_parts).strip()
            roles_out.append(
                {
                    "id": role["id"],
                    "company": comp_name,
                    "title": title,
                    "dates": f"{role['start']} – {role['end']}",
                    "location": role.get("location") or comp["location"],
                    "body": body,
                    "skills": role.get("linkedin_skills") or [],
                    "note": role.get("linkedin_note"),
                }
            )

    certs: list[dict[str, Any]] = []
    courses: list[dict[str, Any]] = []
    for qgrp in creds["qualifications"]:
        for item in qgrp["items"]:
            if item.get("linkedin_cert"):
                certs.append(
                    {
                        "title": item.get("linkedin_title") or item["title"],
                        "issuer": item.get("issuer", ""),
                        "date": item["date"],
                        "url": item.get("url", ""),
                    }
                )
            elif item.get("linkedin_course"):
                courses.append({"title": item["title"], "date": item["date"]})

    return {
        "slug": profile["linkedin_slug"],
        "headline": li_view["headline"].strip(),
        "alt_headlines": li_view.get("alt_headlines", []),
        "about": li_view["about"].strip(),
        "roles": roles_out,
        "education": creds["education"],
        "certs": certs,
        "courses": courses,
        "volunteering": profile.get("volunteering", []),
        "skills": li_view["skills"],
        "projects": creds.get("projects", []),
        "languages": profile.get("languages", []),
        "contact": {
            "website": profile["cv_url"],
            "github": profile["github_url"] + "/",
            "email": profile["email"],
        },
        "limits": li_view["limits"],
        "checklist": li_view.get("sync_checklist", []),
    }


def render_linkedin_markdown(fields: dict[str, Any]) -> str:
    lim = fields["limits"]
    lines: list[str] = [
        "<!--",
        "  GENERATED by cv/toolkit/cvbuild.py from cv/source/*.yaml + cv/views/linkedin.yaml.",
        "  Edit the YAML source and run `make views`, not this generated view directly.",
        "  NOT built into the CV website.",
        "-->",
        "",
        "# LinkedIn Profile (Paste-Ready View)",
        "",
        f"## Headline ({lim['headline']} chars max)",
        "",
        fields["headline"],
        "",
    ]
    for alt in fields["alt_headlines"]:
        lines.append(f"<!-- Alt ({alt['label']}, {len(alt['text'])} chars):")
        lines.append(alt["text"])
        lines.append("-->")
        lines.append("")

    lines.append(f"## About ({lim['about']:,} chars max)")
    lines.append("")
    lines.append(fields["about"])
    lines.append("")
    lines.append("## Experience")
    lines.append("")

    current_company = None
    for r in fields["roles"]:
        if r["company"] != current_company:
            current_company = r["company"]
            lines.append(f"### {current_company}")
            lines.append("")
        if r.get("note"):
            lines.append(f"<!-- Note: {r['note']} -->")
            lines.append("")
        lines.append(f"#### {r['title']}")
        lines.append(f"{r['dates']} · {r['location']}")
        lines.append("")
        lines.append(r["body"])
        lines.append("")
        if r["skills"]:
            lines.append(f"LinkedIn role skills: {' · '.join(r['skills'])}")
            lines.append("")

    lines.append("## Education")
    lines.append("")
    for ed in fields["education"]:
        lines.append(f"### {ed['institution']}")
        lines.append(ed.get("linkedin_degree") or ed["degree"])
        lines.append(f"{ed['start']} – {ed['end']}")
        lines.append("")

    lines.append("## Licenses & Certifications")
    lines.append("")
    for c in fields["certs"]:
        issuer = f" — {c['issuer']}" if c["issuer"] else ""
        lines.append(f"- {c['title']}{issuer} · {c['date']}")
    lines.append("")
    if fields["courses"]:
        lines.append("<!-- Notable training (Courses):")
        for cr in fields["courses"]:
            lines.append(f"  - {cr['title']}, {cr['date']}")
        lines.append("-->")
        lines.append("")

    if fields["volunteering"]:
        lines.append("## Volunteering")
        lines.append("")
        for v in fields["volunteering"]:
            lines.append(f"### {v['role']} — {v['organisation']}")
            lines.append(v["summary"])
            lines.append("")

    sk = fields["skills"]
    lines.append("## Skills")
    lines.append("")
    replace_note = ", ".join(sk.get("replace_live_pins", []))
    lines.append(f"Top 3 to pin (replace current live pins: {replace_note}):")
    for idx, s in enumerate(sk["pinned_top3"], 1):
        lines.append(f"{idx}. {s}")
    lines.append("")
    lines.append("Additional skills to feature:")
    lines.append(" · ".join(sk["additional"]))
    lines.append("")

    lines.append("## Projects")
    lines.append("")
    for p in fields["projects"]:
        lines.append(f"- {p['name']} ({p['context']})")
        lines.append(f"  {p['summary']}")
    lines.append("")

    lines.append("## Languages")
    lines.append("")
    for lang in fields["languages"]:
        lines.append(f"- {lang['name']} — {lang['proficiency']}")
    lines.append("")

    lines.append("## Contact Info & Links")
    lines.append("")
    lines.append(f"- Website: {fields['contact']['website']}")
    lines.append(f"- GitHub: {fields['contact']['github']}")
    lines.append(f"- Email: {fields['contact']['email']}")
    lines.append("")

    if fields["checklist"]:
        lines.append("## Live Profile Sync Checklist")
        lines.append("")
        for item in fields["checklist"]:
            lines.append(f"- [ ] {item}")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def _cert_add_url(cert: dict[str, Any]) -> str:
    params = {
        "startTask": "CERTIFICATION_NAME",
        "name": cert["title"],
    }
    if cert.get("url"):
        params["certUrl"] = cert["url"]
    m = re.match(r"([A-Za-z]{3})\s+(\d{4})", cert["date"])
    if m:
        months = {
            "Jan": "1", "Feb": "2", "Mar": "3", "Apr": "4",
            "May": "5", "Jun": "6", "Jul": "7", "Aug": "8",
            "Sep": "9", "Oct": "10", "Nov": "11", "Dec": "12",
        }
        if m.group(1) in months:
            params["issueMonth"] = months[m.group(1)]
            params["issueYear"] = m.group(2)
    return "https://www.linkedin.com/profile/add?" + urllib.parse.urlencode(params)


def render_linkedin_sync_html(fields: dict[str, Any]) -> str:
    """Self-contained local dashboard with copy buttons, char-limit badges, and LinkedIn edit links."""
    slug = fields["slug"]
    base = f"https://www.linkedin.com/in/{slug}"
    lim = fields["limits"]

    def badge(n: int, max_n: int) -> str:
        cls = "ok" if n <= max_n else "bad"
        return f'<span class="badge {cls}">{n:,} / {max_n:,} chars</span>'

    def card(
        cid: str,
        kicker: str,
        title: str,
        text: str,
        *,
        limit: int | None = None,
        edit_url: str = "",
        edit_label: str = "Edit on LinkedIn",
        meta: str = "",
    ) -> str:
        b = badge(len(text), limit) if limit else ""
        link = (
            f'<a class="btn link" href="{html.escape(edit_url, quote=True)}" target="_blank" rel="noopener">{html.escape(edit_label)} &nearr;</a>'
            if edit_url
            else ""
        )
        meta_html = f'<div class="meta">{html.escape(meta)}</div>' if meta else ""
        return (
            f'<article class="card" id="{html.escape(cid)}">'
            f'<div class="card-head"><div><div class="kicker">{html.escape(kicker)}</div>'
            f'<h3>{html.escape(title)}</h3>{meta_html}</div>'
            f'<div class="actions">{b}'
            f'<button class="btn copy" data-copy="{html.escape(cid)}-src">Copy</button>'
            f"{link}</div></div>"
            f'<pre class="payload" id="{html.escape(cid)}-src">{html.escape(text)}</pre>'
            f"</article>"
        )

    cards: list[str] = [
        card(
            "headline",
            "Intro",
            "Headline",
            fields["headline"],
            limit=lim["headline"],
            edit_url=f"{base}/edit/intro/",
        ),
        card(
            "about",
            "Summary",
            "About",
            fields["about"],
            limit=lim["about"],
            edit_url=f"{base}/edit/forms/summary/new/",
        ),
    ]

    for r in fields["roles"]:
        cards.append(
            card(
                f"role-{r['id']}",
                f"Experience · {r['company']}",
                r["title"],
                r["body"],
                limit=lim["role"],
                edit_url=f"{base}/details/experience/",
                meta=f"{r['dates']} · {r['location']}"
                + (f" · Skills: {', '.join(r['skills'])}" if r["skills"] else ""),
            )
        )

    sk = fields["skills"]
    skills_text = (
        "Pinned Top 3:\n"
        + "\n".join(f"• {s}" for s in sk["pinned_top3"])
        + "\n\nAdditional:\n"
        + " · ".join(sk["additional"])
    )
    cards.append(
        card(
            "skills",
            "Skills",
            "Pinned Top 3 + Additional",
            skills_text,
            edit_url=f"{base}/details/skills/",
            meta="Unpin legacy: " + ", ".join(sk.get("replace_live_pins", [])),
        )
    )

    cert_rows = []
    for c in fields["certs"]:
        add_url = _cert_add_url(c)
        issuer = f" ({c['issuer']})" if c["issuer"] else ""
        cert_rows.append(
            f'<li><span><strong>{html.escape(c["title"])}</strong>{html.escape(issuer)} · {html.escape(c["date"])}</span>'
            f'<a class="btn link" href="{html.escape(add_url, quote=True)}" target="_blank" rel="noopener">Add to LinkedIn &nearr;</a></li>'
        )

    checklist_rows = []
    for idx, item in enumerate(fields["checklist"]):
        checklist_rows.append(
            f'<li><label><input type="checkbox" data-chk="chk-{idx}"> <span>{html.escape(item)}</span></label></li>'
        )

    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>LinkedIn Sync Dashboard — {html.escape(slug)}</title>
<style>
:root {{
  --ink: #1d2433; --muted: #5b6475; --rule: #e3e6eb; --bg: #f7f8fa;
  --accent: #0f5f73; --ok: #2e7d5b; --bad: #a33a3a;
}}
* {{ box-sizing: border-box; }}
body {{ margin: 0; padding: 28px 16px 64px; background: var(--bg); color: var(--ink);
  font: 15px/1.55 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
main {{ max-width: 920px; margin: 0 auto; }}
header {{ margin-bottom: 24px; display: flex; justify-content: space-between; align-items: baseline; flex-wrap: wrap; gap: 12px; }}
h1 {{ margin: 0; font-size: 1.5rem; }}
.sub {{ color: var(--muted); font-size: 0.92rem; }}
.card {{ background: #fff; border: 1px solid var(--rule); border-radius: 8px; padding: 16px 18px; margin-bottom: 16px; }}
.card-head {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 12px; flex-wrap: wrap; }}
.kicker {{ font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.08em; color: var(--accent); }}
h3 {{ margin: 2px 0 4px; font-size: 1.08rem; }}
.meta {{ font-size: 0.86rem; color: var(--muted); }}
.actions {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
.badge {{ font: 12px/1.2 ui-monospace, Menlo, Consolas, monospace; padding: 4px 8px; border-radius: 999px; border: 1px solid currentColor; }}
.badge.ok {{ color: var(--ok); background: #eef7f2; }}
.badge.bad {{ color: var(--bad); background: #fdf0f0; }}
.btn {{ font: inherit; font-size: 0.85rem; padding: 5px 11px; border-radius: 6px; cursor: pointer; text-decoration: none;
  border: 1px solid var(--rule); background: #fff; color: var(--ink); }}
.btn.copy {{ background: var(--accent); border-color: var(--accent); color: #fff; }}
.btn.copy.done {{ background: var(--ok); border-color: var(--ok); }}
.btn.link:hover {{ border-color: var(--accent); color: var(--accent); }}
pre.payload {{ margin: 12px 0 0; padding: 12px 14px; background: var(--bg); border: 1px solid var(--rule); border-radius: 6px;
  white-space: pre-wrap; word-wrap: break-word; font: 14px/1.55 inherit; }}
ul.list {{ list-style: none; padding: 0; margin: 10px 0 0; }}
ul.list li {{ display: flex; justify-content: space-between; align-items: center; gap: 12px; padding: 7px 0; border-top: 1px solid var(--rule); }}
ul.list li:first-child {{ border-top: 0; }}
ul.chk {{ list-style: none; padding: 0; margin: 10px 0 0; }}
ul.chk li {{ padding: 4px 0; }}
ul.chk input:checked + span {{ text-decoration: line-through; color: var(--muted); }}
</style>
</head>
<body>
<main>
  <header>
    <div>
      <h1>LinkedIn Sync Dashboard</h1>
      <div class="sub">Generated from <code>cv/source/</code> + <code>cv/views/linkedin.yaml</code> · local-only (gitignored)</div>
    </div>
    <a class="btn link" href="{html.escape(base, quote=True)}" target="_blank" rel="noopener">Open Profile &nearr;</a>
  </header>

  <section class="card">
    <div class="kicker">Checklist</div>
    <h3>Live Profile Sync Progress</h3>
    <ul class="chk">{"".join(checklist_rows)}</ul>
  </section>

  {"".join(cards)}

  <section class="card">
    <div class="kicker">Certifications</div>
    <h3>Pre-filled LinkedIn "Add to Profile" Links</h3>
    <ul class="list">{"".join(cert_rows)}</ul>
  </section>
</main>
<script>
document.querySelectorAll('button.copy').forEach(function (btn) {{
  btn.addEventListener('click', function () {{
    var el = document.getElementById(btn.getAttribute('data-copy'));
    navigator.clipboard.writeText(el.textContent).then(function () {{
      var orig = btn.textContent;
      btn.textContent = 'Copied';
      btn.classList.add('done');
      setTimeout(function () {{ btn.textContent = orig; btn.classList.remove('done'); }}, 1400);
    }});
  }});
}});
document.querySelectorAll('input[data-chk]').forEach(function (box) {{
  var k = 'li-sync:' + box.getAttribute('data-chk');
  box.checked = localStorage.getItem(k) === '1';
  box.addEventListener('change', function () {{ localStorage.setItem(k, box.checked ? '1' : '0'); }});
}});
</script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Bespoke Cover Note (4-beat Story Spine)
# ---------------------------------------------------------------------------


def render_cover_note_markdown(profile: dict[str, Any], pack: dict[str, Any]) -> str:
    cn = pack["cover_note"]
    spine = cn["spine"]
    lines = [
        f"# {cn['title']}",
        "",
        f"**To:** {cn['to']}  ",
        f"**From:** {profile['name']}  ",
        f"**Requisition:** {pack['req_id']} — {pack['role_title']}",
        "",
        "---",
        "",
        cn["opening"],
        "",
        spine["situation"],
        "",
        spine["complication"],
        "",
        spine["resolution"],
        "",
    ]
    if spine.get("plan"):
        if spine.get("plan_intro"):
            lines.append(spine["plan_intro"])
            lines.append("")
        for idx, step in enumerate(spine["plan"], 1):
            lines.append(f"{idx}. **{step['label']}.** {step['text']}")
        lines.append("")
    lines.append(spine["ask"])
    lines.append("")
    lines.append(f"{cn.get('signoff', 'Best regards,')}  ")
    lines.append(profile["name"])
    return "\n".join(lines).rstrip() + "\n"


def render_cover_note_html(profile: dict[str, Any], pack: dict[str, Any]) -> str:
    cn = pack["cover_note"]
    spine = cn["spine"]
    plan_html = ""
    if spine.get("plan"):
        intro = f"<p>{inline_md_to_html(spine['plan_intro'])}</p>" if spine.get("plan_intro") else ""
        lis = "\n".join(
            f"<li><strong>{html.escape(s['label'])}.</strong> {inline_md_to_html(s['text'])}</li>"
            for s in spine["plan"]
        )
        plan_html = f"{intro}\n<ol>\n{lis}\n</ol>"
    return (
        "<!DOCTYPE html>\n<html lang=\"en-GB\">\n<head>\n<meta charset=\"utf-8\">\n"
        f"<title>{html.escape(cn['title'])}</title>\n"
        "<style>"
        "body{margin:0;padding:32px 16px;background:#f4f6f7;color:#222;font:15px/1.6 'Liberation Sans','Helvetica Neue',Arial,sans-serif}"
        "main{max-width:21cm;margin:0 auto;padding:2cm;background:#fff;border:1px solid #d9dfe2;border-radius:6px}"
        "h1{margin:0 0 12px;font-size:1.45em;color:#006699} .meta{color:#555;font-size:.93em;margin-bottom:18px;border-bottom:1px solid #cfd8dc;padding-bottom:12px}"
        "ol{padding-left:1.3em} li{margin:.45em 0}"
        "@media print{@page{size:A4;margin:16mm}body{background:#fff;padding:0;font-size:10.5pt}main{border:0;padding:0;max-width:none}}"
        "</style>\n</head>\n<body>\n<main>\n"
        f"<h1>{html.escape(cn['title'])}</h1>\n"
        f"<div class=\"meta\"><strong>To:</strong> {html.escape(cn['to'])}<br>"
        f"<strong>From:</strong> {html.escape(profile['name'])}<br>"
        f"<strong>Requisition:</strong> {html.escape(pack['req_id'])} — {html.escape(pack['role_title'])}</div>\n"
        f"<p>{html.escape(cn['opening'])}</p>\n"
        f"<p>{inline_md_to_html(spine['situation'])}</p>\n"
        f"<p>{inline_md_to_html(spine['complication'])}</p>\n"
        f"<p>{inline_md_to_html(spine['resolution'])}</p>\n"
        f"{plan_html}\n"
        f"<p>{inline_md_to_html(spine['ask'])}</p>\n"
        f"<p>{html.escape(cn.get('signoff', 'Best regards,'))}<br>{html.escape(profile['name'])}</p>\n"
        "</main>\n</body>\n</html>\n"
    )


# ---------------------------------------------------------------------------
# Verification Gates (Zero-leak, LinkedIn budgets, CV style, HTML structure)
# ---------------------------------------------------------------------------


def run_checks() -> int:
    errors: list[str] = []
    store = load_store(include_private=False)
    profile = store["profile"]
    public_view = load_yaml(VIEWS_DIR / "public-cv.yaml")
    li_view = load_yaml(VIEWS_DIR / "linkedin.yaml")
    li_fields = collect_linkedin_fields(store, li_view)

    # 1. Zero-leak gate across ALL tracked source/views + public outputs
    guards = list(profile.get("public_leak_guards", {}).get("forbid_patterns", []))
    guards.extend(store["private"].get("extra_leak_guards", []) or [])

    tracked_files = [
        SOURCE_DIR / "profile.yaml",
        SOURCE_DIR / "career.yaml",
        SOURCE_DIR / "credentials.yaml",
        VIEWS_DIR / "public-cv.yaml",
        VIEWS_DIR / "linkedin.yaml",
        CV_DIR / "cv.md",
        CV_DIR / "linkedin-raw.md",
    ]
    if (CV_DIR / "index.html").exists():
        tracked_files.append(CV_DIR / "index.html")

    for path in tracked_files:
        if not path.exists():
            errors.append(f"[missing] expected generated/source file: {path.relative_to(CV_DIR)}")
            continue
        content = path.read_text(encoding="utf-8")
        # Don't match the guard regex definitions themselves inside profile.yaml
        if path == SOURCE_DIR / "profile.yaml":
            content = content.split("public_leak_guards:", 1)[0]
        for g in guards:
            if re.search(g["regex"], content):
                errors.append(
                    f"[leak] {path.relative_to(CV_DIR)} matched forbidden pattern ({g['label']})"
                )

    # 2. LinkedIn character budgets & plain-text hygiene
    lim = li_fields["limits"]
    checks_li: list[tuple[str, str, int]] = [
        ("Headline", li_fields["headline"], lim["headline"]),
        ("About", li_fields["about"], lim["about"]),
    ]
    for r in li_fields["roles"]:
        checks_li.append((f"Role:{r['id']}", r["body"], lim["role"]))

    raw_md_patterns = [
        ("bold (**)", r"\*\*[^*]+\*\*"),
        ("backticks (`)", r"`[^`]+`"),
        ("markdown link", r"\[[^\]]+\]\(https?://"),
        ("italic (*word*)", r"(?<!\w)\*[A-Za-z][^*]*\*(?!\w)"),
    ]
    for name, text, max_len in checks_li:
        if len(text) > max_len:
            errors.append(f"[linkedin-limit] {name}: {len(text)} > {max_len} chars")
        for label, pat in raw_md_patterns:
            if re.search(pat, text):
                errors.append(f"[linkedin-md] {name} contains literal {label}")

    # 3. Public CV style gates (bold budget + freshness against source)
    cv_md_path = CV_DIR / "cv.md"
    if cv_md_path.exists():
        cv_text = cv_md_path.read_text(encoding="utf-8")
        bold_budget = int(public_view.get("bold_budget", 0))
        bold_count = len(re.findall(r"\*\*[^*]+\*\*", cv_text))
        if bold_count > bold_budget:
            errors.append(f"[cv-style] cv.md has {bold_count} bold runs (budget {bold_budget})")
        expected_cv = render_cv_markdown(store, public_view)
        if cv_text != expected_cv:
            errors.append("[drift] cv.md is out of sync with source/ + views/public-cv.yaml (run `make views`)")

    li_md_path = CV_DIR / "linkedin-raw.md"
    if li_md_path.exists():
        expected_li = render_linkedin_markdown(li_fields)
        if li_md_path.read_text(encoding="utf-8") != expected_li:
            errors.append("[drift] linkedin-raw.md is out of sync with source/ + views/linkedin.yaml (run `make views`)")

    # 4. HTML structure, metadata & cache-busting gate
    idx_path = CV_DIR / "index.html"
    if idx_path.exists():
        idx_html = idx_path.read_text(encoding="utf-8")
        if "<p class=\"abstract\"><p>" in idx_html:
            errors.append("[html] index.html contains nested <p class=\"abstract\"><p>")
        if not re.search(r'href="style\.css\?v=[^"]+"', idx_html):
            errors.append("[html] index.html stylesheet link is missing ?v=<build-id> cache buster")
        if 'href="cv.md"' not in idx_html:
            errors.append("[html] index.html missing Download Markdown (cv.md) link")
        if '"@type": "Person"' not in idx_html:
            errors.append("[html] index.html missing schema.org/Person JSON-LD")
        for req_id in [
            "professional-experience",
            "selected-open-source",
            "skills",
            "education",
            "languages",
            "certifications-and-selected-training",
            "professional-recommendations",
            "interests",
        ]:
            if f'id="{req_id}"' not in idx_html:
                errors.append(f"[html] index.html missing expected section anchor #{req_id}")

    # 5. ATS PDF linear extraction & parser hygiene gate (requires pdftotext when cv.pdf exists)
    pdf_path = CV_DIR / "cv.pdf"
    if pdf_path.exists():
        try:
            pdf_txt = subprocess.check_output(
                ["pdftotext", str(pdf_path), "-"],
                stderr=subprocess.DEVNULL,
                text=True,
            )
            for bad_split in ("E D U C", "W H AT", "S CA L E", "T R AC K", "C O R E  C"):
                if bad_split in pdf_txt:
                    errors.append(f"[ats-pdf] split tracked heading detected in cv.pdf: {bad_split!r}")
            if "—" in pdf_txt:
                errors.append(f"[ats-pdf] em-dash separator detected in cv.pdf ({pdf_txt.count('—')} found)")
            curly_count = sum(pdf_txt.count(c) for c in "“”‘’")
            if curly_count:
                errors.append(f"[ats-pdf] smart/curly quotes detected in cv.pdf ({curly_count} found)")
            expected_order = [
                "PROFESSIONAL EXPERIENCE",
                "SELECTED OPEN SOURCE",
                "SKILLS",
                "EDUCATION",
                "Sheffield Hallam University",
                "LANGUAGES",
            ]
            positions = [pdf_txt.find(tok) for tok in expected_order]
            for tok, pos in zip(expected_order, positions):
                if pos < 0:
                    errors.append(f"[ats-pdf] missing expected text in cv.pdf extraction: {tok!r}")
            if all(p >= 0 for p in positions) and positions != sorted(positions):
                errors.append(f"[ats-pdf] out-of-order section extraction in cv.pdf: {list(zip(expected_order, positions))}")
        except FileNotFoundError:
            pass

    # 6. Bullet conciseness & action-verb variety gate
    verb_counts: dict[str, int] = {}
    for comp in store["career"].get("companies", []):
        for role in comp.get("roles", []):
            for b in role.get("bullets", []):
                words = b["cv"].split()
                if len(words) > 35:
                    errors.append(f"[cv-style] bullet {b['id']} is {len(words)} words (>35)")
                opener = words[0].rstrip(",:")
                verb_counts[opener] = verb_counts.get(opener, 0) + 1
    for verb, count in verb_counts.items():
        if count > 2:
            errors.append(f"[cv-style] opening verb {verb!r} repeats {count} times (max 2)")

    # 7. .well-known provenance & RFC 9116 integrity gate
    wk_dir = CV_DIR.parent / ".well-known"
    if wk_dir.exists():
        id_json_path = wk_dir / "id.json"
        if not id_json_path.exists():
            errors.append("[well-known] missing .well-known/id.json")
        else:
            try:
                id_data = json.loads(id_json_path.read_text(encoding="utf-8"))
                if id_data.get("openpgp", {}).get("fingerprint") != profile.get("pgp_fingerprint", "").replace(" ", ""):
                    errors.append("[well-known] id.json openpgp.fingerprint mismatches profile.yaml")
            except json.JSONDecodeError as exc:
                errors.append(f"[well-known] invalid JSON in .well-known/id.json: {exc}")

        pgp_key_path = wk_dir / "pgp-key.asc"
        if not pgp_key_path.exists():
            errors.append("[well-known] missing self-hosted .well-known/pgp-key.asc")

        sec_txt_path = wk_dir / "security.txt"
        if not sec_txt_path.exists():
            errors.append("[well-known] missing .well-known/security.txt")
        else:
            sec_txt = sec_txt_path.read_text(encoding="utf-8")
            if "-----BEGIN PGP SIGNED MESSAGE-----" not in sec_txt:
                errors.append("[well-known] security.txt must be OpenPGP clearsigned per RFC 9116")
            if "http://" in sec_txt:
                errors.append("[well-known] security.txt must not contain cleartext http:// URLs")
            for req_field in ("Contact:", "Expires:", "Encryption:", "Canonical:"):
                if req_field not in sec_txt:
                    errors.append(f"[well-known] security.txt missing required field {req_field}")

        if (wk_dir / "security.txt.asc").exists():
            errors.append("[well-known] remove redundant security.txt.asc (security.txt itself is clearsigned)")

    if errors:
        print("CHECK FAILED:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(
        f"CHECK PASSED: zero leaks ({len(guards)} rules), "
        f"LinkedIn budgets OK (Headline {len(li_fields['headline'])}/{lim['headline']}, "
        f"About {len(li_fields['about'])}/{lim['about']}, "
        f"{len(li_fields['roles'])} roles <= {lim['role']}), "
        f"cv.md bold=0 & synced."
    )
    return 0


# ---------------------------------------------------------------------------
# CLI commands
# ---------------------------------------------------------------------------


def cmd_views(_args: argparse.Namespace) -> int:
    store = load_store(include_private=False)
    public_view = load_yaml(VIEWS_DIR / "public-cv.yaml")
    li_view = load_yaml(VIEWS_DIR / "linkedin.yaml")

    cv_md = render_cv_markdown(store, public_view)
    (CV_DIR / "cv.md").write_text(cv_md, encoding="utf-8")

    li_fields = collect_linkedin_fields(store, li_view)
    (CV_DIR / "linkedin-raw.md").write_text(
        render_linkedin_markdown(li_fields), encoding="utf-8"
    )
    (CV_DIR / "linkedin-sync.html").write_text(
        render_linkedin_sync_html(li_fields), encoding="utf-8"
    )
    print("Built cv.md, linkedin-raw.md, and local linkedin-sync.html")
    return 0


def cmd_html(args: argparse.Namespace) -> int:
    store = load_store(include_private=False)
    public_view = load_yaml(VIEWS_DIR / "public-cv.yaml")
    build_id = args.build_id or git_build_id()
    out_html = render_cv_html(store, public_view, build_id=build_id)
    (CV_DIR / "cv.html").write_text(out_html, encoding="utf-8")
    (CV_DIR / "index.html").write_text(out_html, encoding="utf-8")
    print(f"Built cv.html and index.html directly (zero-Pandoc, build-id={build_id})")
    return 0


def cmd_checksums(_args: argparse.Namespace) -> int:
    # Hash binary/raw downloadable artefacts only (HTML is edge-rewritten by Cloudflare Pages).
    targets = ["cv.pdf", "cv.md"]
    lines: list[str] = []
    for name in targets:
        p = CV_DIR / name
        if p.exists():
            digest = hashlib.sha256(p.read_bytes()).hexdigest()
            lines.append(f"{digest}  {name}")
    out_path = CV_DIR / "SHA256SUMS"
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {out_path.relative_to(CV_DIR)} ({len(lines)} artefacts)")
    return 0


def cmd_app(args: argparse.Namespace) -> int:
    req = args.req
    app_dir = APPS_DIR / req
    pack_path = app_dir / "pack.yaml"
    pack = load_yaml(pack_path)
    store = load_store(include_private=bool(pack.get("include_private", False)))

    cv_md = render_cv_markdown(store, pack)
    cv_md_path = app_dir / f"cv-{req}.md"
    cv_md_path.write_text(cv_md, encoding="utf-8")

    cv_html = render_cv_html(
        store,
        pack,
        build_id=req,
        css_href="../../style.css",
        include_desk=False,
    )
    (app_dir / f"shalom_bhooshi-cv-{req}.html").write_text(cv_html, encoding="utf-8")

    built = [cv_md_path.name, f"shalom_bhooshi-cv-{req}.html"]
    if pack.get("cover_note"):
        cn_md = render_cover_note_markdown(store["profile"], pack)
        (app_dir / f"cover-note-{req}.md").write_text(cn_md, encoding="utf-8")
        cn_html = render_cover_note_html(store["profile"], pack)
        (app_dir / f"shalom_bhooshi-cover-note-{req}.html").write_text(
            cn_html, encoding="utf-8"
        )
        built.extend(
            [f"cover-note-{req}.md", f"shalom_bhooshi-cover-note-{req}.html"]
        )

    print(f"Built application pack {req} in {app_dir.relative_to(CV_DIR)}: {', '.join(built)}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="CV Builder Toolkit")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("views", help="Render cv.md, linkedin-raw.md, and local linkedin-sync.html")

    p_html = sub.add_parser("html", help="Render cv.html & index.html directly (fast, zero-Pandoc)")
    p_html.add_argument("--build-id", default="", help="Override build id for stamp & CSS cache bust")

    p_app = sub.add_parser("app", help="Build a bespoke application pack from applications/<req>/pack.yaml")
    p_app.add_argument("req", help="Requisition / application folder name under cv/applications/")

    sub.add_parser("checksums", help="Emit cv/SHA256SUMS for built downloadable artefacts (cv.pdf, cv.md)")

    sub.add_parser("check", help="Run zero-leak, LinkedIn budget, CV style, and HTML structure gates")

    args = parser.parse_args()
    if args.cmd == "views":
        return cmd_views(args)
    if args.cmd == "html":
        return cmd_html(args)
    if args.cmd == "checksums":
        return cmd_checksums(args)
    if args.cmd == "app":
        return cmd_app(args)
    if args.cmd == "check":
        return run_checks()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())

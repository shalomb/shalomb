// Shared helpers for CV & Cover Note Typst templates.
// Reads cv/source/*.yaml directly with zero external packages (offline, <50ms compile).

#let ink = rgb("#222222")
#let muted = rgb("#555555")
#let accent = rgb("#006699")
#let rule-color = rgb("#cfd8dc")
#let light-rule = rgb("#e3e8eb")

#let sans-font = ("Nimbus Sans", "DejaVu Sans")
#let mono-font = ("Noto Sans Mono", "DejaVu Sans Mono")

#let text-code(s) = {
  text(font: mono-font, size: 0.9em, fill: ink)[#s]
}

// Render minimal inline Markdown ([label](url), `code`, **bold**, *italic*) to Typst content.
#let render-md(s) = {
  if s == none { return [] }
  let src = str(s).replace("🔐", "PGP")
  let pat = regex("(`[^`]+`|\\[[^\\]]+\\]\\([^)]+\\)|\\*\\*[^*]+\\*\\*|\\*[^*]+\\*)")
  let matches = src.matches(pat)
  if matches.len() == 0 { return [#src] }
  let out = ()
  let pos = 0
  for m in matches {
    if m.start > pos {
      out.push([#src.slice(pos, m.start)])
    }
    let tok = m.text
    if tok.starts-with("`") and tok.ends-with("`") {
      out.push(text-code(tok.slice(1, tok.len() - 1)))
    } else if tok.starts-with("[") {
      let mid = tok.position("](")
      let label = tok.slice(1, mid)
      let href = tok.slice(mid + 2, tok.len() - 1)
      out.push(link(href)[#label])
    } else if tok.starts-with("**") and tok.ends-with("**") {
      out.push(strong(tok.slice(2, tok.len() - 2)))
    } else if tok.starts-with("*") and tok.ends-with("*") {
      out.push(emph(tok.slice(1, tok.len() - 1)))
    } else {
      out.push([#tok])
    }
    pos = m.end
  }
  if pos < src.len() {
    out.push([#src.slice(pos)])
  }
  out.join()
}

// Merge optional private overlay (bullet_overrides + extra_bullets) into career companies.
#let merge-private(companies, priv) = {
  if priv == none { return companies }
  let overrides = priv.at("bullet_overrides", default: (:))
  let extras = priv.at("extra_bullets", default: (:))
  companies.map(comp => {
    let roles = comp.roles.map(role => {
      let bullets = role.bullets.map(b => {
        if b.id in overrides {
          let ov = overrides.at(b.id)
          b + ov
        } else {
          b
        }
      })
      if role.id in extras {
        bullets = bullets + extras.at(role.id)
      }
      role + (bullets: bullets)
    })
    comp + (roles: roles)
  })
}

// Filter & order companies/roles/bullets according to view/pack `roles` spec.
#let select-experience(companies, view) = {
  let role-specs = view.at("roles", default: none)
  if role-specs == none { return companies }

  // Index role_id -> (company, role)
  let rmap = (:)
  for comp in companies {
    for role in comp.roles {
      rmap.insert(role.id, (comp: comp, role: role))
    }
  }

  let grouped = (:)
  let order = ()
  for spec in role-specs {
    let rid = spec.id
    let pair = rmap.at(rid)
    let comp = pair.comp
    let role = pair.role
    let bullets = role.bullets

    if "bullet_ids" in spec {
      let bmap = (:)
      for b in bullets { bmap.insert(b.id, b) }
      bullets = spec.bullet_ids.map(bid => bmap.at(bid))
    } else if "tags" in spec {
      let want = spec.tags
      bullets = bullets.filter(b => b.at("tags", default: ()).any(t => t in want))
    }

    let r-out = role + (bullets: bullets)
    if "title" in spec { r-out.title = spec.title }

    let cid = comp.id
    if cid not in grouped {
      grouped.insert(cid, comp + (roles: (r-out,)))
      order.push(cid)
    } else {
      let prev = grouped.at(cid)
      grouped.insert(cid, prev + (roles: prev.roles + (r-out,)))
    }
  }
  order.map(cid => grouped.at(cid))
}

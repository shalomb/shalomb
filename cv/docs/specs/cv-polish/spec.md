# Handoff spec: polish cv.md

**What.** Rewrite `cv/cv.md` as a curriculum vitae for the target role
Principal / Staff Platform Engineer: the story of an engineer who architects,
ships the code, and grows the people who keep it. See [GLOSSARY.md](GLOSSARY.md)
and [decision-tree.md](decision-tree.md).

**Why.** The current text is agent-mined: dense with tools and counts, repeated
summary and skills, a headline that differs from real titles. A hiring manager
cannot see fit in 10 s.

## Shape

1. Header: name, headline "Principal Platform Engineer", 3-hats subline, contact line.
2. Summary: one paragraph (remove duplicate in YAML `abstract`, or make them one source). AI named once, plainly.
3. Page 1 case studies (problem, move, result): infra lead time 3 months to 19 days; PR merge 26h to 4.5h via bounded AI guardrails; CMDB provider pivot to credential-free control plane.
4. Experience: Takeda current role shows HR title "Senior Platform Engineering Manager" with subline "Principal-level platform architect and engineer". Takeda and Accenture full; Pan-Net one block, 3 bullets; Box+Dice 2; Citrix 2; freelance 1 line.
5. Selected open source: terrapyne, agent-skills, inji; one line each, why it matters.
6. One compact skills section (ATS). No per-role skills lines.
7. Education, certifications, trimmed training, languages, 1 recommendation, interests. No Profiles section.

## Rules

- Proof points use consequence voice. Felt numbers only; max 1 per bullet; approx 1 bullet in 3 has a number. No raw module/workflow/document counts.
- Scope numbers are allowed as plain context, never as adjectives: people, teams, business units, applications, or workspaces served (e.g. "some 300 product teams"). They answer "how big?" for recruiters and ATS without boasting. Every one is sourced from earlier CV versions or employer records.
- Total <= 3 pages; page 1 alone carries the case.
- cv.md is master; LinkedIn syncs after.
- Per-application change: summary's last line only, in `applications/`.

## Anti-goals

- No invented or inflated numbers; every number has a source.
- No employer-confidential detail.
- No buzzword tone; no tool lists posing as achievements.
- No manager-track framing; no per-ad forks of cv.md.

## Gates (falsifiable)

| Id | Pass | Kill |
| :- | :--- | :--- |
| H1 | 3/3 cold readers name role, level, >= 2 case studies after 10 s on page 1 | < 2/3 |
| H2 | ATS match >= 80% on 3 Principal Platform ads | < 70% on any |
| H3 | Headline, summary, 3 case studies all on PDF page 1 | any on page 2 |
| H4 | Every number has a source | 1 unsourced number |

## Delivery

One complete rewrite on a branch (worktree), single voice; merge when H3 and H4
pass (`just` build + PDF page check). H1/H2 after merge as kill signals.
Then: update LinkedIn.

## Artefacts not written

No ADRs (no decision is hard to reverse), no C4 (no system boundaries), no
`.feature` files (H1-H4 are the acceptance checks; no test runner reads Gherkin here).

// Typst CV renderer — Broadsheet Serif edition (~45ms, offline, zero external packages).
// Compiles canonical YAML + view/pack manifest -> crisp A4 PDF.
//
// Usage (from cv/):
//   typst compile --root . templates/cv.typ cv.pdf --input view=views/public-cv.yaml
//   typst compile --root . templates/cv.typ applications/<req>/shalom_bhooshi-cv-<req>.pdf \
//     --input view=applications/<req>/pack.yaml [--input private=source/private.local.yaml]

#import "lib.typ": merge-private, render-md, select-experience

#let view-path = sys.inputs.at("view", default: "views/public-cv.yaml")
#let private-path = sys.inputs.at("private", default: "")

#let profile = yaml("/source/profile.yaml")
#let career = yaml("/source/career.yaml")
#let creds = yaml("/source/credentials.yaml")
#let view = yaml("/" + view-path)
#let priv = if private-path != "" and view.at("include_private", default: false) {
  yaml("/" + private-path)
} else {
  none
}

#let sections = view.at("include_sections", default: (
  "pillars", "experience", "education", "skills", "qualifications",
  "recommendations", "profiles", "hobbies",
))
#let bold-leads = view.at("bold_leads", default: false)
#let tagline = view.at("tagline", default: "Principal Architect & Platform Engineer")
#let masthead-facts = view.at("masthead_facts", default: ())

#let ink = rgb("#1A1D21")
#let slate = rgb("#4A5460")
#let mute = rgb("#646E7A")
#let accent = rgb("#0F5F73")
#let rule = rgb("#D8DEE3")

#let serif-font = ("Libertinus Serif", "DejaVu Serif")
#let sans-font = ("Nimbus Sans", "DejaVu Sans")

#set document(
  title: profile.pagetitle,
  author: profile.name,
)

#set page(
  paper: "a4",
  margin: (x: 16mm, top: 14mm, bottom: 16mm),
  footer: context [
    #set text(font: sans-font, size: 7.4pt, fill: mute)
    #grid(
      columns: (1fr, auto),
      [#profile.name — Curriculum Vitae],
      [#counter(page).display("1 / 1", both: true)],
    )
  ],
)

#set text(
  font: serif-font,
  size: 9.7pt,
  fill: ink,
  lang: "en",
  region: "GB",
)

#set par(leading: 0.62em, spacing: 0.62em, justify: false)
#set list(
  indent: 0.15em,
  body-indent: 0.5em,
  spacing: 0.42em,
  marker: text(font: sans-font, size: 8pt, fill: mute)[—],
)
#show link: it => underline(stroke: 0.4pt + rgb("#8DAEB8"), offset: 2pt, it)

#let section-head(title) = {
  v(1.1em, weak: true)
  block(breakable: false, sticky: true, width: 100%)[
    #line(length: 100%, stroke: 0.9pt + ink)
    #v(0.28em, weak: true)
    #text(font: sans-font, size: 8pt, weight: "semibold", tracking: 0.16em, fill: accent)[#upper(title)]
  ]
  v(0.45em, weak: true)
}

// ---- Two-column Broadsheet Masthead ---------------------------------------
#let loc = if priv != none and "identity" in priv and "location" in priv.identity {
  priv.identity.location
} else {
  profile.location
}

#grid(
  columns: (1fr, 58mm),
  gutter: 14pt,
  align: (left + top, left + top),
  [
    #text(font: serif-font, size: 23.5pt, weight: "bold", fill: ink, tracking: -0.02em)[#profile.name]
    #v(0.2em, weak: true)
    #text(font: sans-font, size: 8.3pt, weight: "semibold", tracking: 0.08em, fill: accent)[#upper(tagline)]
    #v(0.55em, weak: true)
    #text(size: 9.6pt, fill: slate)[#render-md(view.abstract)]
  ],
  block(
    inset: (left: 10pt, y: 2pt),
    stroke: (left: 0.7pt + rule),
  )[
    #set text(font: sans-font, size: 8.1pt, fill: slate)
    #set par(leading: 0.65em, spacing: 0.35em)
    #text(weight: "semibold", fill: ink)[#loc] \
    #for l in profile.header_links [
      #link(l.url)[#l.label] \
    ]
    #if view.at("include_phone", default: false) and priv != none and "identity" in priv and "phone" in priv.identity [
      #priv.identity.phone \
    ]
    #if masthead-facts.len() > 0 [
      #v(0.5em, weak: true)
      #line(length: 100%, stroke: 0.5pt + rule)
      #v(0.5em, weak: true)
      #for fact in masthead-facts [
        #block(below: 0.55em)[
          #set par(leading: 0.55em)
          #text(size: 6.8pt, weight: "semibold", tracking: 0.11em, fill: accent)[#upper(fact.label)] \
          #text(size: 7.7pt, fill: slate, number-width: "tabular")[#fact.value]
        ]
      ]
    ]
  ],
)

// ---- Pillars (What I do / How I Lead and Build) ---------------------------

#if "pillars" in sections and "pillars" in view [
  #section-head(view.at("pillars_heading", default: "What I do"))
  #grid(
    columns: (1fr, 1fr),
    gutter: 12pt,
    row-gutter: 8pt,
    ..view.pillars.map(p => block(breakable: false)[
      #text(font: sans-font, size: 8.3pt, weight: "semibold", fill: ink)[#p.label] \
      #v(0.15em, weak: true)
      #text(size: 9.1pt, fill: slate)[#render-md(p.text)]
    ])
  )
]

// ---- Professional Experience (Left-margin Date Rail) ----------------------

#if "experience" in sections [
  #section-head("Professional Experience")
  #let companies = select-experience(merge-private(career.companies, priv), view)
  #for (ci, comp) in companies.enumerate() [
    #if ci > 0 {
      v(0.65em, weak: true)
      line(length: 100%, stroke: 0.4pt + rule)
      v(0.45em, weak: true)
    }
    #grid(
      columns: (31mm, 1fr),
      gutter: 10pt,
      [
        #set text(font: sans-font, size: 7.8pt, fill: mute)
        #comp.location \
        #comp.industry
      ],
      [
        #if "url" in comp [
          #text(font: serif-font, size: 11.3pt, weight: "bold", fill: ink)[#link(comp.url)[#comp.name]]
        ] else [
          #text(font: serif-font, size: 11.3pt, weight: "bold", fill: ink)[#comp.name]
        ]
        #if "summary" in comp [
          #v(0.2em, weak: true)
          #text(size: 9pt, style: "italic", fill: slate)[#render-md(comp.summary)]
        ]
      ],
    )
    #for role in comp.roles [
      #v(0.55em, weak: true)
      #grid(
        columns: (31mm, 1fr),
        gutter: 10pt,
        [
          #text(font: sans-font, size: 8pt, fill: mute, number-width: "tabular")[#role.start – \ #role.end]
        ],
        [
          #block(breakable: false, sticky: true)[
            #text(font: sans-font, size: 9.2pt, weight: "semibold", fill: accent)[#role.title]
          ]
          #v(0.22em, weak: true)
          #for b in role.bullets [
            - #if bold-leads and "lead" in b [#strong[#b.lead:] #render-md(b.cv)] else [#render-md(b.cv)]
          ]
          #if "skills" in role and role.skills.len() > 0 [
            #v(0.28em, weak: true)
            #text(font: sans-font, size: 7.9pt, fill: mute)[#text(fill: slate, weight: "semibold")[Skills:] #role.skills.map(s => render-md(s)).join([ · ])]
          ]
        ],
      )
    ]
  ]
]

// ---- Education ------------------------------------------------------------

#if "education" in sections [
  #section-head("Education")
  #for ed in creds.education [
    #grid(
      columns: (31mm, 1fr),
      gutter: 10pt,
      text(font: sans-font, size: 8pt, fill: mute, number-width: "tabular")[#ed.start – #ed.end],
      [
        #text(font: sans-font, size: 9.2pt, weight: "semibold", fill: ink)[#ed.degree] \
        #text(size: 9.2pt, fill: slate)[#if "url" in ed [#link(ed.url)[#ed.institution]] else [#ed.institution], #ed.location]
      ],
    )
  ]
]

// ---- Skills ---------------------------------------------------------------

#if "skills" in sections [
  #section-head("Skills")
  #for grp in creds.skills_groups [
    #grid(
      columns: (31mm, 1fr),
      gutter: 10pt,
      text(font: sans-font, size: 7.9pt, weight: "semibold", fill: accent)[#grp.heading],
      text(size: 9.2pt)[#render-md(grp.body)],
    )
    #v(0.45em, weak: true)
  ]
  #if "skills_footer" in creds [
    #grid(
      columns: (31mm, 1fr),
      gutter: 10pt,
      [],
      text(font: sans-font, size: 8.2pt, fill: mute)[#render-md(creds.skills_footer)],
    )
  ]
]

// ---- Training and Qualifications ------------------------------------------

#if "qualifications" in sections [
  #section-head("Training and Qualifications")
  #for qgrp in creds.qualifications [
    #grid(
      columns: (31mm, 1fr),
      gutter: 10pt,
      text(font: sans-font, size: 7.9pt, weight: "semibold", fill: slate)[#qgrp.group],
      [
        #for item in qgrp.items [
          - #if "prefix" in item [#item.prefix ]#if "url" in item [#link(item.url)[#item.title]] else [#item.title] #text(font: sans-font, size: 8pt, fill: mute)[(#item.date)]
        ]
      ],
    )
    #v(0.35em, weak: true)
  ]
]

// ---- Professional Recommendations -----------------------------------------

#if "recommendations" in sections [
  #section-head("Professional Recommendations")
  #for rec in creds.recommendations [
    #block(breakable: false, inset: (left: 10pt, y: 2pt), stroke: (left: 1.8pt + rule), below: 0.55em)[
      “#rec.quote” \
      #v(0.15em, weak: true)
      #text(font: sans-font, size: 8pt, fill: mute)[— #rec.author]
    ]
  ]
  #text(font: sans-font, size: 8.2pt)[#link(profile.linkedin_recommendations_url)[View all recommendations on LinkedIn]]
]

// ---- Profiles & Interests -------------------------------------------------

#if "profiles" in sections or "hobbies" in sections [
  #section-head("Elsewhere & Interests")
  #if "profiles" in sections [
    #grid(
      columns: (31mm, 1fr),
      gutter: 10pt,
      text(font: sans-font, size: 7.9pt, weight: "semibold", fill: slate)[Profiles],
      text(font: sans-font, size: 8.4pt)[#profile.profiles.map(p => link(p.url)[#p.label]).join([ · ])],
    )
    #v(0.35em, weak: true)
  ]
  #if "hobbies" in sections [
    #grid(
      columns: (31mm, 1fr),
      gutter: 10pt,
      text(font: sans-font, size: 7.9pt, weight: "semibold", fill: slate)[Off the clock],
      [
        #render-md(creds.hobbies.prose) \
        #v(0.2em, weak: true)
        #text(font: sans-font, size: 8.3pt, fill: slate)[#render-md(creds.hobbies.tagline)]
      ],
    )
  ]
]

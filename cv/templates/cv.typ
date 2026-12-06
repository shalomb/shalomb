// Typst CV renderer - Executive Single-Column ATS-Safe A4 Edition (~45ms, offline).
// Compiles canonical YAML + view/pack manifest -> clean, linear-reading-order A4 PDF.
// Zero em-dashes, zero curly quotes, structured bulleted skills for maximum ATS parse score.

#import "lib.typ": merge-private, render-md, select-experience

#let view-path = sys.inputs.at("view", default: "views/public-cv.yaml")
#let private-path = sys.inputs.at("private", default: "")
#let build-id = sys.inputs.at("build_id", default: "")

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
  "pillars", "experience", "open_source", "skills", "education",
  "languages", "qualifications", "recommendations", "profiles", "hobbies",
))
#let bold-leads = view.at("bold_leads", default: false)
#let tagline = view.at("tagline", default: "Principal Platform Engineer & Solutions Architect")
#let masthead-facts = view.at("masthead_facts", default: ())

// Palette - calm European executive broadsheet
#let ink = rgb("#1A1D21")
#let slate = rgb("#3E4752")
#let mute = rgb("#606B77")
#let accent = rgb("#0F5F73")
#let rule = rgb("#D5DCE2")
#let tint = rgb("#F4F7F8")

#let sans-font = ("Nimbus Sans", "DejaVu Sans")
#let serif-font = ("P052", "Libertinus Serif", "DejaVu Serif")

// ATS hygiene: disable typographic smart quotes globally so only ASCII straight quotes emit.
#set smartquote(enabled: false)

#set document(
  title: profile.pagetitle,
  author: profile.name,
  description: view.at("seo_description", default: tagline),
  keywords: (
    "Principal Platform Engineer",
    "Staff Engineer",
    "Solutions Architect",
    "AWS",
    "Terraform",
    "Kubernetes",
    "Go",
    "Python",
    "DevSecOps",
    "Regulated Cloud Compliance",
  ),
)

#set page(
  paper: "a4",
  margin: (x: 17mm, top: 15mm, bottom: 15.5mm),
  footer: context [
    #set text(font: sans-font, size: 7.5pt, fill: mute)
    #line(length: 100%, stroke: 0.4pt + rule)
    #v(3pt)
    #let pgp-short = if "pgp_fingerprint" in profile {
      profile.pgp_fingerprint.split(" ").slice(-2).join(" ")
    } else { "" }
    #let id-url = profile.at("identity_url", default: profile.keybase_proof_url)
    #let src-part = if build-id != "" and build-id != "dev" [
       | #link("https://github.com/shalomb/shalomb/commit/" + build-id)[src:#build-id]
    ] else []
    #grid(
      columns: (1fr, auto),
      [#profile.name | #tagline#src-part#if pgp-short != "" [ | #link(id-url)[PGP: #pgp-short]]],
      [Page #counter(page).display("1 of 1", both: true)],
    )
  ],
)

#set text(
  font: sans-font,
  size: 9.0pt,
  fill: slate,
  lang: "en",
  region: "GB",
)

#set par(leading: 0.68em, spacing: 0.62em, justify: false)
#set list(
  indent: 0.15em,
  body-indent: 0.55em,
  spacing: 0.64em,
  marker: text(size: 8.2pt, fill: accent)[•],
)
#show link: it => underline(stroke: 0.35pt + rgb("#8DAEB8"), offset: 1.8pt, it)
#show strong: set text(size: 0.94em, fill: ink)

// Section heading - low letter-tracking (0.03em) so pdftotext & ATS never split words.
#let section-head(title) = {
  v(11pt, weak: true)
  block(breakable: false, sticky: true, width: 100%, below: 7.5pt)[
    #text(font: sans-font, size: 8.8pt, weight: "bold", tracking: 0.03em, fill: accent)[#upper(title)]
    #v(2.5pt)
    #line(length: 100%, stroke: 0.8pt + ink)
  ]
}

// Single-line split header helper (left title, right metadata - clean linear ATS extraction)
#let split-line(left-content, right-content) = {
  grid(
    columns: (1fr, auto),
    column-gutter: 10pt,
    align: (left + bottom, right + bottom),
    left-content,
    right-content,
  )
}

// ---- Header & Executive Summary -------------------------------------------

#let loc = if priv != none and "identity" in priv and "location" in priv.identity {
  priv.identity.location
} else {
  profile.location
}

#let contact-items = (
  [#loc],
  ..profile.header_links.map(l => link(l.url)[#l.label]),
)
#if view.at("include_phone", default: false) and priv != none and "identity" in priv and "phone" in priv.identity {
  contact-items.push([#priv.identity.phone])
}

#block(width: 100%, below: 6pt)[
  #text(font: serif-font, size: 21pt, weight: "bold", fill: ink)[#profile.name]
  #v(3pt)
  #text(font: sans-font, size: 10pt, weight: "bold", fill: accent)[#tagline]
  #v(4.5pt)
  #text(font: sans-font, size: 8.3pt, fill: slate)[#contact-items.join([  |  ])]
]

#if masthead-facts.len() > 0 [
  #block(
    width: 100%,
    fill: tint,
    stroke: 0.5pt + rule,
    radius: 2.5pt,
    inset: (x: 9pt, y: 6.5pt),
    below: 7pt,
  )[
    #set par(leading: 0.58em, spacing: 3.5pt)
    #for fact in masthead-facts [
      #text(size: 8.2pt, weight: "bold", fill: accent)[#fact.label:] #text(size: 8.2pt, fill: ink, number-width: "tabular")[#fact.value] \
    ]
  ]
]

#block(width: 100%, below: 4pt)[
  #set text(size: 9.0pt, fill: slate)
  #set par(leading: 0.68em)
  #render-md(view.abstract)
]

// ---- Core Capabilities (optional for bespoke packs) -----------------------

#if "pillars" in sections and "pillars" in view [
  #section-head(view.at("pillars_heading", default: "Core Capabilities"))
  #for p in view.pillars [
    - #strong[#p.label:] #text(fill: slate)[#render-md(p.text)]
  ]
]

// ---- Professional Experience ----------------------------------------------

#if "experience" in sections [
  #section-head("Professional Experience")
  #let companies = select-experience(merge-private(career.companies, priv), view)
  #for (ci, comp) in companies.enumerate() [
    #let comp-above = if ci > 0 { 8.5pt } else { 0pt }
    #let comp-header-inner = [
      #if ci > 0 {
        line(length: 100%, stroke: 0.4pt + rule)
        v(5.5pt)
      }
      #split-line(
        if "url" in comp [
          #text(font: serif-font, size: 11pt, weight: "bold", fill: ink)[#link(comp.url)[#comp.name]]
        ] else [
          #text(font: serif-font, size: 11pt, weight: "bold", fill: ink)[#comp.name]
        ],
        text(size: 8.1pt, fill: mute)[#comp.location | #comp.industry],
      )
      #if "summary" in comp and comp.summary != "" [
        #v(1.5pt)
        #pad(x: 8pt, bottom: 1.25pt)[#text(size: 8.3pt, style: "italic", fill: slate)[#render-md(comp.summary)]]
      ]
    ]
    #let roles-content = [
      #for (ri, role) in comp.roles.enumerate() [
        #let role-above = if ri > 0 { 11pt } else { 7.5pt }
        #let role-title-line = split-line(
          text(size: 9.7pt, weight: "bold", fill: accent)[#role.title],
          text(size: 8.2pt, weight: "bold", fill: slate, number-width: "tabular")[#role.start - #role.end],
        )
        #let role-bullets = [
          #for b in role.bullets [
            - #if bold-leads and "lead" in b [#strong[#b.lead:] #render-md(b.cv)] else [#render-md(b.cv)]
          ]
        ]
        #if role.bullets.len() <= 2 [
          #block(breakable: false, width: 100%, above: role-above, below: 0pt)[
            #block(breakable: false, sticky: true, above: 0pt, below: 8pt)[#role-title-line]
            #role-bullets
          ]
        ] else [
          #block(breakable: false, sticky: true, above: role-above, below: 8pt)[#role-title-line]
          #role-bullets
        ]
      ]
    ]
    #let total-bullets = comp.roles.map(r => r.bullets.len()).sum()
    #if total-bullets <= 4 [
      #block(breakable: false, width: 100%, above: comp-above, below: 0pt)[
        #block(breakable: false, sticky: true, above: 0pt, below: 0pt)[#comp-header-inner]
        #roles-content
      ]
    ] else [
      #block(breakable: false, sticky: true, above: comp-above, below: 0pt)[#comp-header-inner]
      #roles-content
    ]
  ]
]

// ---- Selected Open Source -------------------------------------------------

#if "open_source" in sections and "open_source" in creds and creds.open_source.len() > 0 [
  #section-head("Selected Open Source")
  #for repo in creds.open_source.filter(x => not x.at("cv_hide", default: false)) [
    #let repo-label = if "url" in repo and repo.url != "" [#link(repo.url)[#repo.name]] else [#repo.name]
    - #strong[#repo-label] #text(size: 8.2pt, fill: accent)[(#repo.stack):] #text(fill: slate)[#render-md(repo.summary)]
  ]
]

// ---- Technical Skills (structured bulleted comma tokens for ATS) ----------

#if "skills" in sections [
  #block(breakable: false, width: 100%, above: 11pt)[
    #section-head("Technical Skills")
    #for grp in creds.skills_groups [
      - #strong[#grp.heading:] #text(fill: slate)[#render-md(grp.body)]
    ]
  ]
]

// ---- Education ------------------------------------------------------------

#if "education" in sections [
  #section-head("Education")
  #for ed in creds.education [
    #block(breakable: false, below: 2pt)[
      #split-line(
        text(weight: "bold", fill: ink)[#ed.degree],
        text(size: 8.2pt, fill: mute, number-width: "tabular")[#ed.start - #ed.end],
      )
      #v(2.5pt)
      #text(size: 8.6pt, fill: slate)[#if "url" in ed [#link(ed.url)[#ed.institution]] else [#ed.institution], #ed.location]
    ]
  ]
]

// ---- Languages ------------------------------------------------------------

#if "languages" in sections and "languages" in profile and profile.languages.len() > 0 [
  #section-head("Languages")
  #block(breakable: false, below: 2pt)[
    #profile.languages.map(l => [#text(weight: "bold", fill: ink)[#l.name] #text(fill: slate)[(#l.proficiency)]]).join([  |  ])
  ]
]

// ---- Certifications & Selected Training -----------------------------------

#if "qualifications" in sections [
  #section-head("Certifications and Selected Training")
  #for qgrp in creds.qualifications [
    - #strong[#qgrp.group:] #qgrp.items.filter(x => not x.at("cv_hide", default: false)).map(item => [#if "prefix" in item [#item.prefix ]#if "url" in item [#link(item.url)[#item.title]] else [#item.title] #text(size: 8.1pt, fill: mute)[(#item.date)]]).join([, ])
  ]
]

// ---- Professional Recommendations -----------------------------------------

#if "recommendations" in sections [
  #section-head("Professional Recommendations")
  #for rec in creds.recommendations.filter(x => not x.at("cv_hide", default: false)) [
    #block(
      breakable: false,
      width: 100%,
      inset: (left: 9pt, y: 3pt),
      stroke: (left: 1.8pt + rule),
      below: 6pt,
    )[
      #text(size: 8.8pt, style: "italic", fill: slate)["#rec.quote"]
      #v(3.5pt)
      #text(size: 8.1pt, fill: mute)[#rec.author]
    ]
  ]
  #text(size: 8.2pt)[#link(profile.linkedin_recommendations_url)[View all recommendations on LinkedIn]]
]

// ---- Profiles & Interests -------------------------------------------------

#if "profiles" in sections or "hobbies" in sections [
  #section-head("Profiles and Interests")
  #if "profiles" in sections [
    - #strong[Profiles:] #text(size: 8.5pt, fill: slate)[#profile.profiles.map(p => link(p.url)[#p.label]).join([ | ])]
  ]
  #if "hobbies" in sections [
    - #strong[Interests:] #text(size: 8.6pt, fill: slate)[#render-md(creds.hobbies.prose) #render-md(creds.hobbies.tagline)]
  ]
]

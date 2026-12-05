// Typst Cover Note renderer — 4-beat Story Spine letter -> crisp A4 PDF (~25ms).
// Usage (from cv/):
//   typst compile --root . templates/cover-note.typ applications/<req>/shalom_bhooshi-cover-note-<req>.pdf \
//     --input view=applications/<req>/pack.yaml

#import "lib.typ": accent, ink, muted, render-md, rule-color, sans-font

#let view-path = sys.inputs.at("view", default: "views/pack.example.yaml")
#let profile = yaml("/source/profile.yaml")
#let pack = yaml("/" + view-path)
#let cn = pack.cover_note
#let spine = cn.spine

#set document(
  title: cn.title,
  author: profile.name,
)

#set page(
  paper: "a4",
  margin: (x: 20mm, top: 18mm, bottom: 18mm),
)

#set text(
  font: sans-font,
  size: 10pt,
  fill: ink,
  lang: "en",
  region: "GB",
)

#set par(leading: 0.62em, spacing: 0.85em)
#show link: it => underline(stroke: 0.4pt + rgb("#9fb3bf"), offset: 2pt, it)

#text(size: 14pt, weight: "bold", fill: accent)[#cn.title]
#v(0.65em, weak: true)
#text(size: 9pt, fill: muted)[
  #strong[To:] #cn.to \
  #strong[From:] #profile.name (#link(profile.website)[shalomb.id] ◦ #link("mailto:" + profile.email)[#profile.email]) \
  #strong[Requisition:] #pack.req_id — #pack.role_title
]
#v(0.45em, weak: true)
#line(length: 100%, stroke: 0.7pt + rule-color)
#v(0.6em, weak: true)

#cn.opening

#render-md(spine.situation)

#render-md(spine.complication)

#render-md(spine.resolution)

#if "plan" in spine and spine.plan.len() > 0 [
  #if "plan_intro" in spine [#render-md(spine.plan_intro)]
  #set enum(indent: 0.3em, body-indent: 0.5em, spacing: 0.65em)
  #for step in spine.plan [
    + #strong[#step.label.] #render-md(step.text)
  ]
]

#render-md(spine.ask)

#v(0.4em, weak: true)
#cn.at("signoff", default: "Best regards,") \
#strong[#profile.name]

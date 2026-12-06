# GRILL ROUND 2 -- topic: Polish cv.md (voice, length, identity)
# STANCE: long horizon. The current code is evidence, not authority.
#
# KEYS:  ]q / [q  next / previous section
#        <Space>  select the option on this line
#        >>       write a reply under this line
#        :wq      send       :q!  quit without changes, then choose
#
# The recommended option is selected. Change it only if you disagree.
# Write a reply only where you disagree or know more.

## Q1 [style.metrics] -- Which numbers must stay in the CV?

CONTEXT:
  Your answer: no. '160+ repos' reads as agent-mined. A reader values
  consequence, not count.
  Rule proposal: max 1 number per bullet, max approx 1 in 3 bullets with
  a number. Keep only numbers a stranger feels: 3 months to 19 days, 26h
  to 4.5h, ramp halved.
  Other bullets show impact by consequence: who adopted it, what it made
  possible, what stopped.

OPTIONS:
  [x] A. Felt numbers only, 1 in 3  (RECOMMENDED)
         Clean and credible. Drops many true but dull counts.
  [ ] B. No numbers outside top summary
         Very calm. Loses evidence in the body.
  [ ] C. Keep current number density
         Max evidence. Reads as a dashboard.

## Q2 [style.impact] -- Which voice must a proof point use?

CONTEXT:
  Sketch of one bullet (Takeda, CMDB provider) in three voices:
  A (now): Engineered a Go Terraform provider ... after testing 1,000+
  apps, into a sharded control plane ...
  B (consequence): Turned a stalled CMDB-compliance mandate into
  something developers stopped noticing: plans run offline, with no
  credentials, and still pass audit.
  C (problem-move-result): Problem: compliance checks blocked every
  plan. Move: rebuilt as a Go control plane. Result: audit evidence with
  zero developer friction.

OPTIONS:
  [ ] A. B: consequence voice  (RECOMMENDED)
         Subtle, human, story-like. Needs care to stay concrete.
  [ ] B. C: problem-move-result
         Clear structure. Can read as a template.
  [x] C. Mix: B, with C for top 3
         Story plus 3 crisp case studies. More edit work.

## Q3 [goal.length] -- Which length rule must the CV obey?

CONTEXT:
  You like approx 3 pages. You also picked '2 pages, older roles
  compressed'.
  Shared need: keep the history that supports the thrust, and stay
  readable.
  Assumption under the clash: page count decides readability. The real
  lever can be page 1.

OPTIONS:
  [x] A. Page 1 complete, total <= 3  (RECOMMENDED)
         Page 1 alone sells you. Older roles stay if they support the
         thrust.
  [ ] B. Hard 2 pages
         Forces cuts. Loses Pan-Net/Citrix depth.
  [ ] C. 3 pages, no page-1 rule
         Least work. Key wins can fall below the fold.

DIAGRAM:
          need: readable AND keeps supporting history
           /                                    \
    want: 2 pages                          want: ~3 pages
           \__ assumption: length = skim cost __/
    break it: page 1 carries the whole case; pages 2-3 are depth

## Q4 [identity.title] -- Which title must the current Takeda role show?

CONTEXT:
  Workday title: Senior Platform Engineering Manager. Function:
  Principal / Staff, architect plus engineer plus mentor.
  Background checks see the HR title. A different title can look like
  inflation.

OPTIONS:
  [x] A. HR title, function in subline  (RECOMMENDED)
         Senior Platform Engineering Manager, then 'Principal-level
         platform architect and engineer'. Safe and honest.
  [ ] B. Function title only
         Principal Platform Engineer. Clean signal. Risk at background
         check.
  [ ] C. Dual: 'Principal Platform Engineer (HR: ...)'
         Both visible. Slightly clumsy.

## Q5 [identity.headline] -- Which headline must the top of the CV show?

CONTEXT:
  You named three hats: architect, lead engineer, mentor/manager.
  Sketch headline: 'Principal Platform Engineer: architect who ships the
  code and grows the people who keep it'.

OPTIONS:
  [x] A. Principal Platform Engineer + 3 hats line  (RECOMMENDED)
         Target role first; hats as subline. Matches goal.target.
  [ ] B. Platform Architect & Engineer
         Shows the archi-engineer mix. Weaker match on ATS for
         'Principal'.
  [ ] C. Keep current headline
         No change. Keeps 'Solutions Architect' split.

## Q6 [structure.dedupe] -- How must the CV remove repeated text?

CONTEXT:
  Now: abstract in YAML front matter and the same text in the body;
  skills listed per role and in 4 skill groups.
  Proposal: one summary; per-role skills lines removed; one compact
  skills section for ATS.

OPTIONS:
  [x] A. One summary, one skills section  (RECOMMENDED)
         Less repetition, more room for story. ATS still finds keywords.
  [ ] B. Keep per-role skills, drop groups
         Context per job. Repeats tools often.
  [ ] C. Keep both
         Max keywords. Most repetition.

## TERMS

  Target role: The one job title that the CV must win first: Principal /
  Staff Platform Engineer.
  Proof point: One bullet with an action, a scope and a visible result.
  The result can be a number or a named consequence.
    Avoid: achievement, win
  Felt number: A number that a stranger understands without context, for
  example a lead time change.
  Page 1: The first printed page. It must carry the whole case for the
  target role.
  HR title: The job title in the employer system of record.

# GRILL ROUND 4 -- topic: Polish cv.md (adversarial stress test)
# STANCE: long horizon. The current code is evidence, not authority.
#
# KEYS:  ]q / [q  next / previous section
#        <Space>  select the option on this line
#        >>       write a reply under this line
#        :wq      send       :q!  quit without changes, then choose
#
# The recommended option is selected. Change it only if you disagree.
# Write a reply only where you disagree or know more.

## Q1 [waf.cost-overhead-cap] -- How much tailoring per application must we allow?

CONTEXT:
  Cost lens: each tailored ad can cost hours. One cv.md feeds PDF, DOCX,
  HTML, LinkedIn (justfile).
  Proposal: no per-ad forks. Per-ad change is only the summary's last
  sentence, kept in applications/.

OPTIONS:
  [x] A. One source, per-ad summary line only  (RECOMMENDED)
         Cheap to tailor. Less fit per ad.
  [ ] B. Fork cv.md per ad
         Best fit. Drift and upkeep cost.

## Q2 [waf.concurrency] -- Which source must win when CV and LinkedIn differ?

CONTEXT:
  Contention lens: cv.md and LinkedIn (linkedin-raw.md, linkedin-sync)
  can diverge, esp. the HR title and dropped numbers.
  A recruiter compares both.

OPTIONS:
  [x] A. cv.md is master; sync LinkedIn after  (RECOMMENDED)
         One truth. Needs a manual LinkedIn edit step.
  [ ] B. Let them differ
         No work. Risk of visible mismatch.

## Q3 [waf.partial-salvage] -- How must the rewrite proceed so partial work stays usable?

CONTEXT:
  Salvage lens: a rewrite can stall half way. A half-new CV mixes two
  voices.
  Proposal: rewrite in slices, each commit renders: page 1 first, then
  Takeda, then history, then tail.

OPTIONS:
  [ ] A. Page-1-first slices, each shippable  (RECOMMENDED)
         Value early. Brief voice mix in body.
  [x] B. One big rewrite on a branch
         One voice. Nothing usable until done.

## Q4 [waf.cold-start] -- How must we read results from few readers?

CONTEXT:
  Small-N lens: 3 cold readers and 10 applications are small samples.
  One reader can swing the result.
  Proposal: treat the reader test as a kill signal only, not as proof.

OPTIONS:
  [x] A. Reader test = kill signal only  (RECOMMENDED)
         Honest about N=3. Needs judgement too.
  [ ] B. Wait for 10 applications
         More data. Slow feedback, weeks.

## Q5 [waf.falsifiable-hypotheses] -- Which pass/kill hypotheses must gate the new CV?

CONTEXT:
  H1: 3 of 3 cold readers name role, level and >= 2 case studies after
  10 s on page 1. Kill: < 2 of 3.
  H2: ATS match >= 80% on 3 Principal Platform ads. Kill: < 70% on any.
  H3: page 1 holds headline, summary, 3 case studies. Kill: any falls to
  page 2 in PDF.
  H4: no number in the CV lacks a source in repos or notes. Kill: 1
  unsourced number.

OPTIONS:
  [x] A. Accept H1-H4  (RECOMMENDED)
         Clear pass/kill gates.
  [ ] B. H3 and H4 only
         Cheap and mechanical. No reader signal.

## TERMS

  Page 1: The first printed page. It carries the whole case for the
  target role.
  Case study: One of the top 3 proof points, written as problem, move,
  result.
    Avoid: highlight, story
  Cold reader: A person who has not seen the CV before and reads it for
  10 s.

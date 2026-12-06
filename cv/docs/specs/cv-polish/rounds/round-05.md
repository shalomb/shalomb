# GRILL ROUND 5 -- topic: Polish cv.md (final review)
# STANCE: long horizon. The current code is evidence, not authority.
#
# KEYS:  ]q / [q  next / previous section
#        <Space>  select the option on this line
#        >>       write a reply under this line
#        :wq      send       :q!  quit without changes, then choose
#
# The recommended option is selected. Change it only if you disagree.
# Write a reply only where you disagree or know more.

## REVIEW

  TREE
  goal
    stance ............ rewrite freely; a CV, not a resume
    target ............ Principal / Staff Platform Engineer (architect + engineer + mentor)
    sentence .......... fit in 10 s; reader test + ATS >= 80%
    negative .......... no inflated numbers, no confidential detail, no buzzwords
    pains ............. all 7; drop raw repo counts
    length ............ page 1 carries the case; total <= 3 pages
  style
    impact ............ consequence voice; problem-move-result for 3 case studies
    metrics ........... felt numbers only; 1 per bullet max; ~1 in 3 bullets
  identity
    title ............. HR title 'Senior Platform Engineering Manager' + Principal-level subline
    headline .......... Principal Platform Engineer + 3-hats subline
  structure.dedupe .... one summary; one skills section
  content
    case-studies ...... lead time 3mo->19d; PR merge 26h->4.5h; CMDB pivot
    history ........... Takeda/Accenture full; Pan-Net 3; Box+Dice 2; Citrix 2; freelance 1
    ai ................ one case study + OSS; named once in summary
    oss ............... terrapyne, agent-skills, inji
    tail .............. 1 quote, interests; drop Profiles; trim Training
  waf
    cost .............. one source; per-ad summary line only
    concurrency ....... cv.md master; LinkedIn after
    salvage ........... one full rewrite on a branch
    cold-start ........ reader test = kill signal
    hypotheses ........ H1-H4

  ARTEFACTS (cv/docs/specs/cv-polish/)
    spec.md, decision-tree.md, GLOSSARY.md, rounds/
    No ADR / C4 / .feature: reasons in spec.md.

  NEXT
    Rewrite cv.md in a worktree branch; gate on H3 (PDF page 1) and H4 (sources).

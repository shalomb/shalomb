# GRILL ROUND 1 -- topic: Polish cv.md (goal round)
# STANCE: long horizon. The current code is evidence, not authority.
#
# KEYS:  ]q / [q  next / previous section
#        <Space>  select the option on this line
#        >>       write a reply under this line
#        :wq      send       :q!  quit without changes, then choose
#
# The recommended option is selected. Change it only if you disagree.
# Write a reply only where you disagree or know more.

## Q1 [stance] -- How much authority must the current cv.md have?

CONTEXT:
  cv.md has 245 lines. A large overhaul commit (aa5681a) is recent.
  Long horizon: the text is raw material. We can cut, merge or rewrite
  any section.

OPTIONS:
  [x] A. Raw material, rewrite freely  (RECOMMENDED)
         Best result. More diff to review.
>> Write as a curriculum vitae, not a resume. Focus on the story of the engineer, not the story of the job search. Use the CV as a tool to get interviews for the target role. Keep the CV concise and focused on measurable achievements, avoiding generic buzzwords and inflated claims.
>> I like the length (3 pages), and would like to have each section speak less
>> to technologies but more to outcomes and impact. But to do this without
>> each bullet point being about numbers - there have to be subler ways of
>> talking about impact.
  [ ] B. Keep structure, polish wording
         Small diff. Keeps current weak points in the structure.

## Q2 [goal.target] -- Which role must this CV win first?

CONTEXT:
  The headline says 'Principal Platform Engineer & Solutions Architect'.
  The current title is 'Cloud DevOps Principal Engineer'. TODO.md lists
  alternative headline options.
  One target lets every bullet point to one story.

>> My current workday title is 'Senior Platform Engineering Manager'
>> Functionally my job is that of a Principal / Staff Platform Engineer. I want to keep the CV focused on this role, and not dilute it with other roles like Head of Platform / Eng Manager. A lot of the work I do currently is Archi-Engineering and I wear the hat of both a Cloud/Platform Solutions Architect, a Lead/Principal Engineer as well as a Mentor/Manager.

OPTIONS:
  [x] A. Principal / Staff Platform Engineer  (RECOMMENDED)
         Matches recent work. IC track, hands-on story.
  [ ] B. Solutions / Cloud Architect
         Higher-level story. Less code detail.
  [ ] C. Head of Platform / Eng Manager
         Leadership story. Needs more people and budget proof.
  [ ] D. Two variants from one source
         Covers both tracks. Needs tailoring machinery and upkeep.

## Q3 [goal.pains] -- Which pains are true for the current CV? Strike the false ones, add others.

CONTEXT:
  I read cv.md. These are my draft pains (UDEs). Delete a line to strike
  it.

OPTIONS:
  [x] A. All pains below are true  (RECOMMENDED)
         1 summary text twice (abstract and body). 2 bullets are dense
         with numbers and tools; hard to scan in 7 s. 3 numbers conflict
         (160+ vs 170+ repos, 80+ modules everywhere). 4 headline title
         differs from real job titles. 5 too long: approx 3 pages. 6
         AI-agent framing can read as hype. 7 skills lists repeat the
         bullets.
>> Not sure any reader would appreicate 160/170+ repos as a metric, would
>> they?
>> This CV was produced by an agent looking through all the github
>> repositories I have contributed to or impacted.
  [ ] B. Only 2, 3, 5 are true
         Density, consistency, length. Keep summary and AI framing.
  [ ] C. Other: write with >>
         You give the list.

## Q4 [goal.sentence] -- Which goal sentence and measure must we use?

CONTEXT:
  A goal with no measure is a wish.
  Sketch: a recruiter reads the top third and can say role, level and 3
  proofs.

OPTIONS:
  [ ] A. Interviews for target role
         Goal: a principal-level hiring manager sees fit in 10 s.
         Measure: callback rate on next 10 applications.
  [ ] B. Reader test only
         Measure: 3 cold readers name role, level and top 3 wins after a
         10 s skim.
  [x] C. ATS plus reader test  (RECOMMENDED)
         Add: ATS keyword match >= 80% on 3 target job ads. More work
         per ad.

## Q5 [goal.length] -- Which length must the main CV have?

CONTEXT:
  Senior EU/UK readers accept 2 pages. Older roles (pre-2015) take
  approx 30% of the text now.

OPTIONS:
  [x] A. 2 pages, older roles compressed
         Pre-2017 roles get 1 line each. Some history lost.
>> Keep the pertinent history that will support the gist/thrust of the CV.
  [ ] B. 2 pages main plus long web version  (RECOMMENDED)
         PDF is short; shalomb.id keeps full detail. Two outputs from
         one source.
  [ ] C. Keep approx 3 pages
         No loss. Readers skim and miss key wins.

## Q6 [goal.negative] -- If the CV gets more direct, which bad effect must we prevent?

CONTEXT:
  Negative branches become anti-goals.
  Delete the lines that do not apply.

OPTIONS:
  [x] A. All three apply  (RECOMMENDED)
         No invented or inflated numbers. No employer-confidential
         detail. No generic buzzword tone that hides the real engineer.
  [ ] B. Only truth and confidentiality
         Tone is free to change.

## TERMS

  Target role: The one job title that the CV must win first.
  Headline: The title line under the name at the top of the CV.
    Avoid: tagline, title bar
  Proof point: One bullet with an action, a scope and a measured result.
    Avoid: achievement, win
  Summary: The short paragraph under the headline.
    Avoid: abstract, profile

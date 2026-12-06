# Decision tree: polish cv.md

Stance: long horizon. The current `cv.md` is raw material, not authority.
Rounds: [rounds/](rounds/).

| Node | State | Decision | Reason |
| :--- | :---- | :------- | :----- |
| stance | settled | Rewrite freely. Write a CV (story of the engineer), not a job-search resume. | R1 |
| goal.target | settled | Target role: Principal / Staff Platform Engineer. Hybrid of architect, lead engineer and mentor. No manager track. | R1 |
| goal.sentence | settled | A principal-level hiring manager sees fit in 10 s. Measure: 3 cold readers name role, level and top 3 wins; ATS match >= 80% on 3 target ads. | R1 |
| goal.negative | settled | Anti-goals: no invented or inflated numbers; no confidential detail; no buzzword tone. | R1 |
| goal.pains | settled | All 7 pains accepted. Raw repo counts are agent-mined; drop them (see style.metrics). | R1, R2 |
| goal.length | settled | Page 1 carries the whole case; total <= 3 pages; older roles stay only if they support the thrust. | R2 (cloud resolved) |
| style.impact | settled | Consequence voice for proof points; problem-move-result for the top 3 case studies. | R2 |
| style.metrics | settled | Felt numbers only; max 1 per bullet; approx 1 bullet in 3 has a number. | R2 |
| identity.title | settled | Takeda role shows HR title 'Senior Platform Engineering Manager' with subline 'Principal-level platform architect and engineer'. | R2 |
| identity.headline | settled | Headline: Principal Platform Engineer, plus a 3-hats subline (architect, engineer, mentor). | R2 |
| structure.dedupe | settled | One summary; remove per-role skills lines; one compact skills section. | R2 |
| content.case-studies | settled | Page 1 case studies: (1) infra lead time 3 months to 19 days; (2) PR merge 26h to 4.5h via bounded AI guardrails; (3) CMDB provider pivot to credential-free control plane. | R3 |
| content.history | settled | Takeda, Accenture full. Pan-Net 1 block, 3 bullets. Box+Dice 2. Citrix 2. Freelance 1 line. | R3 |
| content.ai | settled | AI appears as one case study plus open source; summary names it once, plainly. | R3 |
| content.oss | settled | Keep terrapyne, agent-skills, inji; 1 line each, why it matters. | R3 |
| content.tail | settled | Keep 1 recommendation quote and Interests; drop Profiles; trim Training. | R3 |
| waf.cost-overhead-cap | settled | One source; per-ad change is only the summary's last line, kept in applications/. | R4 |
| waf.concurrency | settled | cv.md is master; sync LinkedIn after each release. | R4 |
| waf.partial-salvage | settled | One complete rewrite on a branch (single voice); merge only when H3 and H4 pass. | R4 (changed from slices) |
| waf.cold-start | settled | Reader test is a kill signal, not proof. | R4 |
| waf.falsifiable-hypotheses | settled | H1-H4 as in spec.md. | R4 |

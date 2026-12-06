---
title: Shalom Bhooshi
pagetitle: Shalom Bhooshi - Principal Platform Engineer
author: "[shalomb.id/story](https://shalomb.id/story/) ◦ [github.com/shalomb](https://github.com/shalomb) ◦ [linkedin.com/in/shalombhooshi](https://www.linkedin.com/in/shalombhooshi) ◦ [s.bhooshi@gmail.com](mailto:s.bhooshi@gmail.com)"
abstract: >
  I build platforms that let engineers in regulated enterprises ship fast
  without cutting corners. Over 20 years, from Citrix and Deutsche Telekom's
  pan-European telco cloud to Takeda's GxP-regulated AWS estate, I have been
  architect, hands-on engineer, and mentor at once. Today that is an internal
  developer platform (AWS, Kubernetes, Serverless, Terraform, DevSecOps
  guardrails) that some 300 product teams build on. My focus: compliance by
  design, where teams on our golden paths inherit GxP controls by default, and
  outcome engineering (o16g): coding agents that work inside guardrails to
  ship clean code and verified outcomes.
---

# Shalom Bhooshi

*Principal Platform Engineer: architect, hands-on engineer, mentor*

Bratislava, Slovakia ◦ [shalomb.id/story](https://shalomb.id/story/) ◦ [github.com/shalomb](https://github.com/shalomb) ◦ [linkedin.com/in/shalombhooshi](https://www.linkedin.com/in/shalombhooshi) ◦ [s.bhooshi@gmail.com](mailto:s.bhooshi@gmail.com)

I build platforms that let engineers in regulated enterprises ship fast without cutting corners. Over 20 years, from Citrix and Deutsche Telekom's pan-European telco cloud to Takeda's GxP-regulated AWS estate, I have been architect, hands-on engineer, and mentor at once. Today that is an internal developer platform (AWS, Kubernetes, Serverless, Terraform, DevSecOps guardrails) that some 300 product teams build on. My focus: compliance by design, where teams on our golden paths inherit GxP controls by default, and outcome engineering (o16g): coding agents that work inside guardrails to ship clean code and verified outcomes.

## Selected Case Studies

- **Regulated lead time (Takeda):** In a GxP estate serving some 300 product teams across nine business units, new AWS infrastructure took about three months to approve and build. I moved delivery onto self-service build tooling with the compliance checks in the default path, so approval arrives with the build. Lead time fell to 19 days.
- **Golden paths that stay golden (Takeda):** 84+ Terraform Building Blocks had drifted from their template over the years, so every fix meant 84 fixes. I made the template the single statement of intent and built an Issue-Ops engine that turns one reviewed change into pull requests across the fleet, each gated by the same checks.
- **Compliance without friction (Takeda):** A CMDB mandate meant every Terraform plan had to read ServiceNow and LeanIX, with credentials spread across hundreds of workspaces. I wrote a Go Terraform provider, proved it on 1,025 applications and a 75-application pilot, then designed a sharded control plane that holds the credentials in one place and lets plans run offline.
- **Agents inside guardrails (Takeda):** Agents made code cheap and review the bottleneck. I put coding agents inside deterministic Terraform and Harness pipelines, fenced by ADRs, BDD specs, and TDD, so reviewers check intent rather than syntax. Median PR merge time fell from 26 hours to 4.5, with no control loosened.

## Professional Experience

### [Takeda Innovations Slovakia](https://www.takeda.com/sk-sk/who-we-are/icc/)

Bratislava, Slovakia ◦ Regulated Enterprise / Biopharma

Takeda's Bratislava [Innovation Capability Center](https://jobs.takeda.com/en/innovation-capability-centers), one of five global ICC hubs, delivering data, digital, and cloud platforms to the biopharma group, including its GxP-regulated estate.

#### Senior Platform Engineering Manager (Principal-level platform architect and engineer), Global Supply Chain AI and Data

*Jun 2025 – Present*

- **Self-service Internal Developer Platform:** Built the self-service Terraform module catalogue that product squads use to provision their own regulated AWS environments in hours instead of weeks; 160+ product repositories now build on it.
- **Audit-ready by default:** Made compliance evidence a by-product of normal engineering: decisions live as reviewed ADRs, documentation is checked in CI, and the release pipeline design attaches signed evidence instead of manual sign-off packs.
- **Brownfield migration:** Directing a distributed CloudFormation-to-Terraform migration of 20 regulated applications, with Python discovery and generation tooling that imports nothing until its plan shows zero destroys.
- **Fleet upkeep:** Automated the routine care of the module fleet, from secret-free PR checks and native `terraform test` to nightly RDS engine upgrades, so platform engineers spend their time on design, not chores.
- **Growing maintainers:** Mentored distributed engineers in cloud architecture, Go, and Python until the shared platform repositories were owned by the squads that use them: 75+ engineers now maintain and extend them, not a central team.

#### Cloud DevOps Lead Engineer, Cloud and DevSecOps Platforms

*Apr 2025 – Jun 2025*

- **Paved road on request:** Stood up [Harness](https://www.harness.io/products/continuous-delivery) IDP/CD on Amazon EKS with Terraform Cloud workspace vending and Vault JWT auth, so a new squad gets a governed, PR-validated workspace by asking for one.
- **DevSecOps advisory:** Advised product squads on DevSecOps practice, deployment architecture, and the order in which to onboard to the regulated cloud.

#### Cloud DevOps Lead Engineer, Cloud Solutions Engineering

*Jun 2022 – Apr 2025*

- **Team leadership:** Led the DevOps team that designed and delivered regulated AWS architectures for core enterprise platforms such as Veeva Vault, Benchling, and BigID.
- **Reusable baselines:** Wrote the foundational Terraform modules, release pipelines, and governance baselines that became the default starting point for solution repositories across nine business units.
- **Quality gates:** Brought `pytest`, `ruff`, and `mypy` into CI so schema and policy mistakes fail before review, not in production.
- **Hiring & onboarding:** Hired cloud engineers and rebuilt onboarding around peer review and psychological safety; ramp-up time halved, from 6-8 weeks to 3-4.

### [Accenture Technology Solutions Slovakia](https://www.accenture.com/sk-en)

Bratislava, Slovakia ◦ Enterprise Consulting

Accenture's Bratislava technology delivery centre, building cloud migrations and enterprise software for clients across Europe.

#### DevOps Lead, Global Travel & Expenses Platform

*Jan 2022 – May 2022*

- **Azure migration:** Headed a six-engineer team moving a global travel and expenses platform from VMware/RHEL to Azure, folding scattered Ansible, CI/CD, and reporting into one delivery path.

#### DevOps Architect, Image Automation AI/ML Accelerator

*Jul 2021 – Jan 2022*

- **Cloud & ML architecture:** Designed the AWS and Kubeflow platform (EKS, SageMaker, Lambda, Terraform) behind an anomaly-detection ML accelerator, inside an 11-person cross-functional product team.
- **Product governance:** Sat on the product steering committee, shaping cloud security, FinOps controls, backlog priorities, and client architecture proposals.

### [Deutsche Telekom Pan-Net](https://www.telekom.com/en/newsroom/latest-updates/news/2016/8/deutsche-telekoms-pan-european-network-takes-shape)

Bratislava, Slovakia ◦ Telco Cloud / NFVi

Founded in Bratislava in 2015 to build Deutsche Telekom's [pan-European network](https://www.telekom.com/en/newsroom/latest-updates/news/2016/8/deutsche-telekoms-pan-european-network-takes-shape): an OpenStack cloud hosting virtualised network functions (NFVi/VNFs) and shared IT platforms for DT's European operators. Now Deutsche Telekom Cloud Services.

#### Technical Lead & Cloud Infrastructure Engineer, IT PaaS

*Jun 2019 – May 2021*

- **Telco PaaS lead:** Owned architecture and delivery of five managed PaaS products (databases, load balancing, backup, archival, monitoring) that Deutsche Telekom's national operators consumed as a service.
- **APIs & Kubernetes:** Wrote Go and Python service APIs and steered Kubernetes and Istio adoption through cross-operator design reviews.

#### Cloud Infrastructure Engineer, NFVi DevOps

*Feb 2018 – May 2019*

- **CI/CD as a service:** Ran a highly available GitLab CI/CD service that onboarded telco network functions across European clouds, and coached teams into GitOps.

#### Cloud Infrastructure Engineer, Application Orchestration

*Aug 2017 – Jan 2018*

- **VNF orchestration:** Developed the orchestrator that deployed, upgraded, healed, and scaled virtual network functions on OpenStack and OpenContrail (Python, Ansible, TOSCA).

### [Box+Dice (BDSK)](https://www.mrisoftware.com/au/products/box-and-dice)

Bratislava, Slovakia ◦ B2B SaaS / CRM

Bratislava engineering office of Box+Dice, a Melbourne-based real-estate CRM SaaS used by Australian agencies; acquired by MRI Software in 2021.

#### Lead Site Reliability Engineer / Senior Systems Engineer

*Oct 2015 – Jun 2017*

- **Cross-timezone SRE:** Kept a CRM SaaS platform for 250+ Australian and New Zealand estate agencies available and secure from Central Europe, across a nine-hour time difference.
- **Datacenter to AWS:** Moved production from XenServer clusters to AWS with Terraform and Ansible, making releases more reliable and costs visible.
- **Strategy & hiring:** Advised the executive committee on systems strategy and budget, and owned hiring, mentoring, and blameless post-mortems for production incidents.

### [Citrix Systems UK Ltd](https://www.citrix.com/solutions/hdx)

Cambridge, United Kingdom ◦ Enterprise Software

Citrix's Cambridge R&D centre, working on the XenApp and XenDesktop virtual application and desktop products and the XenServer hypervisor.

#### Senior Software Test Engineer, Engineering Productivity

*Jul 2010 – Aug 2015*

- **Private test cloud:** Ran `OneLab`, a self-service private cloud (Apache CloudStack, XenServer) on which 65+ Citrix engineering teams tested desktop products continuously: platform engineering before it had the name.
- **OS image factory:** Created `vizor`, an image factory that produced 800+ Windows and Enterprise Linux OS combinations on demand for XenServer, VMware, Hyper-V, and CloudStack.

### IT Freelancer

Greater London, United Kingdom ◦ SMB Infrastructure & Web

Early-career independent consulting covering office infrastructure, networking, and Linux web hosting for small and medium business clients.

#### Independent IT & Network Consultant

*Aug 2002 – Dec 2007*

- **SMB infrastructure:** Designed and ran office networks, firewalls, VPNs, and Linux web hosting for small London businesses.

## Selected Open Source

- [terrapyne](https://github.com/shalomb/terrapyne#readme) (Python, Pydantic, Terraform Cloud): Typed Python SDK and CLI for Terraform and Terraform Cloud, specified in [Gherkin](https://github.com/shalomb/terrapyne/tree/main/tests/features) and documented with [ADRs and C4](https://github.com/shalomb/terrapyne/tree/main/docs/explanation/architecture): the discipline I ask of platform teams, applied to my own code.
- [agent-skills](https://github.com/shalomb/agent-skills/tree/main/skills) (Python, Shell, Agent Skills Spec): Versioned, tested skills for AI coding agents ([agentskills.io](https://agentskills.io/specification) spec): how I keep agents inside guardrails in my own daily work.
- [inji](https://github.com/shalomb/inji/releases) (Python, PyPI): Jinja2 renderer on [PyPI](https://pypi.org/project/inji/) for layered 12-factor configuration and DRY CI templates, maintained for over six years.

## Skills

### Platform & Architecture

Platform Engineering, Internal Developer Platforms (IDP), Golden Paths, Solution Architecture, Site Reliability Engineering (SRE), FinOps

### DevSecOps & Compliance

DevSecOps, Regulated Cloud Compliance (GxP, GAMP 5 Second Edition), Policy as Code (Sentinel), Secrets Management (HashiCorp Vault), Infrastructure as Code (Terraform, Terraform Cloud), CI/CD (GitHub Actions, Harness)

### Leadership & Ownership

Technical Leadership, Platform Product Ownership, Architecture Decision Records (ADRs), Mentoring, Hiring, Inner Source, SAFe

### Engineering

AWS (EKS, Lambda, RDS), Kubernetes, Serverless, Go, Python, Custom Terraform Providers, AI Coding Agents, TDD / BDD

## Education

### BSc (Hons) Computer Networks, First-Class Honours (1:1)

*Sep 2008 – May 2010* ◦ [Sheffield Hallam University](https://www.shu.ac.uk/), Sheffield, United Kingdom

## Languages

English (Native or Bilingual) · Slovak (Elementary) · French (Elementary)

## Certifications and Selected Training

### Certifications

- [Certified Kubernetes Administrator (CKA)](https://training.linuxfoundation.org/certification/certified-kubernetes-administrator-cka/), Sep 2021
- [DevOps Institute DevOps Leader (DOL)](https://www.devopsinstitute.com/courses/devops-leader/), Jan 2022
- Scaled Agile, Inc., [SAFe Practitioner](https://support.scaledagile.com/s/article/Exam-Details-SP-SAFe-Practitioner), Feb 2022

### Selected Training

- [Advanced Architecting on AWS](https://aws.amazon.com/training/classroom/advanced-architecting-aws/), Jun 2025
- Generative AI Bootcamp, Oct 2024
- Design Thinking Immersive Training, Sep 2022

## Professional Recommendations

> "Shalom always stood out as the guy in the room with the initiative (backed by his skills) and solutions to our challenges. His deep expertise in Cloud Engineering, DevOps, and coding allowed him to implement scalable and maintainable solutions that empowered his colleagues to work more efficiently."
>
> Andrei Banaru, CCSP | 6x AWS Certified | Splunk Core Certified Consultant

> "When it comes to managing Linux I have never met anyone more knowledgeable. I cannot recommend Shalom highly enough."
>
> Ben Davies, Engineering & Technology Leader | Platform Engineering

[View all recommendations on LinkedIn](https://www.linkedin.com/in/shalombhooshi/details/recommendations/?detailScreenTabIndex=0)

## Interests

Building small developer CLIs in Go and Python ([github.com/shalomb](https://github.com/shalomb)), experimenting with deterministic coding-agent harnesses and execution guardrails, and [Advent of Code](https://adventofcode.com/).

Fatherhood, [road cycling and mountain biking](https://www.strava.com/athletes/66934418), outdoors, reading, guitars and music.

<!-- Verified: 6E58 CBDB 4D4F FAF0 9114 7297 3849 5CCA 2D2E F563 -->

---
title: Shalom Bhooshi
pagetitle: Shalom Bhooshi — Curriculum Vitae
author: "[shalomb.id](https://shalomb.id/) ◦ [github.com/shalomb](https://github.com/shalomb) ◦ [s.bhooshi@gmail.com](mailto:s.bhooshi@gmail.com)"
abstract: >
  I build the engineering foundations other teams ship on. After 20 years in
  infrastructure and platform engineering (test clouds at Citrix, OpenStack at
  Deutsche Telekom, regulated AWS at Takeda), I hold one firm view: speed,
  quality, and compliance come together or not at all. Fast, verifiable
  feedback is what makes organisations antifragile. I like curated building
  blocks, clear standards, and tools that are easy to learn, hard to misuse,
  and well-defined enough for both engineers and coding agents to amplify
  safely.
---

### What I do

- Engineering foundations: curated building blocks, reference patterns, executable tests, and continuous compliance gates for human- and agent-authored code.
- Software and platform engineering: Go providers, Python SDKs, code generators, and small CLI tools that cut boilerplate and prevent drift.
- Supply chain and security: component curation, dependency hygiene, policy as code, secrets in Vault, and automated checks in CI.
- Culture and delivery: mentoring distributed teams, lean human-first architecture decisions, Git-backed knowledge, and communities of practice.

### Professional Experience

#### [Takeda Innovations Slovakia](https://www.takeda.com/sk-sk/who-we-are/icc/)

Bratislava, Slovakia ◦ Pharmaceuticals

[Takeda Innovation Capability Solutions and Services](https://www.takeda.com/sk-sk/who-we-are/icc/) supports Takeda, a biopharmaceutical company, with data and digital technology.

##### Cloud DevOps Principal Engineer, Global Manufacturing - Data and Digital

*Jun 2025 → Present*

- Turned a shared AWS Building Block catalogue (160+ reusable Terraform modules) into self-service IaC foundations that cut environment delivery from weeks to hours and absorb security, encryption, IAM, and compliance boilerplate by default, with 86% of consuming repositories owned directly by product squads outside central delivery.
- Own automated pull-request quality gates and central maintenance tooling across the module catalogue so security, testing, and documentation stay current without manual drift.
- Built a custom Go Terraform provider and evolved it into a centralised, CMDB-backed governance engine tested across 1,000+ applications, eliminating tagging drift without exposing credentials to product workspaces.
- Led the migration of legacy CloudFormation estates onto standardised Terraform modules using a Python discovery and code-generation approach, bringing 744 live AWS resources across 19 regulated applications under modern IaC with zero unintended destroys.
- Shape bounded agentic engineering workflows: contribution contracts and automated validation so peers across teams can author trusted internal agent skills, conversational intake handing typed specifications to deterministic delivery pipelines, read-only governance context (MCP), and Git-backed troubleshooting knowledge usable by engineers and coding agents alike.
- Drive human-first architecture governance and continuous compliance: lean RFC/ADR workflows that keep human judgment legible as AI scales, deterministic pull-request automation for regulated compliance artefacts, and closed-loop FinOps rightsizing turning cloud telemetry directly into reviewable pull requests.
- Run policy-as-code compliance (Sentinel) and Vault-backed credential governance across 1,500+ Terraform Cloud workspaces, partnering with central platform teams on golden-path vending in GitHub Actions and Harness IDP/CD.
- Seed reusable frameworks and repositories (100+ repos now independently maintained by 75+ peers); mentor engineers across regions on cloud patterns, Go, and modern Python (`uv`, `mypy`, `ruff`, `pytest`).

*Skills:* Engineering Standards, Platform Engineering, Go, Python (`uv`, `mypy`, `ruff`, `pytest`), Terraform Cloud, AWS (EKS, Bedrock), Agentic Coding & Harnesses, Harness IDP/CD, GitHub Actions, HashiCorp Vault, Sentinel, BDD/ADRs, Docker, JFrog Artifactory

##### Cloud DevOps Lead Engineer, DevSecOps

*Apr 2025 → Jun 2025*

- Built [harness.io](https://www.harness.io/products/continuous-delivery) IDP/CD capabilities and automated PR validation for Terraform Building Blocks.
- Advised product teams on deployment patterns, onboarding, DevSecOps practice, and sequencing platform adoption.

*Skills:* DevSecOps, harness.io, EKS/Kubernetes, Docker, Python, Bash, Terraform Cloud, JFrog Artifactory, GitHub Enterprise, SAFe/ScrumXP

##### Cloud DevOps Lead Engineer, Cloud Solutions Engineering

*Jun 2022 → Apr 2025*

- Standardised cloud delivery across 50+ solution repositories and built the Solution Build System, cutting regulated infrastructure turnaround from three months to under three weeks and team onboarding from weeks to days across ~300 product teams (including Veeva Vault, Benchling, and BigID).
- Led the DevOps team designing AWS solutions for product teams across manufacturing, quality, R&D, and enterprise business units.
- Authored foundational Terraform Building Blocks, build and release pipelines, and cloud governance rules.
- Introduced automated testing and quality gates (`pytest`, `ruff`, `mypy`) across team repositories.
- Hired for the cloud chapter and mentored its engineers, building a culture where people feel safe to ask questions and admit mistakes.

*Skills:* Amazon AWS (EC2, EKS, Serverless), Kubernetes, Terraform Cloud, Python, Go, Bash, GitHub Actions, JFrog Artifactory, SAFe/Scrumban

#### [Accenture Technology Solutions Slovakia](https://www.accenture.com/sk-en)

Bratislava, Slovakia ◦ Enterprise Client Solutions

The [Accenture Danubia ATC](https://www.accenture.com/ie-en/services/technology/delivery-centers) is a technology delivery centre that serves international enterprise clients.

##### DevOps Lead, Global Travel & Expenses Platform

*Jan 2022 → May 2022*

- Led the DevOps work in an infrastructure team moving a global travel and expenses platform from on-premises VMWare to Azure. Merged the IaC, improved CI/CD and wrote custom automation, monitoring and reporting.

*Skills:* SAFe/Scrumban, Cloud Lift-and-Shift (IaC Consolidation), VMWare, RHEL, Ansible/IaC

##### DevOps Architect, Image Automation AI/ML Accelerator

*Jul 2021 → Jan 2022*

- Led DevOps for an AI/ML accelerator that showed Intelligent Image Automation finding infrastructure anomalies. Worked on solution design, IaC, CI/CD, cloud security and cost.

*Skills:* DevSecOps, Technology Ownership, Python, Terraform, AWS Lambda/RDS/EKS/SageMaker, Kubeflow, Azure DevOps

#### [Deutsche Telekom Pan-Net](https://www.telekom.com/en/media/details/the-pan-european-network-pan-net--442220)

Bratislava, Slovakia ◦ NFVi/Telco Cloud

[pan-net.cloud](https://pan-net.cloud/) is a Deutsche Telekom private cloud/IaaS platform designed to host specialized NFVi service lines and supporting general-purpose IT workloads for subsidiary Telco operators across Europe.

##### Cloud Infrastructure Engineer/Technical Lead, IT PaaS, Pan-Net Cloud

*Jun 2019 → May 2021*

- Built PaaS services on top of OpenStack for NFVi and telco IT teams at European operators: application load balancers, database-as-a-service, tenant backup, configuration management and service monitoring.

*Skills:* PaaS/Managed Services, Technology/Product Ownership, OpenStack, Kubernetes, Docker, Solution Design, GitLab, CI/CD/CT, Golang, Python, nginx

##### Cloud Infrastructure Engineer, NFVi DevOps, Pan-Net NFVi

*Feb 2018 → May 2019*

- Designed and built CD pipelines that onboard telco VNFs into the NFVi tenancies of national operators and take them to production.

*Skills:* CI/CD/CT, GitLab CI, JFrog Artifactory, OpenStack, Linux, Docker, Ansible, Terraform, Python, Prometheus, Grafana

##### Cloud Infrastructure Engineer, Application Orchestration, Pan-Net NFVi

*Aug 2017 → Jan 2018*

- Wrote a custom VNF manager and orchestrator (MANO) to run the VNF lifecycle on the Pan-Net OpenStack NFVi cloud.

*Skills:* OpenStack, OpenContrail, Linux, Ansible, Python, OASIS TOSCA

#### [Box+Dice (BDSK)](https://www.mrisoftware.com/au/products/box-and-dice-real-estate-crm/)

Bratislava, Slovakia ◦ CRM/SaaS

[Box+Dice](https://www.mrisoftware.com/au/products/box-and-dice-real-estate-crm/) are an Australian Real-Estate SaaS developer and provider of B2B/B2C solutions and services.

##### Senior Systems Engineer, Site Reliability Engineering

*Oct 2015 → Jun 2017*

- Ran DevOps and SRE for the Box+Dice SaaS platform and its integrations with industry partners. The work covered the SaaS cluster, AWS migrations, cost control, platform security, CI/CD, QA governance and the technical backlog.

*Skills:* Project Management, Team Leadership, DevSecOps/SRE, Amazon AWS, XCP/XenServer, Cloudflare, Terraform, Ansible, Python, Ruby, Linux, PostgreSQL, MariaDB, Elasticsearch

#### [Citrix Systems UK Ltd](https://www.citrix.com/)

Cambridge, United Kingdom ◦ Independent Software Vendor

[Citrix](https://www.citrix.com/) makes virtual desktop and application software for enterprises.

##### Senior Software Test Engineer, Engineering Productivity, Desktop and Apps

*Jul 2010 → Aug 2015*

- Built and ran a private-cloud Test-as-a-Service for QA of Citrix VDI/DaaS products. Engineers could create their own dev and test environments. I also worked on resource scheduling, workload orchestration and the test automation framework.

*Skills:* Private Cloud, Datacenter Network/Storage Design, Xen/XCP/XenServer Server Virtualization, Apache CloudStack, OpenStack, Citrix XenDesktop/VDI/DaaS, Quality Engineering, Linux, Windows Server Core, PowerShell, Python, Perl

#### IT Freelancer

Greater London Area, United Kingdom ◦ Various

##### IT Freelancer, SOHO/Small-to-Medium Clientele

*Aug 2002 → Dec 2007*

- Designing and implementing SMB office IT and network solutions, web hosting, process automation, desktop publishing, and web development and authoring.

*Skills:* Apache LAMP Web Hosting, Microsoft Office + SMB Solutions, Network Routing/Switching, Firewalls/VPNs, Perl, Shell Scripting

### Education

##### BSc (1:1, Hons.) Computer Networks

*Sep 2008 → May 2010* ◦ [Sheffield Hallam University](https://www.shu.ac.uk/), Sheffield, UK

### Skills

#### Cloud and infrastructure

AWS (EKS, RDS PostgreSQL, Lambda, Neptune, KMS, S3, EC2, Bedrock), Kubernetes (EKS cluster operations and lifecycle upgrades), Docker, podman. Legacy: OpenStack, CloudStack.

#### Software engineering, SDKs and CI/CD

Go (custom Terraform providers, CLI tools, safe agent orchestrators), Python (`uv`, `mypy`, `ruff`, `pytest`, strongly-typed SDKs, HCL generators, Jinja templating), Bash, Terraform Cloud, Ansible, Harness IDP/CD, GitHub Actions, JFrog Artifactory, Sentinel, HashiCorp Vault, Dependabot and automated security checks. Open-source CLI tools and harnesses: `terrapyne`, `gum`, `csync`, `inji`, `ghostship`, `axon`, `agent-skills`.

#### Agentic engineering, architecture and standards

Agentic coding harnesses (narrow tool and context curation, mechanical guardrails-as-code, sandboxing, human-in-the-loop review, empirical falsification), BDD and executable specifications, Architecture Decision Records (ADRs), Diátaxis documentation-as-code, [Microservices](https://microservices.io/), [Cloud-Native](https://www.cncf.io/about/), [API Design](https://aws.amazon.com/what-is/restful-api/), [Service Mesh](https://istio.io) essentials, [12-Factor Apps](https://12factor.net/).

#### Agile and delivery

[DevOps](https://about.gitlab.com/topics/devops/),
[Kanban](https://djaa.com/revisiting-the-principles-and-general-practices-of-the-kanban-method/),
[Scrum](https://www.scrum.org/resources/what-is-scrum),
[SAFe](https://www.scaledagileframework.com/lean-agile-mindset/),
[Design Thinking](https://www.interaction-design.org/literature/topics/design-thinking),
[Agile Architecture](https://agilemodeling.com/essays/agilearchitecture.htm)

Also see my [Pluralsight](https://app.pluralsight.com/profile/shalom-bhooshi) profile.

### Training and Qualifications

#### Cloud and infrastructure

- [Advanced Architecting on AWS](https://aws.amazon.com/training/classroom/advanced-architecting-aws/), Jun 2025
- [Certified Kubernetes Administrator](https://training.linuxfoundation.org/cka-program-changes-2020/), Sep 2021
- [Docker + Kubernetes Administration](https://www.componentsoft.io/educationalservices/openstack-docker-puppet-xen-and-kvm/kbs-105-docker-kubernetes-administration-accelerated-training/), May 2018
- [OpenStack Deployment and Advanced Administration](https://www.componentsoft.io/educationalservices/openstack-docker-puppet-xen-and-kvm/ost-204-openstack-advanced-administration-extended/), Feb 2018
- [OpenStack Administration Bootcamp](https://www.componentsoft.io/educationalservices/openstack-docker-puppet-xen-and-kvm/openstack-private-cloud-workshop-extended-ost-104/), Sep 2017

#### AI and data

- Data Warehousing with Databricks, Jul 2025
- Generative AI Bootcamp, Oct 2024

#### Leadership and agile

- Design Thinking Immersive Training, Sep 2022
- Scaled Agile, Inc., [SAFe Practitioner](https://support.scaledagile.com/s/article/Exam-Details-SP-SAFe-Practitioner), Feb 2022
- [DevOps Institute DevOps Leader (DOL)](https://www.devopsinstitute.com/courses/devops-leader/), Jan 2022
- Managing Distributed Teams, Nov 2021

#### Other

- [Citrix NetScaler ADC Essentials, Networking and Administration](http://training.citrix.com/mod/ctxcatalog/course.php?id=497), Jun 2012
- [Building Scalable Cisco Internetworks (CCNP BSCI)](https://www.cbtnuggets.com/it-training/cisco-642-901-ccnp-bsci), Feb 2004
- [Cisco Certified Network Associate (CCNA)](http://www.cisco.com/web/learning/exams/list/ccna_composite.html#~Topics), Mar 2003

### Professional Recommendations

> "Shalom always stood out as the guy in the room with the initiative (backed by his skills) and solutions to our challenges. His deep expertise in Cloud Engineering, DevOps, and coding allowed him to implement scalable and maintainable solutions that empowered his colleagues to work more efficiently."
>
> Andrei Banaru, CCSP | 6x AWS Certified | Splunk Core Certified Consultant

> "When it comes to managing Linux I have never met anyone more knowledgeable. I cannot recommend Shalom highly enough."
>
> Ben Davies, Engineering & Technology Leader | Platform Engineering

[View all recommendations on LinkedIn](https://www.linkedin.com/in/shalombhooshi/details/recommendations/?detailScreenTabIndex=0)

### Professional Profiles

[shalomb.id](https://shalomb.id/),
[Keybase](https://keybase.io/shalomb),
[GitHub](https://github.com/shalomb),
[GitLab](https://gitlab.com/users/shalomb),
[StackOverflow Developer Story](https://stackoverflow.com/story/shalombhooshi),
[LinkedIn](https://uk.linkedin.com/in/shalombhooshi)

### Hobbies and Interests

I write small command-line tools that nobody asked for, experiment with governed AI agent harnesses ([github.com/shalomb](https://github.com/shalomb)), and have a go at [Advent of Code](https://adventofcode.com/). [🔐](https://shalomb.id/keybase.txt)

Fatherhood ◦ [Road cycling, mountain biking](https://www.strava.com/athletes/66934418) ◦ Outdoors ◦ Reading ◦ Guitars, music

<!-- Verified: 6E58 CBDB 4D4F FAF0 9114 7297 3849 5CCA 2D2E F563 -->

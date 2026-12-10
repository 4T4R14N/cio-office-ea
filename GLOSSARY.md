# Glossary

The abbreviations and professional terms used in this repository, explained for someone new to enterprise architecture, to TOGAF or to Kestrel. 

Kestrel Home & Living is a fictional company; the Kestrel-specific names are demo content.


## Index

- [Abbreviations](#abbreviations): what the letters stand for and what they mean here
- [Architecture and governance terms](#architecture-and-governance-terms): TOGAF and how our board works
- [Delivery and money](#delivery-and-money)
- [Data and integration](#data-and-integration)
- [AI](#ai)
- [Security and privacy](#security-and-privacy)
- [Kestrel names](#kestrel-names)

**Keeping it complete.** The [repository checks](checks/README.md) fail when a document uses an abbreviation that is not listed under [Abbreviations](#abbreviations). Add new ones there, in alphabetical order, in the same table format.


## Abbreviations

| Abbreviation | Stands for | What it means here |
|---|---|---|
| **AD** | Active Directory | Microsoft's directory service. "Azure AD B2C" is the customer login service, being replaced by Entra External ID. |
| **ADM** | Architecture Development Method | TOGAF's cycle of phases (Preliminary, A to H, Requirements Management). See [ADM phases](#architecture-and-governance-terms). |
| **ADR** | Architecture Decision Record | A short record of one significant architecture decision: context, decision, options, consequences, principles. Kept in [`decisions/`](decisions/). |
| **AI** | Artificial intelligence | |
| **AIS** | Azure Integration Services | Our standard integration platform: API Management, Service Bus, Event Grid and Logic Apps. |
| **API** | Application programming interface | A defined way for one system to call another. We expose core systems only through managed APIs (ADR-0001). |
| **APIM** | Azure API Management | The gateway through which all APIs are published, secured and monitored. |
| **ARB** | Architecture Review Board | Our Architecture Board in TOGAF terms: reviews proposals, sets conditions, signs Architecture Contracts. |
| **B2B** | Business to business | Sales to business customers. |
| **B2C** | Business to consumer | In "Azure AD B2C": Microsoft's customer identity service. |
| **BE** | Belgium | One of Kestrel's three countries (with NL and DE). |
| **BI** | Business intelligence | Reporting and analysis, today Power BI on a SQL Server data warehouse. |
| **BIA** | Business impact analysis | Assessing what an outage or breach of a system would cost the business. |
| **BIO** | Baseline Informatiebeveiliging Overheid | The Dutch government's information-security baseline, based on ISO 27001. Listed as a reference framework. |
| **BOLA, IDOR** | Broken object-level authorisation; insecure direct object reference | Two names for one API flaw: changing an ID in a request returns someone else's data, for example another customer's order. |
| **C&C** | Customer & Commerce | Kestrel's business domain for webshop, app, customer service, loyalty and marketing. |
| **CC** | Creative Commons | A set of standard licences for sharing content. This repository's documents use CC BY 4.0 (attribution). |
| **CCaaS** | Contact centre as a service | The cloud contact-centre platform (telephony and chat routing). |
| **CDC** | Change data capture | Integration pattern that streams changes from a database as they happen. |
| **CDP** | Customer data platform | Marketing software that combines customer data for personalisation. Reviewed by the ARB; see ADR-0003. |
| **CEO, CFO, CIO, CMO** | Chief executive, financial, information, marketing officer | Board members. The CIO owns IT and this team; the CMO owns marketing. |
| **CIA** | Confidentiality, integrity, availability | The three properties used to classify how sensitive a system or data set is. |
| **CISO** | Chief information security officer | Owns information security and the security conditions of ARB reviews. |
| **CRM** | Customer relationship management | Systems that hold customer contacts and cases, here Salesforce. |
| **CSAT** | Customer satisfaction score | A strategy KPI (target 7.1 → 8.0). |
| **CSRD** | Corporate Sustainability Reporting Directive | EU rule that requires audited sustainability reporting. |
| **DC** | Distribution centre; Data centre | **Two meanings.** Tilburg DC and Duisburg DC are distribution centres (warehouses). The "DC exit" in December 2028 is leaving Kestrel's own data centre. |
| **DE** | Germany | One of Kestrel's three countries. |
| **DORA** | Digital Operational Resilience Act | EU regulation on IT resilience for financial entities; listed as a reference, mainly relevant to payment partners. |
| **DPA** | Data processing agreement | The contract with a supplier that processes personal data for us (GDPR Art. 28). |
| **DPIA** | Data protection impact assessment | Required by GDPR before processing that is high-risk for people. |
| **DPO** | Data protection officer | Advises on and monitors GDPR compliance; signs off DPIAs. |
| **DR** | Disaster recovery | Restoring a system after a major outage; tested in a DR test. |
| **EA** | Enterprise architecture | This team's discipline: aligning business, data, applications and technology with strategy. |
| **ERP** | Enterprise resource planning | The core finance, procurement and stock system, here SAP S/4HANA. |
| **ESB** | Enterprise service bus | A central integration middleware style; mentioned as a pattern, not our standard. |
| **EU** | European Union | |
| **FAQ** | Frequently asked questions | |
| **FTE** | Full-time equivalent | One full-time person, used in staffing and cost estimates. |
| **FY** | Financial year | As in FY2026. |
| **GDPR** | General Data Protection Regulation | EU privacy law (AVG in Dutch). |
| **GPSR** | General Product Safety Regulation | EU rules on the safety of consumer products, including what a seller may claim about them. |
| **HR** | Human resources | |
| **HTML** | HyperText Markup Language | The format of the generated dashboard and board pack. |
| **IAM** | Identity and access management | Who can log in to what, and with which rights. |
| **ID** | Identifier | As in Entra ID (Microsoft's identity service) or a condition ID. |
| **ISO** | International Organization for Standardization | ISO 27001 is the information-security standard; ISO 27002 its controls. |
| **IT** | Information technology | |
| **KPI** | Key performance indicator | A measurable target, such as CSAT or contact-centre cost. |
| **LLM** | Large language model | The model behind a GenAI assistant, here Azure OpenAI. |
| **MIT** | Massachusetts Institute of Technology | As in the MIT License, the short open-source licence for this repository's code. |
| **MCP** | Model Context Protocol | An open protocol for connecting AI assistants to tools and data. |
| **MFA** | Multi-factor authentication | Login with a second factor beyond a password. Required for all partner accounts. |
| **MVP** | Minimum viable product | The smallest version worth putting in front of users. |
| **NET** | .NET | Microsoft's development platform; KestrelOMS is written in it. |
| **NIS2** | Network and Information Security Directive 2 | EU cybersecurity law that applies to Kestrel; requires supplier assessments and incident reporting. |
| **NL** | Netherlands | Kestrel's home country. |
| **NPS** | Net Promoter Score | Customer loyalty measure; a strategy KPI. |
| **OMS** | Order management system | Manages orders across channels. Today the custom KestrelOMS; to be replaced. |
| **OR** | Ondernemingsraad | The Dutch works council. Must be involved in changes that affect staff, including AI at work. |
| **OWASP** | Open Worldwide Application Security Project | Publishes security risk lists, including the Top 10 for LLM applications. |
| **PAM** | Privileged access management | Controlling and recording administrator access. |
| **PDF** | Portable Document Format | |
| **PII** | Personally identifiable information | Data that identifies a person. |
| **PIM** | Product Information Management; Privileged Identity Management | **Two meanings.** The PIM application holds product data. Entra PIM gives admin rights just in time, for a limited period. |
| **POS** | Point of sale | The store checkout system. |
| **PS** | Professional services | A vendor's consultants who configure its product. |
| **PSD2** | Payment Services Directive 2 | EU payments regulation. |
| **Q&A** | Questions and answers | |
| **RACI** | Responsible, accountable, consulted, informed | A table that sets who does what for a process or decision. |
| **RAG** | Retrieval-augmented generation | An LLM answers from documents it retrieves at question time, here the 1,200 knowledge articles in Azure AI Search. |
| **RBAC** | Role-based access control | Rights given to roles, not to individuals. |
| **REST** | Representational state transfer | The common style for web APIs. |
| **RFC** | Remote function call | SAP's proprietary interface. Direct RFC access to SAP is *Not permitted* in the SIB. |
| **RISE** | RISE with SAP | SAP's offer to run S/4HANA in the cloud. Decision in 2027, migration before the DC exit. |
| **RPO** | Recovery point objective | How much data may be lost in an outage, in time. |
| **RTO** | Recovery time objective | How long a system may be down before it must be back. |
| **SAP** | SAP | The ERP vendor; at Kestrel, SAP S/4HANA is the central finance, procurement and stock system. |
| **SEC** | Security exception | Prefix of entries in the CISO's security exception log, such as SEC-2027-004. |
| **SI** | Systems integrator | A partner company that implements and integrates systems. |
| **SIB** | Standards Information Base | TOGAF's register of technology standards and their status. Ours is [`standards/standards-information-base.md`](standards/standards-information-base.md). |
| **SIEM** | Security information and event management | Collects and analyses security logs, here Microsoft Sentinel. |
| **SLA** | Service level agreement | Agreed availability and support levels with a supplier. |
| **SOC** | System and Organization Controls | SOC 2 is an audit report on a supplier's security controls, an alternative to ISO 27001. |
| **SQL** | Structured Query Language | As in SQL Server, the database of today's data warehouse. |
| **SSO** | Single sign-on | One login for many applications. |
| **TCO** | Total cost of ownership | All costs over a period, usually 5 years: build, licences, run, staff and exit. |
| **TIME** | Tolerate, Invest, Migrate, Eliminate | Gartner's model for classifying applications. See [TIME classes](#architecture-and-governance-terms). |
| **TOGAF** | The Open Group Architecture Framework | The enterprise architecture standard we follow, as tailored in [`framework/`](framework/tailored-architecture-framework.md). |
| **US** | United States | As in "US transfers" of personal data, restricted under GDPR. |
| **UTC** | Coordinated Universal Time | The time zone of the weekly GitHub workflow. |
| **WAN** | Wide area network | The network links between sites, such as the Tilburg DC. |
| **WMS** | Warehouse management system | Runs a distribution centre: receiving, stock, picking, shipping. |
| **XML** | Extensible Markup Language | The format of the ArchiMate exchange file for Archi. |

Mixed-case jargon, not checked automatically:

| Term | Meaning |
|---|---|
| **FinOps** | Financial operations for cloud: tracking, allocating and optimising cloud spend. The FinOps lead owns cost conditions. |
| **GenAI** | Generative AI: models that write text or other content, such as the customer assistant. |
| **IaaS, PaaS, SaaS, iPaaS** | Infrastructure, platform, software and integration platform as a service: cloud offerings from least to most managed by the vendor. |
| **LLMOps, MLOps** | Running AI models in production: versioning, evaluation, monitoring and updates. |
| **OData** | Open Data Protocol, a REST-based standard that SAP uses for its APIs. |

## Architecture and governance terms

| Term | Meaning |
|---|---|
| **A-, B-, C-conditions** | The three groups of ARB conditions. **A**: must be met before a contract is signed or the build starts. **B**: before the pilot or go-live. **C**: later, with its own date. |
| **ADM phases** | The phases of TOGAF's method. **Preliminary**: set up the practice. **A** Architecture Vision. **B** Business, **C** Information Systems (data and applications), **D** Technology Architecture. **E** Opportunities and Solutions. **F** Migration Planning. **G** Implementation Governance. **H** Architecture Change Management. **Requirements Management** runs through all of them. Our first ARB reviews are in Phase E; return checkpoints are in Phase G. |
| **Architecture Board** | TOGAF's name for the body that governs architecture. Ours is the ARB. |
| **Architecture Contract** | A signed agreement between the board and a delivery owner: what will be built, which architecture it must conform to, and the open conditions. Kept in [`contracts/`](contracts/). Signed only when all A-conditions are closed. |
| **Architecture principle** | A lasting rule for architecture decisions, with statement, rationale and implications. Ours are P1 to P10 in [`principles/`](principles/architecture-principles.md). |
| **Architecture Repository** | TOGAF's name for where all architecture content is kept. Here, this Git repository. |
| **Baseline, Transition and Target Architecture** | The current state, an intermediate state on the way, and the intended future state. |
| **Back at the ARB** | The date a proposal returns to the board; every review must have one. |
| **Board pack** | The slide deck for the CIO, generated from the repository ([`dashboard/board-pack.html`](dashboard/board-pack.html)). |
| **Checkpoint (return checkpoint)** | A later board meeting on the same initiative, to check its conditions and decide on the contract. |
| **Compliance levels** | TOGAF's six levels for how well a project matches the architecture. **Irrelevant**: no overlap. **Consistent**: what overlaps is in line, but not everything is covered. **Compliant**: what is implemented is in line, though not everything is implemented. **Conformant**: everything is implemented and in line. **Fully conformant**: both match fully. **Non-conformant**: something implemented is *not* in line. Reviews state the level as submitted and with the conditions met. |
| **Condition** | Something a project must do or prove, set by the ARB with an owner and a due date. |
| **Condition register** | The list of every condition and its status ([`governance/condition-register.csv`](governance/condition-register.csv)): Open, Met, Not applicable or Superseded. Only the board changes a status. |
| **Dispensation** | TOGAF's term for a time-limited, approved exception to a principle or standard, with an exit date. Such as D1 for Azure AD B2C. |
| **Endorse with conditions** | The most common ARB verdict: the board supports the initiative, subject to its conditions. The others are *Endorse* and *Do not endorse*. |
| **Phase H change** | A change to the architecture itself (such as adding a standard to the SIB), not an exception. |
| **Plateau, work package** | ArchiMate terms: a plateau is a stable state on the roadmap (such as "2028: DC exit"), a work package a piece of work that gets there. |
| **Request for Architecture Work** | TOGAF's name for the document that asks the board for architecture work, our proposal template. |
| **Restated condition** | A condition the board rewrote at a checkpoint. The old one is marked Superseded and the new wording keeps the same ID in the newer review. |
| **SIB statuses** | **Standard**: use it. **Trial**: allowed in a bounded test. **Contain**: keep what exists, add nothing new. **Retire**: being phased out. **Not permitted**: never. |
| **Stakeholder map** | Who cares about what, how much influence they have, and which views answer them ([`landscape/stakeholder-map.md`](landscape/stakeholder-map.md)). |
| **TIME classes** | **Tolerate**: keep running, no investment. **Invest**: strategic, develop further. **Migrate**: move to a new platform. **Eliminate**: phase out. |
| **Verdict** | The ARB's outcome on a proposal. |
| **Written procedure** | A board decision taken in writing between meetings, such as the signing of the GenAI contract on 29 January 2027. |

## Delivery and money

| Term | Meaning |
|---|---|
| **Business case** | The costs, benefits and payback that justify an initiative. |
| **Build, buy, reuse** | The order of choice in principle P2: reuse what we have, then buy a package, and build only for a documented reason. |
| **Change freeze, peak** | 1 November to 6 January: no changes to production during peak trading (Black Friday to the January sales). |
| **Cutover** | The moment a new system takes over from the old one. |
| **Deflection** | Customer contacts the assistant handles without a human agent. The GenAI business case assumes 20%. |
| **Exit plan** | How we would leave a vendor or platform: steps, cost and duration. |
| **Fit-gap** | Comparing what a package does with what we need, to find the gaps. |
| **Go-live, pilot, pilot gate** | Go-live puts a system in use for everyone; a pilot uses it with a small group first; a pilot gate is the board's check before the pilot starts. |
| **Key-person dependency** | When only one person knows how a system works. |
| **Lock-in** | When leaving a vendor would be slow or costly. |
| **Payback** | How long until the benefits have repaid the investment. Kestrel's limit is 3 years. |
| **Run cost, unit cost** | The yearly cost to operate a system; the cost per transaction, such as per conversation. |
| **Spike** | A short, time-boxed technical test to answer one question. |

## Data and integration

| Term | Meaning |
|---|---|
| **Activation layer** | A tool that uses customer data for campaigns and personalisation, without being the master of that data (ADR-0003). |
| **Contract-first** | The API's contract (its specification) is agreed before it is built. |
| **Customer-scoped API** | An API that only returns data of the logged-in customer, checked on the server. |
| **Data owner** | The business person accountable for a data set's quality and use. |
| **Event backbone** | Shared event streaming (stock and order events) so systems react to changes in real time instead of nightly batches. |
| **Golden record** | The one trusted version of a customer, product or other entity. |
| **Identity resolution** | Recognising that records in different systems belong to the same customer. |
| **Point-to-point** | A direct link between two systems, outside the integration platform; avoided because it becomes unmanageable. |

## AI

| Term | Meaning |
|---|---|
| **Abuse monitoring** | Microsoft keeps flagged prompts for review; can be modified on request. A data-protection point in condition A3. |
| **AI gateway** | API Management in front of the model, so the model can be swapped and usage capped. |
| **AI use-case register** | Kestrel's list of AI uses with owner, risk class and review date. |
| **Annex III, Art. 50, limited risk** | EU AI Act terms. Annex III lists high-risk uses; Art. 50 requires telling people they are talking to AI; limited-risk systems only have such transparency duties. |
| **EU AI Act** | The EU law that classifies AI systems by risk. |
| **EU Data Zone** | An Azure setting that keeps AI processing within the EU. |
| **Evaluation as code, golden set** | Automated tests of answer quality against a fixed set of questions with known good answers (300 for the assistant). |
| **Grounded** | An answer based on the retrieved sources, not invented. |
| **Guardrails** | Rules and filters that stop unsafe or off-topic answers. |
| **Orchestration** | The code that decides which prompts, tools and data an assistant uses for a question. |
| **Provisioned throughput** | Reserved model capacity at a fixed price, versus pay-as-you-go. |

## Security and privacy

| Term | Meaning |
|---|---|
| **Just-in-time access, standing rights** | Admin rights given only when needed and for a limited time, versus rights someone always has. |
| **Pseudonymisation** | Replacing names and numbers with codes, so data can't be linked to a person without extra information. |
| **Security-by-design, privacy-by-design** | Building security and privacy in from the start, not adding them later. |
| **Sub-processor** | A company a supplier itself uses to process our data. |
| **Supplier assessment** | Checking a supplier's security before it gets access (required by NIS2). |
| **Zero trust** | No user or network is trusted by default; every access is verified. |

## Kestrel names

| Name | Meaning |
|---|---|
| **One Kestrel** | Kestrel's strategy for 2027–2029, with five goals: seamless omnichannel, personal and loyal, an efficient supply chain, sustainable living, and smart operations with AI. |
| **Kestrel Club** | Kestrel's loyalty programme, 2.3 million members. |
| **KestrelOMS** | Kestrel's own 15-year-old order management system (.NET, on-premises); to be eliminated. |
| **FlowWMS** | The SaaS WMS that Supply Chain proposed for Tilburg after a vendor demo; the ARB did not endorse it as the choice. |
| **Tilburg DC, Duisburg DC** | Kestrel's two distribution centres. Tilburg runs WMS v9 (support ends December 2027); Duisburg a SaaS WMS since 2025. |
| **Domains** | The parts of Kestrel that own applications: Customer & Commerce, Supply Chain, Store, Product & Assortment, Finance & HR, Platform, and Data & AI. |
| **Azure AI Foundry, Copilot Studio, Agentforce** | Microsoft's pro-code AI platform (chosen for the customer assistant), Microsoft's low-code agent builder (internal use), and Salesforce's AI agents (not licensed). |
| **Entra External ID** | Microsoft's successor to Azure AD B2C for customer login. |

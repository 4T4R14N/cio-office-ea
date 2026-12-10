# Kestrel architecture principles

> Fictional demo. Written in the TOGAF format: **Name, Statement, Rationale, Implications**. The principles are set in the Preliminary phase and change only through Phase H (Architecture Change Management) by a decision of the [Architecture Board](../framework/tailored-architecture-framework.md#3-architecture-board-terms-of-reference). ADRs and reviews cite them as P1 to P10.

| # | Name | Main domain |
|---|---|---|
| P1 | Business value first | Business |
| P2 | Reuse before buy before build | Application |
| P3 | Data is an owned asset | Data |
| P4 | Secure and private by design | All |
| P5 | Loosely coupled through standard interfaces | Application, Technology |
| P6 | Cloud-smart, with an exit | Technology |
| P7 | Standardise the platform | Technology |
| P8 | Responsible AI | Data, Application |
| P9 | Design for operations | Technology |
| P10 | Decisions are recorded | All |

---

### P1. Business value first

- **Statement:** Every IT investment traces to a business capability and a measurable business outcome.
- **Rationale:** Kestrel's IT budget (about €34m) is limited and the One Kestrel strategy sets clear priorities. Spending must go where the capability gaps hurt most.
- **Implications:**
  - Every proposal names the capability it improves (see the [capability map](../landscape/capability-map.md)) and the KPI it moves.
  - Business cases are in euros, with a baseline, and pay back within 3 years.
  - Benefits are measured after go-live; the board can ask for a benefits review.

### P2. Reuse before buy before build

- **Statement:** We reuse what we already have; when we must acquire, we prefer standard packages and SaaS over custom build.
- **Rationale:** Every extra application adds licence, integration, skills and run cost. Custom code such as KestrelOMS became a key-person risk.
- **Implications:**
  - Every options analysis starts with reuse of existing platforms and licences.
  - Custom build needs a documented reason that a package cannot meet a business-critical need.
  - Packages are configured, not customised; extensions stay outside the core.

### P3. Data is an owned asset

- **Statement:** Every important data object has a business owner, a classification and one source of truth.
- **Rationale:** Customer data in four systems blocks personalisation and service. Without ownership, data quality has no one accountable.
- **Implications:**
  - Owners are named in the business, not in IT; the Data & AI team is custodian.
  - A system that copies data is never the source of truth for it.
  - New data stores need an owner and a classification before go-live.

### P4. Secure and private by design

- **Statement:** Security and privacy are designed in from the start, proportionate to the data's classification and the risk.
- **Rationale:** Kestrel is an important entity under NIS2 and processes customer data under GDPR. Fixing security late is expensive and risky.
- **Implications:**
  - Every initiative with personal data does a DPIA screening; high-risk processing gets a DPIA before build.
  - Least privilege, strong authentication and logging are defaults; broad technical accounts are not allowed.
  - Suppliers are assessed for security before contract (NIS2 supply-chain duty).

### P5. Loosely coupled through standard interfaces

- **Statement:** Systems integrate through managed, contract-first APIs and events on the integration platform, not through point-to-point links.
- **Rationale:** About 140 interfaces, mostly nightly files, make every change slow and block real-time stock. Contracts let us replace systems without breaking consumers.
- **Implications:**
  - New integrations use Azure Integration Services (see the [standards](../standards/standards-information-base.md)).
  - No direct database or RFC access into core systems from other applications or vendors.
  - Interfaces are versioned, documented (OpenAPI or event schemas) and owned.

### P6. Cloud-smart, with an exit

- **Statement:** We choose hosting per workload, prefer cloud and SaaS where they fit, and every choice has an exit strategy.
- **Rationale:** The on-premise datacentre contract ends in December 2028. Cloud brings speed, but vendor lock-in raises cost and risk.
- **Implications:**
  - New workloads go to Azure (EU regions) or SaaS unless there is a documented reason.
  - Contracts include data return, export formats and transition support.
  - Kestrel keeps ownership of its data, models, configurations and integration contracts.

### P7. Standardise the platform

- **Statement:** We limit technology variety and use the technologies in the Standards Information Base.
- **Rationale:** Every extra platform costs skills, support and security effort. Two WMSs or two integration platforms double that cost.
- **Implications:**
  - Solutions use technologies with status *Standard* in the [Standards Information Base](../standards/standards-information-base.md).
  - Using a technology outside it needs a dispensation from the board.
  - One standard solution per capability, unless an ADR says otherwise.

### P8. Responsible AI

- **Statement:** AI use is transparent, evaluated, overseen by humans and classified under the EU AI Act.
- **Rationale:** AI can harm customers and the brand if it is wrong, biased or opaque. The EU AI Act sets legal duties.
- **Implications:**
  - Every AI use case is classified under the EU AI Act and registered before build.
  - Customers know when they talk to AI and can reach a human.
  - Quality is measured against evaluation sets before and after go-live.

### P9. Design for operations

- **Statement:** Observability, resilience and run cost are requirements from the start, not afterthoughts.
- **Rationale:** Store and DC operations depend on IT every day. Unplanned run costs erode business cases.
- **Implications:**
  - Every solution defines availability and recovery targets, monitoring and an owner for operations.
  - Run cost is estimated over 5 years and tracked (FinOps).
  - Change freezes (1 November to 6 January) are part of every plan.

### P10. Decisions are recorded

- **Statement:** Significant architecture decisions are recorded as ADRs in the decision log.
- **Rationale:** Recorded decisions show why the architecture is as it is, avoid repeating debates and support compliance reviews.
- **Implications:**
  - Board decisions that set direction become an ADR in [`decisions/`](../decisions/), citing these principles.
  - An ADR is changed only by a new ADR that supersedes it.
  - Reviews and ADRs are checked automatically on every change ([checks](../checks/README.md)).

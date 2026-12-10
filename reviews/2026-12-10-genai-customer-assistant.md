# ARB review: GenAI customer service assistant (TEST)

- **Date:** 2026-12-10
- **Requested by:** Head of Customer Service ([proposal](../proposals/genai-customer-assistant.md))
- **Reviewers:** Business, AI & Innovation, Security, Information & Data, Integration, Technology & Cloud, and Application architects
- **Chair:** Architecture Governance Lead
- **Prepared by:** AI architecture team: the reviewing architect agents, with the governance-lead agent drafting the verdict
- **Decided by:** Head of Enterprise Architecture, 2026-12-10 (approved as drafted, before the human decision gates were introduced)
- **Verdict:** **Endorse with conditions.** The board endorses the *use case* and a phased approach. It does **not yet endorse the vendor choice**. No contract is signed until the options analysis (A6) is done. Build starts once conditions A1–A10 are met.
- **Back at the ARB:** 2027-01-21 (contract checkpoint, after the options analysis in A6)
- **ADM phase:** Phase E, Opportunities and Solutions (the return checkpoint is Phase G, Implementation Governance)
- **Compliance level:** Non-conformant as submitted; Conformant with the conditions met

## Summary
The board backs the business problem and the use case. 24,000 simple contacts a month, a 9-minute wait and falling CSAT justify investment, and RAG with tool use is a good fit. **The design as the vendor proposes it is not acceptable.** All five reviewers independently raised the same central flaw: the vendor platform connects directly to SAP and Salesforce through **one service account with broad read/write rights**. Combined with prompt injection, that would let a customer read another customer's data or write unwanted changes to the ERP. On top of that:
- conversation logs are kept for 24 months for "model tuning"
- the knowledge base has no owner
- there is no way to measure answer quality
- there is no exit strategy

The board endorses a **phased** approach. Phase 1 covers read-only Q&A, order and invoice lookup, and handover to a human. Phase 2, returns that write to SAP, goes ahead only after Phase 1 passes its quality gates.

**Second round (Technology & Cloud, Application).** These two reviews widened the verdict from "fix the integration" to "**own the state, keep the vendor replaceable**":
- **Technology & Cloud:** the vendor would hold everything that has value: the model endpoint, the RAG index and the logs, on a cluster with no stated location. The cost has no breakdown; tokens are estimated at only about €35–45k of the €180k a year. There is no SLA, no RTO/RPO and no fallback.
- **Application:** the proposal overlaps with assets we probably already have (Salesforce Service Cloud/Agentforce, Copilot Studio, the contact-centre platform's own bot) and no options were compared. It is also a single-purpose silo, when this should be the first use of a **reusable enterprise AI-assistant capability**.

**Target architecture.** The model deployment (Azure OpenAI), the RAG index and the logs run **in our Azure tenant (EU Data Zone)**. The front end and orchestration are **stateless and replaceable**, and connect only through our API management. Whichever option wins the options analysis must fit this target.

## Conditions
These conditions are the architecture requirements for this initiative. Once the A-conditions are met, they become its Architecture Contract (TOGAF Phase G; see the [tailored framework](../framework/tailored-architecture-framework.md#6-architecture-contracts)).


### A. Before the contract / build starts
| # | Condition | Raised by | Owner | Due |
|---|---|---|---|---|
| A1 | **No direct access from the vendor to SAP or Salesforce.** All access goes through our API management, using narrow contract-first APIs (getOrderStatus, getInvoice, createReturn). Each call is authorised against the authenticated customer: the B2C token is validated server-side, and the LLM is treated as untrusted. The broad service account is removed. | All 5 | Integration lead | Before build |
| A2 | Complete a **DPIA, threat model** (including the OWASP Top 10 for LLMs) and an **EU AI Act classification** (expected: limited risk, so customers must be told they are talking to an AI under Art. 50). | Sec, Data, AI | CISO / DPO | Before build |
| A3 | **Contract terms:** <br>• no training or tuning on our customer data <br>• logs kept at most 90 days, pseudonymised, in our tenant or with deletion that can be verified <br>• a DPA (data processing agreement) and a list of sub-processors <br>• an exit clause: data, logs and index returned or deleted within 30 days <br>• **we own** the prompts, evaluation sets and RAG index | Sec, Data, AI | Procurement + DPO | Before contract |
| A4 | Complete a **vendor security assessment**: ISO 27001/SOC 2, EU-only processing including support staff, pen-test rights, and incident notification within 24 hours. | Sec | CISO | Before contract |
| A5 | Name a **business owner** for the assistant and a **content owner** for the knowledge base, with a review cycle. | Bus, Data, AI | Head of Customer Service | Before build |
| A6 | Complete an **options analysis**, recorded as an ADR, with 5-year TCO, comparing: <br>(a) Salesforce Agentforce in Service Cloud <br>(b) Copilot Studio / Azure AI Foundry in our tenant <br>(c) the contact-centre platform's native bot <br>(d) the vendor SaaS <br>Each option is assessed against the target architecture above. | App, Bus | Application architect | Before contract (time-boxed to 4 weeks) |
| A7 | The **Azure OpenAI deployment, RAG index (Azure AI Search) and logs** run in our tenant, EU Data Zone, with our subscription and our keys. The vendor layer is stateless. | Tech | Platform team | Before contract |
| A8 | A **cost breakdown** (licence, hosting, tokens passed through at cost, support), a unit-cost target per conversation, budget alerts and hard token caps. | Tech | FinOps / Procurement | Before contract |
| A9 | The front end, prompts, flows and tool definitions are **exportable in a usable format**, and the model can be swapped (no proprietary model lock). | App | Procurement | Before contract |
| A10 | A **technical exit plan**: 6 months of transition support, with an alternative (another vendor or an in-house option) named. | Tech, App | Application architect | Before contract |

### B. Before go-live of Phase 1
| # | Condition | Raised by | Owner |
|---|---|---|---|
| B1 | An **evaluation framework**: a golden set of at least 300 questions, thresholds for groundedness and accuracy, and continuous monitoring in production. | AI | Product owner |
| B2 | A **pen test and red-team test** of the assistant. The business owner signs a residual-risk acceptance. | Sec, AI | CISO |
| B3 | **Observability**: security logs to the SIEM, end-to-end tracing, SLAs, and a dashboard of cost and quality per conversation. Rate limiting, bot protection and input/output filtering in place. | Sec, Int, AI | Platform team |
| B4 | **Handover to a human agent** specified and agreed as an API or event integration with the contact-centre platform. | Int | Integration lead |
| B5 | A **rebuilt business case**: a validated cost per contact, a 12-month ramp-up of benefits, and sensitivity at 15%, 20% and 30% deflection. KPIs with baselines: deflection, repeat contacts, CSAT and wait time. | Bus | Business owner |
| B6 | A **target operating model and change plan** for the contact centre, covering AI-oversight roles and how freed-up capacity is redeployed. | Bus | Head of Customer Service |
| B7 | An **SLA of at least 99.5%, RTO 4h, RPO 24h** (the index can be rebuilt). If the AI fails, the channel falls back automatically to human handover or a static FAQ, with a **kill switch**. | Tech | Platform team |
| B8 | A **capacity plan**: either provisioned throughput or failover to a second EU region, and a load test at peak volume. | Tech | Platform team |
| B9 | Vendor telemetry exported via **OpenTelemetry** into our monitoring, synthetic checks, and a joint incident runbook. The vendor gives **90 days' notice of model or version changes**, and every change is followed by a B1 regression run. | Tech, AI | Platform team |
| B10 | The application is registered in the **portfolio**, with its capability mapping, owner and TIME classification: *Invest* for the capability, *Tolerate* with a review date for vendor-specific orchestration. It has an end-of-life plan. | App | Application architect |
| B11 | There is **one customer chat channel**: any existing bot or chat in the portal or contact centre is retired or merged. | App | Business owner |

### C. Before Phase 2 (returns written to SAP)
| # | Condition | Raised by |
|---|---|---|
| C1 | Phase 1 meets its quality gates (B1). | Bus, AI |
| C2 | createReturn is idempotent and has a correlation ID, retry and compensation handling, an audit trail, **explicit customer confirmation**, and business-rule limits on value and frequency. | Int, Sec, AI |
| C3 | A **reference architecture for the enterprise AI-assistant capability**: <br>• shared guardrails and an evaluation harness <br>• a catalogue of tools and APIs (reusing the A1 APIs) <br>• a repository of prompts and RAG assets <br>• an AI gateway <br>Phase 2 and every later use case must reuse it. | App, AI | AI architect |
| C4 | **Exit test**: swap the orchestration layer for a stub once, to prove the vendor really can be replaced. | Tech | Platform team |

## Dissent and trade-offs (chair's ruling)
- **Q2 2027 go-live vs. building the API layer (4–8 weeks).** *Ruling:* Q2 2027 still holds for Phase 1 if the API work starts now. Returns move to Phase 2 (Q3–Q4 2027). The board will not trade away the API layer for the date.
- **Non-GenAI alternatives (Business).** Proactive order and delivery notifications and invoice self-service in the portal may deflect part of the 40% at lower cost. *Ruling:* run them **in parallel as a quick win**, not as a blocker, and include them in the business case comparison (B5).
- **Options analysis (A6) vs. Q2 2027 go-live.** *Ruling:* the analysis is time-boxed to 4 weeks (by the end of January 2027). It runs in parallel with A1, A2, A5 and A7, which every option needs anyway, so Q2 2027 for Phase 1 is still realistic. If the analysis runs late, the date moves; the analysis is not skipped.
- **Vendor SaaS (speed) vs. our own platform (reuse, control).** Application leans towards Copilot Studio, Azure AI Foundry or Service Cloud. *Ruling:* the board does not pick a winner. Every option must fit the target architecture (state in our tenant, stateless orchestration, APIs through API management), and that limits lock-in whichever is chosen. Agentforce's per-conversation pricing goes into the TCO.
- **A3 vs. A7.** Data and Security secure the data contractually (A3). Technology secures it architecturally (A7). Both apply, and A7 makes most of A3 easy to enforce.
- **Shorter log retention vs. vendor optimisation.** All reviewers accepted the 90-day limit. Quality analysis uses pseudonymised samples instead.
- **Payback.** Business notes that 2.5 years needs about €360k a year in gross savings from day one, which is unrealistic with a ramp-up. The board expects a longer payback. That does not block approval, but B5 must make the real figure visible.

## Principle compliance and dispensations
| Principle | Status |
|---|---|
| P1 Business value first | ✅ Driver is clear; business case to be firmed up (B5) |
| P2 Reuse > buy > build | ❌ → resolved by A6, B5, C3 |
| P3 Data is an owned asset | ❌ → resolved by A3, A5, A7 |
| P4 Secure & private by design | ❌ → resolved by A1–A4, B2 |
| P5 Loosely coupled via standard interfaces | ❌ → resolved by A1, B4 |
| P6 Cloud-smart, with an exit | ❌ → resolved by A3, A7, A9, A10, C4 |
| P7 Standardise the platform | ⚠️ → resolved by C3 |
| P8 Responsible AI | ❌ → resolved by A2, B1 |
| P9 Design for operations | ❌ → resolved by B3, B7–B9, A8 |
| P10 Decisions are recorded | → [ADR-0001](../decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md); a future ADR (platform choice) follows from A6 |

No dispensations granted.

## Review coverage
Complete: all seven relevant disciplines reviewed the proposal. The Solution architect joins once the options analysis (A6) is done, to turn the winning option into a solution design.

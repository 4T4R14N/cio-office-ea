# ARB review: Customer Data Platform (CDP) for personalisation (DEMO)

- **Date:** 2026-12-10
- **Requested by:** Chief Marketing Officer ([proposal](../proposals/customer-data-platform.md))
- **Reviewers:** Information & Data, Business, Application, Security, and AI & Innovation architects
- **Chair:** Architecture Governance Lead
- **Prepared by:** AI architecture team: the reviewing architect agents, with the governance-lead agent drafting the verdict
- **Decided by:** Head of Enterprise Architecture, 2026-12-10 (approved as drafted, before the human decision gates were introduced)
- **Verdict:** **Endorse with conditions.** The board endorses the **capability**: a single customer view and personalisation, delivered in phases. It does **not endorse a marketing-run CDP as the golden customer record**, and it does **not endorse a product yet**. The customer master, identity resolution and consent are **enterprise capabilities with a business owner** ([ADR-0003](../decisions/ADR-0003-enterprise-customer-master-and-consent.md), proposed). Any CDP is an **activation layer** on top of them. No contract is signed until conditions A1–A11 are met; the proposal returns to the ARB on **12 March 2027** for the contract checkpoint.
- **Back at the ARB:** 2027-03-12 (contract checkpoint)
- **ADM phase:** Phase E, Opportunities and Solutions (the return checkpoint is Phase G, Implementation Governance)
- **Compliance level:** Non-conformant as submitted; Conformant with the conditions met

## Summary
The need is real. Customer data management and personalisation are both red capabilities. Customer profiles sit in four stores with an estimated 18% duplicates, and Strategy 2 (Kestrel Club revenue from 45% to 60%) depends on fixing this. All five reviewers endorsed with conditions, and all five raised the same central flaw.

**The architecture is not acceptable as proposed.** A marketing tool would become the enterprise golden record, while customer service already wants the same record. That makes it an enterprise data object, owned by the business, not by one consuming department (P3). On top of that:
- **it adds a fifth customer database and retires none.** Loyalty and marketing automation (both *Tolerate*) keep their own, and the 2027 lakehouse and 2028 customer data product would create a second golden record
- **it jumps the roadmap order.** Data governance comes before the CDP; the CDP *decision* was planned for 2027 and personalisation for 2028
- **"IT only provides feeds" means point-to-point.** That goes against P5, ADR-0001 and ADR-0002, and marketing-run operation creates gaps in access, export control and logging for an NIS2 important entity
- **consent lives in a *Tolerate* marketing tool** with no enterprise owner
- **the privacy risk is high.** About 2.3m profiles plus clickstream and AI profiling require a DPIA (GDPR Art. 35). Inferring pregnancy is inferring health data (Art. 9). Sending audiences to Meta and Google means joint controllership, prior consent and US transfers
- **the benefits don't hold yet.** They are stated as percentages, not euros: about €3.0m over 3 years against a 3-year payback expectation, with no baseline or attribution
- **the timing doesn't work.** A Q4 2027 go-live lands in the change freeze (1 November to 6 January) and competes for capacity with the WMS replacement and the DC exit
- **commercial lock-in.** Licensing by profile volume rewards duplicates, and a vendor identity graph is hard to exit (P6)

**Target architecture.** One **enterprise customer master** with **identity resolution** (golden customer ID, match/merge rules) and one **central consent and preference service**. Both are owned by the Customer & Commerce business owner and run as governed enterprise capabilities, converging on the lakehouse **customer data product** in 2028. A CDP or activation tool **consumes** the master and consent through Azure Integration Services (AIS) and the lakehouse, builds segments, and activates them to marketing automation and the webshop (phase 1) and, after a gate, to paid media (phase 2). Customer service (Salesforce) consumes the same golden record through governed APIs. This is the same pattern as [ADR-0001](../decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md) and [ADR-0002](../decisions/ADR-0002-one-wms-standard-for-distribution-centres.md): consumers use our contracts, so the tools behind them can be replaced.

**Phasing.**
- **Phase 1 (2027):** customer master and identity resolution, central consent, and segments for e-mail and the webshop. Models are transparent, low-risk segmentation only.
- **Phase 2 (2028, after a gate):** paid-media audiences, AI next-best-offer, and opt-in non-sensitive life events.

## Conditions
These conditions are the architecture requirements for this initiative. Once the A-conditions are met, they become its Architecture Contract (TOGAF Phase G; see the [tailored framework](../framework/tailored-architecture-framework.md#6-architecture-contracts)).


### A. Before the contract
| # | Condition | Raised by | Owner | Due |
|---|---|---|---|---|
| A1 | **Options analysis, recorded in ADR-0003 before any vendor is chosen.** Compare (a) a composable CDP on the lakehouse plus a reverse-ETL/activation tool; (b) extending existing tools (Salesforce Data Cloud, or the marketing automation CDP module); (c) a standalone SaaS CDP. Selection criteria are agreed by Customer & Commerce and EA **before** scoring. Criteria cover: **5-year TCO** (signed off by FinOps), lakehouse reuse and timing, fit with central consent, exit and identity-graph portability, time to phase 1, and how many customer stores remain. Decide where identity resolution runs (see ruling a). **Time-boxed to 8 weeks.** | App, Data, Bus, AI | Application architect + Customer & Commerce business owner; FinOps for TCO | Criteria 18 Dec 2026; analysis 12 Feb 2027 |
| A2 | **Customer data owner appointed**: a named business owner in Customer & Commerce for customer master, identity and consent. Marketing and Service are both consumers. A data steward is named. [ADR-0003](../decisions/ADR-0003-enterprise-customer-master-and-consent.md) is accepted with the A1 outcome. | Data, Bus, App, Sec | CIO + Customer & Commerce leadership | Owner 15 Jan 2027; ADR accepted 12 Mar 2027 |
| A3 | **TIME decision for marketing automation and loyalty** (replace, shrink to a consumer of the master, or keep), with a target state that states which customer stores are retired. **No net fifth copy:** the end state has fewer customer stores, not more. | App, Data | Application architect | 12 Feb 2027 |
| A4 | **Business case in euros**: KPIs baselined now (Club revenue share, campaign conversion, duplicate rate, cost per acquisition); attribution through holdout/control groups; **payback ≤3 years on phase-1 benefits only**. The 10% paid-media saving is phase-2 upside and is **not** counted towards the payback (ruling f). Uses the A1 TCO. | Bus, AI | CMO + FinOps | 26 Feb 2027 |
| A5 | **DPIA with DPO advice** (GDPR Art. 35), covering phase 1 in full and setting the design constraints for phase 2. It covers lawful basis per purpose, profiling, transparency, retention and the vendor-hosted full profile. Residual risk is formally accepted by the customer data owner. | Sec, Data, AI | DPO + customer data owner | 5 Mar 2027 |
| A6 | **Scope locked in contract and configuration.** **Art. 9 inference (pregnancy, health, and any other special category) is permanently out of scope**, and the vendor features that do this are disabled. Phase 1 = identity resolution, consent, and e-mail and webshop segments. No life-event models, no paid-media audiences and no AI next-best-offer in phase 1. | Sec, AI, Data, Bus | CMO | 12 Mar 2027 |
| A7 | **Contract terms**: EU data residency and processing, a subprocessor list, 24h breach notification, deletion on request and at exit. **Full export** of profiles, the identity graph, match rules, features and scores in a usable format, plus exit assistance. **Pricing that does not penalise dedup** (priced on resolved profiles, or volume-capped). Model explainability and a per-model switch-off. | Data, App, Sec, AI | Procurement + Vendor management | 12 Mar 2027 |
| A8 | **NIS2 supplier security assessment** of the selected vendor(s): ISO 27001 / SOC 2 evidence, supply-chain risk, incident notification, EU processing, and the access model. | Sec | CISO | 12 Mar 2027 |
| A9 | **Phased delivery plan and capacity check** against the WMS Tilburg replacement and the DC exit. Phase 1 is planned to go live by **30 September 2027**, with a go/no-go on 31 August 2027 (see B8). The plan names the shared resources (Integration, Platform, Data & AI) and states that **WMS has priority** wherever they collide. | Bus, App, AI | IT portfolio management + CMO | 26 Feb 2027 |
| A10 | **Operating model (RACI)**. Marketing owns use cases, segments, journeys and campaigns, self-service within guardrails. A Customer & Commerce / Data & AI product team owns the platform, integrations, identity and access. The CISO sets access and export controls. Consent and the customer master stay with the data owner. **No shadow IT.** | App, Sec, Bus | CIO + CMO | 26 Feb 2027 |
| A11 | **Customer domain first in the 2027 data governance programme.** Pull forward the customer domain: classification and retention rules per attribute, plus data-quality KPIs with a duplicate-rate target (baseline about 18%; target set in A4). | Data, Bus, Sec | Data governance lead + customer data owner | 26 Feb 2027 |

### B. Before go-live (phase 1 unless stated)
| # | Condition | Raised by | Owner | Due |
|---|---|---|---|---|
| B1 | **Central consent and preference service live as the single source of truth.** Consent is migrated out of marketing automation. The CDP and every activation channel check consent **per purpose and per attribute, in real time, before activation**. | Data, Bus, Sec, AI | Customer data owner + C&C product team | Before phase 1 go-live |
| B2 | **All feeds and activation through AIS or the lakehouse** on versioned, contract-first interfaces. No vendor connectors that bypass AIS, and no point-to-point. The Integration architect signs off the design. | App, Data, Chair (coverage) | Integration lead | Design 30 Apr 2027; build before go-live |
| B3 | **Customer domain governance operational**: steward active; classification and retention applied per attribute; data-quality KPIs and the duplicate rate reported monthly. | Data, Bus | Customer data owner + Data governance lead | Before phase 1 go-live |
| B4 | **Access and export control**: Entra SSO with MFA; RBAC; **four-eyes approval** of new export destinations and new activated segments; PAM for admin accounts (aligned with the 2027 PAM programme, with an interim compensating control if PAM is late); audit and export logs to **Sentinel**. | Sec, AI | CISO + Platform team | Before phase 1 go-live |
| B5 | **Data-subject rights end to end**: access, erasure and objection reach every downstream system, including the source stores (and ad platforms in phase 2). Retention rules are executed automatically. | Sec, Data | DPO + C&C product team | Before phase 1 go-live |
| B6 | **Measurement design**: holdout and control groups in place from day one; benefits reported **only as incremental uplift**. | AI, Bus | CMO + Data & AI | Before phase 1 go-live |
| B7 | **AI inventory and oversight**: every model or AI segment is registered with its AI Act classification, owner, evaluation result and switch-off. New AI segments need four-eyes approval before activation. No sensitive attributes are used in any audience. | AI, Sec | AI governance lead | Before each model goes live |
| B8 | **Go-live window**: phase 1 live by **30 September 2027**, then ≥4 weeks of stabilisation before the 1 November freeze. Hard go/no-go on **31 August 2027**. No go-live in October, and no cutover in the same week as the WMS cutover. If the window is missed, go-live moves to **February 2028**. Black Friday 2027 is upside, not a commitment. | App, AI, Bus | Steering committee | Go/no-go 31 Aug 2027 |

### C. Later (phase 2 and convergence)
| # | Condition | Raised by | Owner | Due |
|---|---|---|---|---|
| C1 | **Phase-2 gate at the ARB**, based on ≥6 months of holdout-measured uplift against the A4 baseline. Formal **benefits reviews at 12 and 24 months**. | Bus, AI | CMO | Gate Q2 2028; reviews Q4 2028 and Q4 2029 |
| C2 | **Paid media (phase 2 only)**: DPIA update; joint-controller agreements with Meta and Google; a transfer impact assessment; **only consented, hashed identifiers, sent server-side**; no raw clickstream leaves Kestrel; opt-out honoured downstream. | Sec, Data, AI | DPO + CMO | Before the first paid-media activation |
| C3 | **Non-sensitive life events (for example, moving house), phase 2 only**: opt-in, transparent to the customer, DPIA update and responsible-AI review. Art. 9 remains out (A6). | Bus, Sec, AI, Data | CMO + AI governance lead | Before any life-event model |
| C4 | **Customer service consumes the golden record** through governed AIS APIs, with a separate purpose assessment for the Salesforce reuse. | Data, App, Sec | C&C product team + DPO | 2028 |
| C5 | **Convergence on the lakehouse customer data product**: if A1 picks (b) or (c), identity resolution and next-best-offer move to the lakehouse, or a documented decision records why they stay. Reviewed in 2028. | AI, App, Data | Data & AI lead | Review Q3 2028 |
| C6 | **Retire or shrink customer stores** in line with the A3 TIME decision. | App | Application architect | Plan Q2 2028; executed by 2029 |

## Chair's rulings
- **(a) Golden record or activation layer?** *Ruling:* **activation layer.** The customer master, identity resolution and consent are enterprise capabilities. Customer service needs the same record, so marketing cannot own it alone. **Owner:** a named business owner in Customer & Commerce (A2). Marketing and Service are both consumers; Data & AI is the custodian. Where identity resolution *physically* runs is an A1 outcome. It may run in the selected tool as an interim implementation only if Kestrel owns and can export the identity graph and match rules (A7), the golden ID is published through AIS, and it converges on the lakehouse customer data product (C5). The tool is never the system of record. Recorded in ADR-0003.
- **(b) Product decision and the roadmap order.** *Ruling:* options a/b/c **before** any vendor choice, **time-boxed to 8 weeks** (12 February 2027). This does not break the roadmap: the CDP decision was planned for 2027, and it now falls in Q1 2027. The "governance first" dependency is met by **pulling the customer domain forward** in the 2027 governance programme (A2, A11), not by waiting for the whole programme. The board sets **no default option**. Option (c) is acceptable only with the exit and pricing terms in A7. Option (b) must show it does not deepen Salesforce dependence beyond the A3 target state.
- **(c) Timing.** *Ruling:* phase 1 goes live **by 30 September 2027 or in February 2028**. There is no October go-live and no go-live in the freeze (B8). **WMS Tilburg has priority** on shared Integration and Platform capacity: it has a hard support deadline, and the CDP does not. If the A9 capacity check shows a collision, the board would rather move phase 1 to February 2028 than risk either programme. Black Friday 2027 is upside, not the design driver.
- **(d) Life events.** *Ruling:* **pregnancy, health and every other Art. 9 inference is permanently out**. This is not waivable by the ARB, and it is enforced in contract and configuration (A6). Other life events (for example, moving house) are **phase 2 only**, opt-in and transparent, after a DPIA update and responsible-AI review (C3).
- **(e) Marketing autonomy vs IT and governance.** *Ruling:* marketing gets **self-service autonomy over use cases, segments, journeys and campaigns**, within guardrails. The **platform, integrations, identity and access** are run by a product team (Customer & Commerce with Data & AI). **Consent and the customer master** belong to the data owner. **New export destinations and new AI segments** need four-eyes approval (B4, B7). "IT only provides the feeds" is rejected (A10).
- **(f) Paid-media trade-off.** *Ruling:* **compliance first; accept the lower reach.** Paid media is phase 2, sent server-side with consented hashed identifiers only and under joint-controller agreements (C2). The 10% paid-media saving is **removed from the phase-1 payback** (A4) and treated as phase-2 upside. The DPIA and joint-controller work (2–3 months) runs in parallel with phase 1, so it does not delay it. The customer data owner accepts the residual risk on DPO advice.
- **Consent location.** Data, Business and Security agree. *Ruling:* consent moves out of marketing automation into one central service **before** phase 1 go-live (B1). Without it there is no activation.

## Principle compliance and dispensations
| Principle | Status |
|---|---|
| P1 Business value first | ⚠️ Strong strategic link; benefits not in euros → resolved by A4, B6, C1 |
| P2 Reuse > buy > build | ❌ Lakehouse and existing tools not considered → resolved by A1, A3 |
| P3 Data is an owned asset | ❌ Marketing tool as golden record, no owner, 5th copy → resolved by A2, A3, A11, B3, ADR-0003 |
| P4 Secure & private by design | ❌ DPIA, Art. 9, ad platforms, access → resolved by A5, A6, A8, B1, B4, B5, C2 |
| P5 Loosely coupled via standard interfaces | ❌ Point-to-point feeds → resolved by B2, C4 |
| P6 Cloud-smart, with an exit | ❌ Identity-graph lock-in, volume pricing → resolved by A7, C5 |
| P7 Standardise the platform | ⚠️ Risk of a parallel data platform → resolved by A1, C5 |
| P8 Responsible AI | ❌ Black-box models, no evaluation or oversight → resolved by A6, B6, B7, C3 |
| P9 Design for operations | ⚠️ Marketing-run platform → resolved by A10, B4 |
| P10 Decisions are recorded | → [ADR-0003](../decisions/ADR-0003-enterprise-customer-master-and-consent.md) (Proposed), finalised with the A1 outcome |

No dispensations granted. The Art. 9 exclusion cannot be dispensed.

## Review coverage
The Information & Data, Business, Application, Security and AI & Innovation architects reviewed the proposal. Three architects were not asked:
- **Integration architect.** Every feed and every activation path must run through AIS, so the Integration architect signs off the design under **B2**.
- **Technology & Cloud architect.** This is SaaS or lakehouse hosting with no new infrastructure. The 5-year TCO is covered by FinOps in **A1**.
- **Solution architect.** Should be involved in the phased plan (**A9**) before the 12 March checkpoint.

# ARB review: Replace the WMS at the Tilburg distribution centre (DEMO)

- **Date:** 2026-12-10
- **Requested by:** Supply Chain Director ([proposal](../proposals/wms-tilburg-replacement.md))
- **Reviewers:** Business, Application, Integration, Technology & Cloud, and Solution architects
- **Chair:** Architecture Governance Lead
- **Prepared by:** AI architecture team: the reviewing architect agents, with the governance-lead agent drafting the verdict
- **Decided by:** Head of Enterprise Architecture, 2026-12-10 (approved as drafted, before the human decision gates were introduced)
- **Verdict:** **Endorse with conditions.** The board endorses the **investment and the replacement** of WMS v9 at Tilburg. It does **not endorse FlowWMS as the choice**. The **Duisburg SaaS WMS is the default to beat** ([ADR-0002](../decisions/ADR-0002-one-wms-standard-for-distribution-centres.md), proposed). No contract is signed until conditions A1–A10 are met; the proposal returns to the ARB on **26 February 2027** for the contract checkpoint.
- **Back at the ARB:** 2027-02-26 (contract checkpoint)
- **ADM phase:** Phase E, Opportunities and Solutions (the return checkpoint is Phase G, Implementation Governance)
- **Compliance level:** Non-conformant as submitted; Conformant with the conditions met

## Summary
The need is real and urgent. Warehouse management is a red capability, Tilburg handles 70% of online orders, WMS v9 loses vendor support in December 2027, and it sits in the datacentre Kestrel leaves in December 2028. Strategy 3 (2-day delivery) depends on it. Replacing it is the right call (TIME = Eliminate), and the board backs the budget envelope in principle.

**The choice and the plan are not acceptable as proposed.** All five reviewers raised the same central flaw: FlowWMS was picked from a vendor demo and the **Duisburg SaaS WMS, live since 2025 and our candidate standard, was not considered**. A second WMS product means two operating models, double licences, skills and integrations, against One Kestrel, P2, P7 and the IT-cost target. On top of that:
- **integrations create rework:** direct RFC into an SAP that moves to RISE in 2027–28; a nightly file to KestrelOMS, which is being eliminated; a vendor carrier hub that duplicates Duisburg's
- **the benefits don't hold:** real-time waves need real-time orders, but the nightly file stays; the run-cost saving is only €90k a year on €2.8m, so the 3-year payback rests on an unbaselined 25% productivity gain
- **the delivery plan has no slack:** about 9 months to a big-bang September go-live, no pilot, no rollback, no fallback if it slips past the freeze, vendor-only professional services and an unsolved key-person risk
- **resilience is undefined:** a DC handling 70% of online orders becomes internet-dependent with no SLA, RTO/RPO or offline fallback

**Target architecture.** One WMS standard for both DCs (Duisburg's, unless a time-boxed fit-gap proves a business-blocking gap). All WMS integrations run through Azure Integration Services (APIM, Service Bus) with contract-first, RISE-compatible interfaces, intraday order and shipment messages on a canonical contract that can be re-pointed to the new OMS, and carrier status through the integration platform. The same pattern as [ADR-0001](../decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md): consumers use our contracts, so systems behind them can be replaced.

## Conditions
These conditions are the architecture requirements for this initiative. Once the A-conditions are met, they become its Architecture Contract (TOGAF Phase G; see the [tailored framework](../framework/tailored-architecture-framework.md#6-architecture-contracts)).


### A. Before the contract
| # | Condition | Raised by | Owner | Due |
|---|---|---|---|---|
| A1 | **Options analysis with fit-gap, recorded in ADR-0002.** Compare (a) extending the **Duisburg SaaS WMS** to Tilburg (default) with (b) FlowWMS. Selection criteria agreed by Supply Chain and EA **before** scoring. The fit-gap covers real-time wave picking at Tilburg volumes, peak load, robotics readiness, interface reuse and rollout time. FlowWMS is chosen only if the fit-gap shows a **business-blocking gap** in the Duisburg WMS. **Time-boxed to 7 weeks**, ending 29 January 2027. | Bus, App, Int, Sol | Application architect + Supply Chain Director | Criteria 18 Dec 2026; fit-gap 29 Jan 2027 |
| A2 | **5-year TCO** of FlowWMS vs extending the Duisburg licence: licences, implementation, integrations, skills and run cost, signed off by FinOps. | Tech, App | FinOps | 29 Jan 2027 |
| A3 | **Rebuilt business case**: KPIs baselined now (order lines per hour, wave cycle time, order-to-ship lead time, error rate); WMS-only benefits separated from benefits that depend on the event backbone or new OMS; **payback ≤3 years on WMS-only benefits**; sensitivity at 10%, 15% and 25% productivity gain. | Bus, Int | Supply Chain Director | 12 Feb 2027 |
| A4 | **Extended WMS v9 support to at least Q2 2028**, priced and signed, as the safety net for the go-live window (see B4). | Bus, App, Sol | Vendor management | 26 Feb 2027 |
| A5 | **Delivery plan and assurance**: bottom-up plan with **≥8 weeks contingency** and a pilot-then-phase cutover; an **independent delivery lead / SI and test assurance**; vendor professional services in a bounded scope; backfill for the 2 key users and a knowledge-capture plan (key users and the external consultant) starting now. | Sol, App, Bus, Tech | Supply Chain Director (programme sponsor) | 26 Feb 2027 |
| A6 | **Integration design, signed off by the Integration architect.** <br>• **no direct RFC**: SAP via AIS with RISE-compatible contracts, aligned with the SAP migration waves <br>• **intraday** order and shipment messages on Service Bus using a canonical contract; KestrelOMS sits behind a **replaceable adapter** that can be re-pointed to the new OMS <br>• carrier status via the integration platform, **one carrier pattern with Duisburg**; no vendor carrier hub <br>• Business case (A3) re-run on this design | Int, App, Tech, Sol | Integration lead | 12 Feb 2027 |
| A7 | **Tender and contract terms**: documented APIs, outbound events/webhooks and rate limits; **SLA ≥99.9%, RTO ≤4h, RPO ≤15 min**; EU hosting; data export in a usable format and exit assistance. | Int, Tech, App | Procurement | 26 Feb 2027 |
| A8 | **NIS2 supplier security assessment** of the selected WMS vendor (supply-chain risk, incident notification, EU processing, access to our network). | Chair (coverage) | CISO | 26 Feb 2027 |
| A9 | **Connectivity**: diverse dual WAN/internet links for Tilburg designed and ordered; SAP connectivity designed to survive the move to RISE. | Tech | Platform team | 26 Feb 2027 |
| A10 | **Works council engagement plan** for the changes to warehouse work (process, scanning, productivity measurement). | Bus | Supply Chain Director + HR | 26 Feb 2027 |

### B. Before go-live
| # | Condition | Raised by | Owner | Due |
|---|---|---|---|---|
| B1 | **Knowledge and people ready**: knowledge captured from the 2 key users and the consultant, process redesign done, super-users trained per zone. | Bus, Sol | Supply Chain Director | Before pilot (30 Jun 2027) |
| B2 | **Integrations built as designed (A6)** with idempotency, replay, **daily stock reconciliation** with SAP, end-to-end monitoring and a full-volume integration test. | Int, App | Integration lead | Before pilot |
| B3 | **Cutover**: pilot one flow or zone, then phase; written go/no-go criteria; **≥2 dress rehearsals**; performance test at **1.5x peak**; tested **rollback to v9** with stock reconciliation. | Sol, Tech, Int, Bus | Delivery lead | Before each phase |
| B4 | **Go-live window**: full cutover by **15 September 2027**, then **≥6 weeks hypercare** before the 1 November freeze. Hard go/no-go on **15 August 2027**; if missed, cutover moves to **the second half of January 2028** on extended v9 support (A4). | Sol, Tech, Bus | Steering committee | Go/no-go 15 Aug 2027 |
| B5 | **Resilience**: dual links live; tested runbook for vendor or connectivity outage (degraded or offline picking); DR test passed. | Tech | Platform team | Before full cutover |
| B6 | **Observability**: WMS and integration monitoring into Platform alerting and **Sentinel**; joint incident runbook with the vendor. | Tech, Int | Platform team | Before pilot |

### C. Later
| # | Condition | Raised by | Owner | Due |
|---|---|---|---|---|
| C1 | **Robotics as a separate phase** with its own business case, a contract-first robotics interface and a latency/edge design. | Bus, Int, Tech, Sol | Supply Chain Director + Solution architect | Business case Q1 2028 |
| C2 | Publish **stock and shipment events on the event backbone**; re-point the KestrelOMS adapter to the new OMS when it goes live. | Int, App | Integration lead | With the event backbone / new OMS NL (2028) |
| C3 | If a deviation from ADR-0002 is granted: a **plan to converge both DCs on one WMS**. | App | Application architect | Q2 2028 |
| C4 | **Benefits review** against the A3 baselines, 6 months after full cutover. | Bus | Supply Chain Director | Q1–Q2 2028 |

## Dissent and trade-offs (chair's ruling)
- **Application: Do not endorse vs. the other four: Endorse with conditions.** *Ruling:* **Endorse with conditions.** The replacement is not optional: support ends in December 2027 and the DC exit follows in 2028, so a "do not endorse" would only stall a red capability. But the board **adopts Application's substance in full**: FlowWMS is not endorsed, the Duisburg WMS is the default to beat (ADR-0002), and no contract is signed until A1–A10 are met. In effect the vendor choice is sent back for resubmission at the 26 February checkpoint; the investment is not.
- **Go-live timing: Business (~June 2027) vs. Technology (30 Sept, ≥4 stable weeks) vs. Solution (mid-Sept, ≥6 weeks hypercare, else January 2028).** *Ruling:* full cutover by **15 September 2027** with ≥6 weeks hypercare before the freeze. This meets Technology's requirement and Solution's stricter one. A full cutover in June is not realistic with a contract in March, but **June 2027 stands as the pilot start** (one flow or zone), which gives Business early benefit and de-risks the big step. The fallback is **January 2028 on extended v9 support** (A4), decided at a hard go/no-go on **15 August 2027**. No one cuts over in October.
- **Does the Duisburg fit-gap fit the deadline?** *Ruling:* **yes.** It is time-boxed to 7 weeks (29 January 2027) and runs in parallel with no-regret work that every option needs: KPI baselines (A3), v9 support extension (A4), integration design (A6), knowledge capture (A5), works council (A10) and the NIS2 assessment (A8). Reusing the Duisburg WMS (existing tenant, configuration template, skills and interfaces) is probably also the **fastest** delivery route. If the fit-gap runs late, the date moves to the fallback; the fit-gap is not skipped.
- **Vendor professional services vs. independent partner.** *Ruling:* vendor PS may configure the product, in a bounded scope. Design authority, delivery leadership and test assurance are independent (A5).
- **Payback.** Business notes that €90k a year in run-cost savings cannot carry €2.8m. *Ruling:* the 3-year payback must stand on WMS-only benefits (A3). Benefits that need the event backbone or new OMS are shown separately and not counted towards it.
- **Nightly file vs. intraday messages.** Integration and Business both show that real-time waves fed by a nightly order file cannot deliver the 25% gain. *Ruling:* intraday messages on Service Bus from day one (A6). It costs little more than rebuilding the file interface and is reused by the new OMS.

## Principle compliance and dispensations
| Principle | Status |
|---|---|
| P1 Business value first | ⚠️ Driver is clear; benefits to be baselined and separated (A3, C4) |
| P2 Reuse > buy > build | ❌ → resolved by A1, A2, ADR-0002 |
| P3 Data is an owned asset | ⚠️ SAP stays the source of truth for stock → resolved by B2 (daily reconciliation) |
| P4 Secure & private by design | ⚠️ → resolved by A8 |
| P5 Loosely coupled via standard interfaces | ❌ → resolved by A6, A7, B2, C2 |
| P6 Cloud-smart, with an exit | ❌ → resolved by A7, A9, B5 |
| P7 Standardise the platform | ❌ → resolved by A1, ADR-0002, C3 |
| P8 Responsible AI | n/a (no AI in scope) |
| P9 Design for operations | ❌ → resolved by A7, B3, B5, B6 |
| P10 Decisions are recorded | → [ADR-0002](../decisions/ADR-0002-one-wms-standard-for-distribution-centres.md) (Proposed), finalised with the A1 outcome |

No dispensations granted.

## Review coverage
Business, Application, Integration, Technology & Cloud and Solution architects reviewed the proposal. **Security and Information & Data were not asked**: this is warehouse operations with no customer data and no new external exposure. Security should still assess the WMS vendor under **NIS2 (supply chain)** before the contract; that is condition **A8**. The AI & Innovation architect was not asked; robotics is out of scope until C1.

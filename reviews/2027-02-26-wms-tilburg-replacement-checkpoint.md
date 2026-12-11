# ARB review: Replace the WMS at the Tilburg distribution centre, return checkpoint (Phase G)

- **Date:** 2027-02-26
- **Requested by:** Supply Chain Director ([proposal](../proposals/wms-tilburg-replacement.md)); [checkpoint submission](../proposals/checkpoints/wms-tilburg-2027-02-26.md)
- **Reviewers:** Business, Application, Integration, Technology & Cloud, Security, Solution, and Information & Data architects
- **Chair:** Architecture Governance Lead (the `governance-lead` agent drafts the verdict)
- **Prepared by:** AI architecture team: the seven reviewing architect agents, with the governance-lead agent drafting the verdict and rulings
- **Decided by:** Head of Enterprise Architecture, 2027-02-26 (gates 1, 2 and 3)
- **Verdict:** **Endorse with conditions.** The board endorses the Duisburg SaaS WMS as the direction for Tilburg. It does **not sign the vendor contract or the Architecture Contract today**: nine of the ten A-conditions are not met. Full cutover moves to the **second half of January 2028**.
- **Back at the ARB:** 2027-04-23 (contract checkpoint)
- **ADM phase:** Phase G, Implementation Governance (return checkpoint)
- **Compliance level:** Non-conformant as submitted; Conformant with the conditions met

## Summary
**The choice is right, the contract is not ready.** The fit-gap brought Tilburg to the same warehouse system as Duisburg, which is what the board asked for in December. All seven architects support that choice, and all seven advise against signing today.

Four reasons carry the decision:
- **The business case has no margin.** The claimed payback of 3.0 years leaves out known costs. With recovery within 4 hours, carrier links built to our standards and v9 support included, it becomes **about 3.6 years**, against a limit of 3. It also relies on measuring picking speed per employee, which the works council opposes.
- **The plan cannot hold September.** Eight weeks of contingency, as required, moves the cutover to October, which the board has ruled out. A key user leaves a month before the pilot.
- **The safety net is missing.** The quote for extended v9 support expires on 31 March, but the project planned to sign after 15 August.
- **Resilience and security fall short.** Both network lines share one cable duct, weekend recovery takes 8 hours, and the supplier assessment leaves two topics open.

**The cost of waiting:** probably the €150k discount, and about €250k of benefits delayed by four months. The vendor is asked today to extend the discount; the plan does not count on it.

## Status of the original A-conditions
| # | Status | Evidence, or what is missing |
|---|---|---|
| A1 | Not met (restated) | Fit-gap done, but not recorded in ADR-0002. FlowWMS's result is missing, and peak volume is tested to 1.1 times against the 1.5 that B3 requires. |
| A2 | Not met (restated) | Totals are correct and signed off. Skills are not shown, and it is unclear whether Duisburg's figure includes integrations. |
| A3 | Not met (restated) | Payback leaves out known costs; no baseline values; depends on per-employee measurement. |
| A4 | Not met (restated) | Priced at €180k but unsigned; the quote expires before the planned decision. |
| A5 | Not met (restated) | 5 weeks contingency instead of 8; one of two key users covered; no phases or rehearsals shown. |
| A6 | Not met (restated) | Uses the vendor carrier hub that A6 excludes; no re-run of the business case shown. |
| A7 | Not met (restated) | Weekend recovery of 8 hours against 4; export format not stated. |
| A8 | Not met (restated) | Nothing reported on incident notification or access to our network; non-EU support is still possible. |
| A9 | Not met (restated) | Two providers, but one shared duct for the last 300 metres. |
| A10 | **Met** | Engagement plan agreed on 11 February. The works council's objection is handled in A3 and A11. |

## Conditions
Only conditions restated or added at this checkpoint are listed. All other B- and C-conditions stay as set in the [December review](2026-12-10-wms-tilburg-replacement.md); their pilot and cutover dates follow the new plan in A5. Once the A-conditions are met they form the Architecture Contract.

### A. Before the contract (checkpoint of 23 April 2027)
| # | Condition | Raised by | Owner | Due |
|---|---|---|---|---|
| A1 | **Fit-gap recorded in ADR-0002 (restated).** The full comparison with FlowWMS, and both remaining gaps (peak volume, robotics). The Solution architect checks it, because the Application architect helped write the submission. | App | Application architect + Supply Chain Director | 16 Apr 2027 |
| A2 | **5-year cost (restated).** Like-for-like breakdown including skills, integrations, network lines and running v9 in parallel, signed again by FinOps. | App, Tech | FinOps | 9 Apr 2027 |
| A3 | **Business case (restated).** Payback of at most 3 years, with all costs, without per-employee data, and with the baseline values. If it fails, the Head of Enterprise Architecture and the CIO decide on a longer payback or a smaller scope. | Bus, Data | Supply Chain Director | 16 Apr 2027 |
| A4 | **Extended v9 support signed (restated)**, to 30 June 2028, before the quote expires. The *Retire* date of v9 in the standards list moves with it (Phase H). | Sol, App, Bus | Vendor management | 19 Mar 2027 |
| A5 | **Delivery plan for January 2028 (restated).** At least 8 weeks contingency; new pilot and go/no-go dates; phases, rehearsals and the 1.5x peak test; contracted delivery lead and test partner; both key users covered; a named stock owner; a capacity check against the other programmes. | Sol, Bus, Data | Supply Chain Director | 16 Apr 2027 |
| A6 | **Integration design without the carrier hub (restated).** Carrier links through Azure Integration Services; signed design attached. | Int | Integration lead | 9 Apr 2027 |
| A7 | **Contract terms (restated).** Recovery within 4 hours at all times; exit without penalty if the 1.5x peak test fails; API limits; export format; support from the EU only from 1 June 2027 and no real Tilburg data before then; incident notification; audit rights. | Tech, Sec, Int | Procurement + CISO | 16 Apr 2027 |
| A8 | **Supplier assessment (restated)** on all four topics, including whether Duisburg's data is exposed to non-EU support today. | Sec | CISO | 9 Apr 2027 |
| A9 | **Separate network route (restated)** or wireless backup ordered. | Tech, Sec | Platform team | 16 Apr 2027 |
| A11 | **Works council and privacy.** The works council's position built into the design; privacy assessment (DPIA) done; Legal confirms by 12 March whether advice or consent is needed before signing. | Data, Bus, Sec | Supply Chain Director + HR, with Legal | 16 Apr 2027 |

### B. Before go-live
| # | Condition | Raised by | Owner | Due |
|---|---|---|---|---|
| B1 | **Knowledge and people ready (restated).** As in December, plus: the leaving key user's knowledge captured and tested by a successor before they leave on 31 May. | Bus, Sol | Supply Chain Director | 14 May 2027 (capture); rest before pilot |
| B4 | **Go-live window (restated).** Full cutover in the second half of January 2028, after the change freeze. The new go/no-go date is set in A5. | Sol, Bus | Steering committee | 23 Apr 2027 (date agreed) |
| B7 | **Non-EU support access proven blocked.** | Sec | CISO | 15 Jun 2027 |

### C. Later
| # | Condition | Raised by | Owner | Due |
|---|---|---|---|---|
| C5 | **Duisburg off the vendor carrier hub**, onto the same pattern as Tilburg. | Int | Integration lead | 31 Mar 2028 |

## Dissent and trade-offs
The seven architects' own reviews, before the chair combined them, are kept as [working papers](working-papers/2027-02-26-wms-tilburg-checkpoint/README.md). The Head of Enterprise Architecture decided the seven points below at gate 2.

- **Sign today for the €150k discount?** All seven architects: no. *Ruling (accepted as proposed):* not today. Signing gives up negotiating power on recovery time, support access and peak capacity.
- **Go-live: September 2027 or January 2028?** The project: 15 September. Business and Solution: January; Solution would keep September as a target. *Ruling (accepted as proposed):* January 2028. Eight weeks of contingency does not fit before September, and the December ruling moves the date if the fit-gap runs late.
- **Return: 12 March, 19 March or 23 April?** Solution: 12 March. Application and Technology: 19 March. Business: after the works council's advice of 15 April. *Ruling (accepted as proposed):* 23 April, so that the advice still counts.
- **Temporary dispensation for the carrier hub?** Integration: grant, with an end date and the €140k reserved. Security: not until the supplier assessment covers it. *Ruling (accepted as proposed):* refused. The standards list marks connectors that bypass our integration platform *Not permitted*, and January leaves time to build it properly.
- **Payback limit.** Business, Technology and Application calculate more than 3 years. *Ruling (accepted as proposed):* the 3-year limit stands; Supply Chain must prove it (A3).
- **A8: met (Data) or not met (Security)?** *Ruling (accepted as proposed):* not met. Two of the four required topics are unreported.
- **ADR-0002: accept now or amend first?** The project: accept now. Application: amend first. *Ruling (accepted as proposed):* it stays Proposed and is decided on 23 April, with the evidence from A1.

## Principle compliance and dispensations
| Principle | Status |
|---|---|
| P1 Business value first | ❌ Three-year payback not shown → A2, A3 |
| P2 Reuse before buy before build | ✅ Reuses Duisburg's system |
| P3 Data is an owned asset | ⚠️ Stock owner not named → A5, B2 |
| P4 Secure and private by design | ❌ Non-EU access, no privacy assessment → A7, A8, A11, B7 |
| P5 Loosely coupled through standard interfaces | ❌ Vendor carrier hub → A6, C5 |
| P6 Cloud-smart, with an exit | ⚠️ Exit terms offered; export format open → A7 |
| P7 Standardise the platform | ⚠️ One warehouse system; hub bypasses the standard → A6, C5 |
| P8 Responsible AI | n/a (no AI in scope) |
| P9 Design for operations | ❌ Recovery, network and contingency → A4, A5, A7, A9 |
| P10 Decisions are recorded | ⚠️ [ADR-0002](../decisions/ADR-0002-one-wms-standard-for-distribution-centres.md) stays Proposed → A1 |

No dispensations granted; the request for the carrier hub is refused.

# Architecture Contract: GenAI customer service assistant, Phase 1

> TOGAF Phase G. Agreed between the Architecture Board and the delivery owner when the board endorses with conditions. See the [tailored framework](../framework/tailored-architecture-framework.md#6-architecture-contracts).

> **Status: DRAFT FOR SIGNATURE. Not signed.** The board did not sign on 21 January 2027 because A2, A3, A4, A6, A8 and A10 are open. The chair signs by **written procedure on 29 January 2027** once the CISO (A4), the DPO (A2, A3), the Application architect (A6, A10) and the FinOps lead (A8) confirm closure in writing. Until signature the implementation partner works **only in non-production with synthetic data**, with MFA and no standing rights to the production subscription.

- **Initiative:** GenAI customer service assistant ([proposal](../proposals/genai-customer-assistant.md); [checkpoint submission](../proposals/checkpoints/genai-customer-assistant-2027-01-21.md))
- **ARB review:** [2026-12-10 review](../reviews/2026-12-10-genai-customer-assistant.md); [2027-01-21 return checkpoint](../reviews/2027-01-21-genai-customer-assistant-checkpoint.md)
- **Delivery owner:** Head of Customer Service
- **Architecture Board:** Architecture Governance Lead (chair) on behalf of the board
- **Agreed on:** Not yet; signature planned by written procedure on 2027-01-29
- **Valid until:** go-live plus 3 months (15 September 2027 if go-live is 15 June 2027); Phase 2 needs a new or amended contract

## Scope
**In scope (Phase 1):** a customer-facing assistant in the webshop and app on Azure OpenAI, Azure AI Search and Azure AI Foundry in Kestrel's tenant (EU Data Zone); read-only Q&A on 1,200 knowledge articles; order status and invoice lookup through `getOrderStatus` and `getInvoice` in API Management; handover to a human through Service Cloud messaging. Pilot with 10% of logged-in web traffic from 12 April 2027; go-live 15 June 2027.

**Out of scope:** Phase 2 (returns written to SAP through `createReturn`), planned for 2028 and subject to C1, C2 and C5; activation of the contact-centre platform's bot; any direct access to SAP or Salesforce.

## Architecture to conform to
- Principles: P1–P10 (see [principles](../principles/architecture-principles.md)), in particular P4, P5, P6, P7 and P8
- ADRs: [ADR-0001](../decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md) (Accepted); [ADR-0004](../decisions/ADR-0004-azure-ai-foundry-for-customer-facing-genai-assistants.md) (Proposed; accepted with A6)
- Standards: from the [Standards Information Base](../standards/standards-information-base.md): Azure OpenAI and AI Search in Kestrel's tenant (Standard), Azure Integration Services / API Management, Entra ID; Azure AI Foundry orchestration (Trial, per B19); Azure AD B2C under dispensation D1
- Target views: [ArchiMate view 4, target GenAI assistant](../archimate/views/04-target-genai-assistant-adr-0001.md)

## Conditions
The conditions of the ARB reviews, with their status at this checkpoint (21 January 2027). Restated conditions follow the wording of the [return checkpoint](../reviews/2027-01-21-genai-customer-assistant-checkpoint.md).

### A. Before signature
| # | Condition | Owner | Due | Status |
|---|---|---|---|---|
| A1 | No direct access to SAP or Salesforce; customer-scoped, contract-first APIs through API Management; token validated server-side | Integration lead | Before contract | Met (14 Jan 2027) |
| A2 | AI Act classification rationale signed; entry in the AI use-case register (DPIA and threat model done) | DPO, with the AI architect | 27 Jan 2027 | Open |
| A3 | Log pseudonymisation evidenced; partner sub-processor list and 30-day return/deletion clause; abuse-monitoring position recorded | Procurement + DPO | 27 Jan 2027 | Open |
| A4 | Implementation partner assessed (NIS2 supplier programme) and access controls in place (MFA, PIM just-in-time, no standing production rights, session logs to SIEM) | CISO | 27 Jan 2027 | Open |
| A5 | Business owner and content owner named, with review cycle | Head of Customer Service | Before build | Met (21 Jan 2027) |
| A6 | Options analysis completed as ADR-0004: Copilot Studio assessed; auditable 5-year TCO | Application architect | 27 Jan 2027 | Open |
| A7 | Model, index and logs in Kestrel's tenant, EU Data Zone, our keys; orchestration stateless | Platform team | Before contract | Met (21 Jan 2027) |
| A8 | Cost breakdown per component, cost tags, unit cost reconciled to volumes, provisioned throughput decision | FinOps lead | 27 Jan 2027 | Open |
| A9 | Front end, prompts, flows and tools exportable as code; model swappable | Procurement | Before contract | Met (21 Jan 2027) |
| A10 | One-page technical exit plan with steps, cost and duration (model, orchestration, index, partner to staff) | Application architect | 27 Jan 2027 | Open |

All A-conditions are met before this contract is signed.

### B. Before the pilot (12 April 2027) or go-live (15 June 2027)
| # | Condition | Owner | Due | Status |
|---|---|---|---|---|
| B1 | Evaluation framework (≥300 questions, thresholds, monitoring) | Product owner | 12 Apr 2027 | Open |
| B2 | Pen test and red-team test incl. cross-customer authorisation tests; residual-risk acceptance | CISO | 12 Apr 2027 | Open |
| B3 | Observability, SIEM, rate limiting, bot protection, input/output filtering | Platform team | 12 Apr 2027 (pilot gate) | Open |
| B4 | Human handover to Service Cloud messaging, contract-first | Integration lead | 12 Apr 2027 | Open |
| B5 | Rebuilt business case with sensitivity and KPI baselines | Business owner | 15 Jun 2027 | Open |
| B6 | Target operating model and change plan for the contact centre | Head of Customer Service | 15 Jun 2027 | Open |
| B7 | SLA, RTO/RPO, kill switch and fallback, AI Search ≥2 replicas, index rebuild within 4h | Platform team | 12 Apr 2027 | Open |
| B8 | Production token caps and cost dashboard; peak load test | Platform team | 12 Apr 2027; load test 1 Oct 2027 | Open |
| B9 | Kestrel-owned telemetry into SIEM; runbook with partner RACI; model lifecycle with B1 regression | Platform team | 15 Jun 2027 | Open |
| B10 | Portfolio registration and TIME (Invest; Foundry orchestration Tolerate, review Q1 2028) | Application architect | 15 Jun 2027 | Open |
| B11 | One customer chat entry point; contact-centre bot not activated | Head of Customer Service | 1 Apr 2027 | Open |
| B12 | One least-privilege backend identity per operation; per-customer quotas; specs in API catalogue; APIs in production | Integration lead | 1 Mar 2027 | Open |
| B13 | Pilot gate confirmed at the board's pilot-gate review | Head of Customer Service | 8 Apr 2027 | Open |
| B14 | DPO recommendations: analytics retention, opt-out to a human, PII redaction before logging | DPO + Product owner | 12 Apr 2027 | Open |
| B15 | Azure Policy EU Data Zone only; data-out features off; transcript store in our tenant | Platform team + DPO | 12 Apr 2027 | Open |
| B16 | AI-literacy training (AI Act Art. 4) | Head of Customer Service | 12 Apr 2027 | Open |
| B17 | Two internal AI engineers in post; knowledge transfer; run-ownership decision | C&C product lead; Head of Customer Service | 12 Apr 2027; 15 Jun 2027 | Open |
| B18 | B2C dispensation exit design | Integration lead + Identity programme lead | 12 Apr 2027 | Open |
| B19 | Azure AI Foundry added to the SIB as Trial (Phase H) | Architecture Governance Lead | 31 Mar 2027 | Open |

### C. Later
| # | Condition | Owner | Due | Status |
|---|---|---|---|---|
| C1 | Phase 1 meets its quality gates (B1) | Product owner | Before Phase 2 | Open |
| C2 | createReturn idempotent, audited, explicit customer confirmation, business-rule limits | Integration lead | Before Phase 2 | Open |
| C3 | Reference architecture for the enterprise AI-assistant capability | AI architect | 12 Apr 2027 (draft); 30 Nov 2027 (final) | Open |
| C4 | Exit test: swap model family and orchestration once; rebuild index in a second EU region | Platform team | 30 Sep 2027 | Open |
| C5 | createReturn contract reviewed: API facade surviving SAP RISE and the new OMS; ReturnCreated event | Integration lead | 14 Jan 2028 | Open |
| C6 | Partner offboarding: accounts revoked, secrets rotated, data returned or deleted | CISO + Platform team | 29 Feb 2028 | Open |
| C7 | B2C dispensation closed at Entra External ID cutover | Integration lead + Identity programme lead | 31 Dec 2027 | Open |

## Dispensations
**D1 — Azure AD B2C tokens (P7; SIB status *Retire*).** The assistant's APIs (`getOrderStatus`, `getInvoice`, handover) may validate Azure AD B2C customer tokens until the Entra External ID cutover, **at the latest 31 December 2027**. Exit plan: login-agnostic token validation, customer number from a stable claim, API regression test before cutover (B18, C7). At expiry the APIs are compliant or the initiative returns to the board.

## Compliance checkpoints
| Checkpoint | Date | Expected compliance level |
|---|---|---|
| Contract signature (written procedure) | 2027-01-29 | Compliant (all A-conditions met; D1 recorded) |
| Pilot-gate review | 2027-04-08 | Compliant (pilot-gate B-conditions met) |
| Before go-live | 2027-06-15 | Conformant |
| Dispensation D1 expiry | 2027-12-31 | Conformant, D1 closed |
| Before Phase 2 build | 2028-01-14 | Conformant (C1–C5) |

## Signatures
| Role | Name | Date |
|---|---|---|
| Delivery owner | | |
| Chair, Architecture Board | | |

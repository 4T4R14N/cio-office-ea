# Architecture Contract: GenAI customer service assistant, Phase 1

> TOGAF Phase G. Agreed between the Architecture Board and the delivery owner when the board endorses with conditions. See the [tailored framework](../framework/tailored-architecture-framework.md#6-architecture-contracts).

> **Status: SIGNED on 29 January 2027 by written procedure.** Drafted at the return checkpoint of 21 January 2027; signed once the CISO (A4), the DPO (A2, A3), the Application architect (A6, A10) and the FinOps lead (A8) confirmed closure in writing ([written procedure](../reviews/2027-01-29-genai-customer-assistant-written-procedure.md)). The build starts on 1 February 2027. The partner gets no production role until B21 is met.

- **Initiative:** GenAI customer service assistant ([proposal](../proposals/genai-customer-assistant.md); [checkpoint submission](../proposals/checkpoints/genai-customer-assistant-2027-01-21.md); [closure evidence](../proposals/checkpoints/genai-customer-assistant-2027-01-29-closure.md))
- **ARB review:** [2026-12-10 review](../reviews/2026-12-10-genai-customer-assistant.md); [2027-01-21 return checkpoint](../reviews/2027-01-21-genai-customer-assistant-checkpoint.md); [2027-01-29 written procedure](../reviews/2027-01-29-genai-customer-assistant-written-procedure.md)
- **Delivery owner:** Head of Customer Service
- **Architecture Board:** Architecture Governance Lead (chair) on behalf of the board
- **Agreed on:** 2027-01-29
- **Signed by:** Head of Enterprise Architecture, 2027-01-29, for the Architecture Board (approved as drafted, before the human decision gates were introduced)
- **Valid until:** go-live plus 3 months (15 September 2027 if go-live is 15 June 2027); Phase 2 needs a new or amended contract

## Scope
**In scope (Phase 1):** a customer-facing assistant in the webshop and app on Azure OpenAI, Azure AI Search and Azure AI Foundry in Kestrel's tenant (EU Data Zone); read-only Q&A on 1,200 knowledge articles; order status and invoice lookup through `getOrderStatus` and `getInvoice` in API Management; handover to a human through Service Cloud messaging. Pilot with 10% of logged-in web traffic from 12 April 2027, subject to the pilot gate (B13); go-live 15 June 2027.

**Out of scope:** Phase 2 (returns written to SAP through `createReturn`), planned for 2028 and subject to C1, C2 and C5; activation of the contact-centre platform's bot; any direct access to SAP or Salesforce.

## Architecture to conform to
- Principles: P1–P10 (see [principles](../principles/architecture-principles.md)), in particular P1, P4, P5, P6, P7 and P8
- ADRs: [ADR-0001](../decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md) (Accepted); [ADR-0004](../decisions/ADR-0004-azure-ai-foundry-for-customer-facing-genai-assistants.md) (Accepted 29 January 2027)
- Standards: from the [Standards Information Base](../standards/standards-information-base.md): Azure OpenAI and AI Search in Kestrel's tenant (Standard), Azure Integration Services / API Management, Entra ID; Azure AI Foundry orchestration (Trial, per B19); Azure AD B2C under dispensation D1
- Target views: [ArchiMate view 4, target GenAI assistant](../archimate/views/04-target-genai-assistant-adr-0001.md)

## Conditions
The conditions of the ARB reviews, with their status at signature (29 January 2027). Restated and new conditions follow the wording of the [written procedure](../reviews/2027-01-29-genai-customer-assistant-written-procedure.md).

### A. Before signature
| # | Condition | Owner | Due | Status |
|---|---|---|---|---|
| A1 | No direct access to SAP or Salesforce; customer-scoped, contract-first APIs through API Management; token validated server-side | Integration lead | Before contract | Met (14 Jan 2027) |
| A2 | AI Act classification rationale signed; entry in the AI use-case register (DPIA and threat model done) | DPO, with the AI architect | 27 Jan 2027 | Met (29 Jan 2027): limited risk, signed 25 Jan; register entry AI-001 |
| A3 | Log pseudonymisation evidenced; partner sub-processor list and 30-day return/deletion clause; abuse-monitoring position recorded | Procurement + DPO | 27 Jan 2027 | Met (29 Jan 2027): addendum 26 Jan; exemption applied for, DPO risk acceptance 25 Jan (follow-up in B13) |
| A4 | Implementation partner assessed (NIS2 supplier programme) and access controls in place (MFA, PIM just-in-time, no standing production rights, session logs to SIEM) | CISO | 27 Jan 2027 | Met (29 Jan 2027): assessment 26 Jan, medium risk; P4 breach logged as SEC-2027-004 and remediated by addendum (follow-up in B21, B22) |
| A5 | Business owner and content owner named, with review cycle | Head of Customer Service | Before build | Met (21 Jan 2027) |
| A6 | Options analysis completed as ADR-0004: Copilot Studio assessed; auditable 5-year TCO | Application architect | 27 Jan 2027 | Met (29 Jan 2027): spike evidence; TCO €1.72m; ADR-0004 Accepted |
| A7 | Model, index and logs in Kestrel's tenant, EU Data Zone, our keys; orchestration stateless | Platform team | Before contract | Met (21 Jan 2027) |
| A8 | Cost breakdown per component, cost tags, unit cost reconciled to volumes, provisioned throughput decision | FinOps lead | 27 Jan 2027 | Met (29 Jan 2027): €279k run a year; unit cost corrected to €0.165 platform, €0.52 all-in (corrections in B20) |
| A9 | Front end, prompts, flows and tools exportable as code; model swappable | Procurement | Before contract | Met (21 Jan 2027) |
| A10 | One-page technical exit plan with steps, cost and duration (model, orchestration, index, partner to staff) | Application architect | 27 Jan 2027 | Met (29 Jan 2027): exit test in C4; staffing in B17 |

All A-conditions are met before this contract is signed.

### B. Before the pilot (12 April 2027) or go-live (15 June 2027)
| # | Condition | Owner | Due | Status |
|---|---|---|---|---|
| B1 | Evaluation framework (≥300 questions, thresholds, monitoring); ≥90% passed on a refreshed golden set (restated 29 Jan) | Product owner, with the AI architect | 8 Apr 2027 | Open |
| B2 | Pen test and red-team test incl. cross-customer authorisation tests; residual-risk acceptance | CISO | 12 Apr 2027 | Open |
| B3 | Observability, SIEM, rate limiting, bot protection, input/output filtering | Platform team | 12 Apr 2027 (pilot gate) | Open |
| B4 | Human handover to Service Cloud messaging, contract-first | Integration lead | 12 Apr 2027 | Open |
| B5 | Business case at the pilot gate: €1.72m TCO, 12-month ramp-up, sensitivity 15/20/30%; if payback is over 3 years, an approved fallback (cost lever, scope change, or P1 dispensation signed off by the CFO and the investor), or no pilot; pilot deflection confirms the case at go-live (restated 29 Jan) | Business owner (Head of Customer Service) with Finance (controller) | 8 Apr 2027; 15 Jun 2027 | Open |
| B6 | Target operating model and change plan for the contact centre | Head of Customer Service | 15 Jun 2027 | Open |
| B7 | SLA, RTO/RPO, kill switch and fallback, AI Search ≥2 replicas, index rebuild within 4h | Platform team | 12 Apr 2027 | Open |
| B8 | Production token caps and cost dashboard; peak load test | Platform team | 12 Apr 2027; load test 1 Oct 2027 | Open |
| B9 | Kestrel-owned telemetry into SIEM; runbook with partner RACI; model lifecycle with B1 regression | Platform team | 15 Jun 2027 | Open |
| B10 | Portfolio registration and TIME (Invest; Foundry orchestration Tolerate, review Q1 2028) | Application architect | 15 Jun 2027 | Open |
| B11 | One customer chat entry point; contact-centre bot not activated | Head of Customer Service | 1 Apr 2027 | Open |
| B12 | One least-privilege backend identity per operation; per-customer quotas; specs in API catalogue; APIs in production | Integration lead | 1 Mar 2027 | Open |
| B13 | Pilot gate confirmed at the board's pilot-gate review, now including B5, B20, B21 and the abuse-monitoring position: exemption granted, or renewed risk acceptance co-signed by the DPO and the Head of Customer Service (restated 29 Jan) | Head of Customer Service (DPO for abuse monitoring) | 8 Apr 2027 | Open |
| B14 | DPO recommendations: analytics retention, opt-out to a human, PII redaction before logging | DPO + Product owner | 12 Apr 2027 | Open |
| B15 | Azure Policy EU Data Zone only; data-out features off; transcript store in our tenant | Platform team + DPO | 12 Apr 2027 | Open |
| B16 | AI-literacy training (AI Act Art. 4) | Head of Customer Service | 12 Apr 2027 | Open |
| B17 | First engineer in post 1 Mar; second by 1 May or partner extension decided and costed (~€85k), with no hand-over in peak or freeze; run-ownership decision; engineer roles not cut as a B5 lever without a board decision (restated 29 Jan) | C&C product lead; Head of Customer Service | 1 Mar 2027; 1 May 2027; 15 Jun 2027 | Open |
| B18 | B2C dispensation exit design | Integration lead + Identity programme lead | 12 Apr 2027 | Open |
| B19 | Azure AI Foundry added to the SIB as Trial (Phase H) | Architecture Governance Lead | 31 Mar 2027 | Open |
| B20 | Run cost corrected: unit cost €0.165; AI Search sizing confirmed; partner as a separate line with the €85k fallback; token price per model with input/output split (new 29 Jan) | FinOps lead | 26 Feb 2027 | Open |
| B21 | Virtual-desktop-only partner access enforced by Conditional Access; partner sign-ins reviewed from account creation to 24 Jan 2027 (new 29 Jan) | CISO | 12 Feb 2027, and before any partner production role | Open |
| B22 | Procurement blocks contract signature before the NIS2 supplier assessment (SEC-2027-004) (new 29 Jan) | Procurement lead, with the CISO | 31 Mar 2027 | Open |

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

## Residual risks accepted at signature
| Risk | Treatment | Owner |
|---|---|---|
| Payback 3.4 years at 20% deflection, above the 3-year P1 limit | Pilot does not start without a compliant base case or an approved fallback (B5, B13) | Head of Customer Service with Finance |
| Quality margin thin: 92% against a 90% threshold, on a set that may be tuned to Foundry | Refreshed golden set before the pilot (B1); continuous monitoring (B9) | Product owner |
| Microsoft abuse-monitoring decision pending; prompts flagged by Microsoft may be retained | DPO risk acceptance for Phase 1; exemption or co-signed renewal at the pilot gate (B13) | DPO + Head of Customer Service |
| Partner had accounts before access controls (before 24 Jan); virtual-desktop-only is a rule, not a block | Conditional Access and sign-in look-back (B21); procurement fix (B22); logged as SEC-2027-004 | CISO |
| Second AI engineer not hired; partner extension could run into peak and freeze | Decision by 1 May, hand-over outside peak and freeze (B17) | C&C product lead; Head of Customer Service |
| Portable-runtime exit untested | Exit test (C4) | Platform team |

## Compliance checkpoints
| Checkpoint | Date | Expected compliance level |
|---|---|---|
| Contract signature (written procedure) | 2027-01-29 | Compliant (all A-conditions met; D1 recorded). Achieved. |
| Pilot-gate review | 2027-04-08 | Compliant (pilot-gate B-conditions met, including B5, B20, B21) |
| Before go-live | 2027-06-15 | Conformant |
| Dispensation D1 expiry | 2027-12-31 | Conformant, D1 closed |
| Before Phase 2 build | 2028-01-14 | Conformant (C1–C5) |

## Signatures
| Role | Signed by (role) | Date |
|---|---|---|
| Delivery owner | Head of Customer Service | 2027-01-29 |
| Chair, Architecture Board | Architecture Governance Lead (chair), by written procedure | 2027-01-29 |

# ARB review: GenAI customer service assistant, return checkpoint (Phase G)

- **Date:** 2027-01-21
- **Requested by:** Head of Customer Service ([proposal](../proposals/genai-customer-assistant.md)); [checkpoint submission](../proposals/checkpoints/genai-customer-assistant-2027-01-21.md)
- **Reviewers:** Integration, Security, AI & Innovation, Application, and Technology & Cloud architects
- **Chair:** Architecture Governance Lead
- **Prepared by:** AI architecture team: the reviewing architect agents, with the governance-lead agent drafting the verdict
- **Decided by:** Head of Enterprise Architecture, 2027-01-21 (approved as drafted, before the human decision gates were introduced)
- **Verdict:** **Endorse with conditions.** The board endorses option (b), Kestrel's own assistant on Azure OpenAI, AI Search and Azure AI Foundry in our tenant, and accepts [ADR-0001](../decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md). It does **not sign the Architecture Contract today**: six A-conditions are still open (A2, A3, A4, A6, A8, A10). The chair signs by **written procedure on 29 January 2027** once they are confirmed closed, so the build can still start on 1 February.
- **Back at the ARB:** 2027-04-08 (pilot-gate review before the 10% pilot on live customers starts on 12 April 2027)
- **ADM phase:** Phase G, Implementation Governance (return checkpoint)
- **Compliance level:** Non-conformant as submitted; Conformant with the conditions met

## Summary
**The direction is right and the core risk from December is fixed.** The broad service account is gone: `getOrderStatus` and `getInvoice` are contract-first APIs in API Management that validate the customer's token server-side (A1). Model, index and logs sit in our tenant in the EU Data Zone (A7), and the solution is ours and exportable (A9). The board therefore accepts ADR-0001 and backs option (b).

**It is not yet ready for contract.** Four gaps keep the contract unsigned today:
- **Partner access without assessment (A4).** The implementation partner already has named accounts in our tenant and was never assessed. "Not applicable" is rejected; this is an unassessed supplier with access (P4, NIS2 Art. 21(2)(d)) and makes the initiative *Non-conformant* as submitted.
- **Paperwork that P8 and the DPO require (A2, A3).** No signed AI Act classification or register entry; no evidence logs are pseudonymised; the partner's sub-processor list and 30-day return/deletion clause are missing; no position on Microsoft's abuse-monitoring retention.
- **An options analysis that cannot be audited (A6, A8).** Copilot Studio, half of option (b) as set in December, was dropped without assessment. The TCO has no breakdown, and the €0.22 unit cost implies about 99,000 conversations a month against 24,000 simple contacts.
- **An exit "plan" that is a list of names (A10).** The real exit paths are Foundry orchestration to a portable runtime and partner to Kestrel staff; neither is planned.

All six are small, document-level fixes and can close in a week. The board also grants a **time-limited dispensation** for the new use of Azure AD B2C tokens (SIB: *Retire*), treats the **12 April pilot as go-live for security**, and confirms **Phase 2 (returns) in 2028**, as the roadmap says.

## Status of the original A-conditions
| # | Status | Evidence, or what is missing |
|---|---|---|
| A1 | Met | Contract-first OpenAPI 3.0 APIs in API Management (test); token validated server-side; no service account; signed off by the Integration lead on 14 January. Still to do before the pilot: one least-privilege backend identity per operation, per-customer quotas, production deployment (B12). |
| A2 | Not met (restated) | DPIA and threat model done; DPO advice positive. Missing: a signed AI Act classification rationale and an entry in the AI use-case register (P8: "classified and registered before build"). DPO recommendations become B14. |
| A3 | Not met (restated) | No-training and asset ownership are covered. Missing: evidence that logs are pseudonymised; the partner's sub-processor list and 30-day return/deletion clause; a recorded position on Azure OpenAI abuse-monitoring retention at Microsoft. |
| A4 | Not met (restated) | "Not applicable" rejected. The implementation partner has named accounts in our tenant and was never assessed. Restated as a partner assessment plus access controls. |
| A5 | Met | Business owner (Head of Customer Service) and content owner (Knowledge manager) named; quarterly review of 1,200 articles with an owner per category. |
| A6 | Not met (restated) | Choice of option (b) is sound, but Copilot Studio is not assessed on its own, the TCO is not auditable (volumes, token prices, partner/staff share, Agentforce implementation cost, no test evidence for rejecting the contact-centre bot) and there is no ADR yet. Drafted as [ADR-0004](../decisions/ADR-0004-azure-ai-foundry-for-customer-facing-genai-assistants.md) (Proposed). |
| A7 | Met | Azure OpenAI (EU Data Zone), AI Search and Log Analytics in the Kestrel production subscription with Kestrel-managed keys; orchestration stateless. Gaps (analytics transcript store, data-out features) move to B15. |
| A8 | Not met (restated) | One TCO figure, no breakdown; €0.22 per conversation does not reconcile with volumes; token caps only in test. Budget alerts are live. |
| A9 | Met | Prompts, flows, tools and evaluation sets in Kestrel's Git as code; own front end; second model family tested (works, lower score). |
| A10 | Not met (restated) | Integration part met (all access through our APIs). But the named alternatives are not exits: (c) was rejected in A6 and is up for renewal, (a) moves data outside the target. No steps, cost or duration; the two internal hires are not confirmed. |

## Conditions
Only conditions restated or added at this checkpoint are listed. Unchanged conditions (B3, B5, B6, C1, C2) stay as set in the [December review](2026-12-10-genai-customer-assistant.md). Once the A-conditions are met they form the [Architecture Contract](../contracts/2027-01-21-genai-customer-assistant.md).

### A. Before contract signature (written procedure on 29 January 2027)
| # | Condition | Raised by | Owner | Due |
|---|---|---|---|---|
| A2 | **AI Act record (restated).** A signed classification rationale (limited risk, Art. 50 transparency notice) and an entry in the AI use-case register. | AI | DPO, with the AI architect | 27 Jan 2027 |
| A3 | **Data protection terms (restated).** (1) Evidence that logs are pseudonymised, 90 days, in our tenant. (2) The partner's sub-processor list and a clause to return or delete data, logs and index within 30 days of exit. (3) A recorded position on Azure OpenAI abuse monitoring: modified abuse monitoring applied for, or a signed DPO risk acceptance of Microsoft's retention. | Sec, AI, Tech | Procurement + DPO | 27 Jan 2027 |
| A4 | **Implementation partner assessment and access (restated).** NIS2 supplier assessment of the partner: ISO 27001 or SOC 2, EU-based staff, screening, incident notification within 24 hours, audit rights. Access controls: MFA, Entra PIM just-in-time, no standing production rights, session logs to the SIEM. If the partner contract was signed before this assessment, it is recorded as a P4 breach and remediated by contract addendum. | Sec | CISO | 27 Jan 2027 |
| A6 | **Options analysis completed as ADR-0004 (restated).** Copilot Studio assessed on its own; reasons recorded for rejecting (a), (c), (d) and Copilot Studio for the customer channel; an auditable 5-year TCO (volumes, token prices, partner and staff share, Agentforce implementation cost, test evidence for the contact-centre bot). | App, AI | Application architect | 27 Jan 2027 |
| A8 | **Cost breakdown (restated).** Run cost per component (tokens and throughput, AI Search tier and replicas, Log Analytics, API Management, partner, 2 FTE); cost tags in Azure; unit cost reconciled to forecast volumes; provisioned throughput in or out, with reason. | Tech | FinOps lead | 27 Jan 2027 |
| A10 | **Technical exit plan (restated).** One page, with steps, cost and duration for: model swap within the EU; Foundry orchestration to a portable runtime; index rebuild; partner to Kestrel staff. | Tech, App | Application architect | 27 Jan 2027 |

### B. Before the pilot (12 April 2027) or before go-live (15 June 2027)
| # | Condition | Raised by | Owner | Due |
|---|---|---|---|---|
| B1 | **Evaluation framework (restated: due earlier).** Golden set of at least 300 questions with groundedness and accuracy thresholds, in place before the pilot; continuous monitoring in production. | AI | Product owner | 12 Apr 2027 (before pilot) |
| B2 | **Pen test and red-team test (restated).** Includes broken-object-level-authorisation and cross-customer authorisation tests, run independently of the build team, and prompt-injection tests. Business owner signs the residual-risk acceptance. | Sec, Int | CISO | 12 Apr 2027 (before pilot) |
| B4 | **Human handover (restated: brought forward).** Handover to Service Cloud messaging as a contract-first API or event with a minimal context payload. | Int | Integration lead | 12 Apr 2027 (before pilot) |
| B7 | **Resilience (restated).** SLA ≥99.5%, RTO 4h, RPO 24h. Kill switch and automatic fallback to human handover or static FAQ working before the pilot; AI Search with at least 2 replicas; index rebuild proven within the 4h RTO. | Tech, Sec | Platform team | 12 Apr 2027 (before pilot) |
| B8 | **Capacity and cost control (restated).** Token caps per conversation and per day in production and a cost dashboard before the pilot; load test at Black Friday peak volume before 1 Oct 2027. | Tech | Platform team | 12 Apr 2027 (before pilot); load test 1 Oct 2027 |
| B9 | **Telemetry and model lifecycle (restated: Kestrel-owned).** Telemetry via OpenTelemetry/Application Insights into our monitoring and the SIEM; synthetic checks; incident runbook with a partner RACI. Pinned model versions, monitoring of Azure model retirements, upgrade at least 90 days before retirement, and a B1 regression run before every upgrade. | Tech, AI | Platform team | 15 Jun 2027 (before go-live) |
| B10 | **Portfolio registration (restated).** Capability mapping, owner, TIME: *Invest* for the assistant; *Tolerate* for Foundry-specific orchestration with review in Q1 2028; end-of-life plan. | App | Application architect | 15 Jun 2027 (before go-live) |
| B11 | **One customer chat entry point (restated).** The contact-centre platform's bot is not activated and is out of scope of its Q3 2027 renewal. | App | Head of Customer Service | 1 Apr 2027 (before pilot) |
| B12 | **Least privilege behind API Management.** One read-only backend identity per operation (managed identity, secrets in Key Vault); per-customer quotas in API Management; API specs and policies in the API catalogue; APIs deployed to production. | Int, Sec | Integration lead | 1 Mar 2027 |
| B13 | **Pilot gate.** The 10% pilot on live customers counts as go-live for security and privacy: B1, B2, B3, B4, B7, B8 (caps), B12, B14 and B15 met, confirmed at the board's pilot-gate review. | Sec | Head of Customer Service | 8 Apr 2027 (pilot-gate review) |
| B14 | **DPO recommendations.** Shorter retention of transcripts for analytics; a visible opt-out to a human; PII redaction before logging. | Sec, Data | DPO + Product owner | 12 Apr 2027 (before pilot) |
| B15 | **Data residency enforced.** Azure Policy allows EU Data Zone deployments only; Foundry features that send data out of the tenant disabled; the analytics transcript store named, in our tenant and pseudonymised. | AI, Tech | Platform team + DPO | 12 Apr 2027 (before pilot) |
| B16 | **AI literacy (AI Act Art. 4).** Training for contact-centre staff and the AI overseers before they work with the assistant. | AI | Head of Customer Service | 12 Apr 2027 (before pilot) |
| B17 | **Own the skills and the run.** Two internal AI engineers in post and paired with the partner, with a knowledge-transfer plan, by the pilot. A run-ownership decision before go-live: hand-over to Kestrel by 1 Oct 2027, or the partner extended to 29 Feb 2028, so no hand-over happens during peak or the change freeze. | App, Tech | Customer & Commerce product lead (engineers); Head of Customer Service (run decision) | 12 Apr 2027 (engineers); 15 Jun 2027 (run decision) |
| B18 | **B2C dispensation exit design.** Token validation independent of the login provider; customer number taken from a stable claim; an API regression test ready for the Entra External ID cutover. | Int | Integration lead + Identity programme lead | 12 Apr 2027 |
| B19 | **Standards update (Phase H).** Add Azure AI Foundry (orchestration in Kestrel's tenant, EU Data Zone) to the SIB as *Trial*, to *Standard* after the Phase 1 quality gates (C1). | AI, App | Architecture Governance Lead | 31 Mar 2027 |

### C. Later (Phase 2 and partner exit)
| # | Condition | Raised by | Owner | Due |
|---|---|---|---|---|
| C3 | **Reference architecture for the enterprise AI-assistant capability (restated: pulled forward).** Draft by the pilot; final before the Phase 2 build. This stack (ADR-0004) seeds it. | AI, App | AI architect | 12 Apr 2027 (draft); 30 Nov 2027 (final) |
| C4 | **Exit test (restated).** Once, swap the model family and swap the Foundry orchestration for a portable runtime or stub; rebuild the index in a second EU region. | Tech, App | Platform team | 30 Sep 2027 |
| C5 | **createReturn contract.** Reviewed by the board before the Phase 2 build: behind an API facade that survives SAP RISE and the new OMS, with a ReturnCreated event on Service Bus. | Int | Integration lead | 14 Jan 2028 (before Phase 2 build) |
| C6 | **Partner offboarding.** At partner exit: accounts revoked, secrets rotated, data return or deletion confirmed within 30 days. | Sec | CISO + Platform team | 29 Feb 2028 (or partner exit, if earlier) |
| C7 | **B2C dispensation closed.** The APIs accept Entra External ID tokens and pass the B18 regression test at cutover; the dispensation lapses. | Int | Integration lead + Identity programme lead | 31 Dec 2027 |

## Findings per discipline
### Integration
A1 and A9 met; ADR-0001 proven in practice and should be Accepted. B2C tokens are new use of a *Retire* standard: dispensation needed. Least privilege behind API Management not yet evidenced (B12). Phase 2 timing in the December review and the roadmap disagree. Endorse with the dispensation recorded.

### Security
A1, A2 (DPIA, threat model) and A7 met. A3 and A4 not met; A4 is the most serious finding: a supplier with access to our tenant and no assessment. A 10% pilot on live customers is go-live for security (B13). Do not sign today; partner in non-production with synthetic data until signature. Non-conformant as submitted.

### AI & Innovation
Good substance. A2 not met (classification and register, P8); A6 not met formally (Copilot Studio, no ADR). Proposes ADR-0004 and the Foundry SIB change; restates B9 as model lifecycle; adds data residency enforcement and AI literacy. Compliant as submitted.

### Application
A6 and A10 not met; P2 met only if ADR-0004 records why Copilot Studio, Agentforce and the contact-centre bot cannot meet the need. Key-person risk on two unconfirmed hires. Asks whether the partner contract was signed before A3/A9/A10. Compliant if Foundry counts as part of the standard Azure AI stack.

### Technology & Cloud
A7 and A9 met. A8 not met: no breakdown, unit cost does not reconcile. A10 not met. Partner's 9 months end around November 2027, inside peak and freeze (B17). Compliant as submitted.

## Dissent and trade-offs

The five architects' own reviews, before the chair combined them, are kept as [working papers](working-papers/2027-01-21-genai-checkpoint/README.md).

- **Compliance level as submitted: Compliant (AI, Application, Technology) or Non-conformant (Security, Integration without dispensation).** *Ruling: Non-conformant.* Under TOGAF, *Compliant* means what is implemented is in line, even if not everything is implemented; *Non-conformant* means something implemented is **not** in line. Partner accounts in our tenant without a supplier assessment are already implemented and breach P4. With A4 met and the B2C dispensation recorded, the level becomes Compliant at signature and Conformant with all conditions met.
- **Sign the contract today?** Security, Application and Technology said no; AI said by 31 January. *Ruling:* not today. The chair signs by **written procedure on 29 January 2027** once the CISO confirms A4, the DPO confirms A2 and A3, the Application architect A6 and A10, and the FinOps lead A8 (all due 27 January). **Until signature the partner works only in non-production with synthetic data**, with MFA and no standing rights to the production subscription; build preparation (environments, pipelines, front-end scaffolding) may continue. If an A-condition is not closed by 29 January, the build start moves day for day; if not closed by 12 February 2027, the initiative returns to the board.
- **A10: met (Integration) or not met (Application, Technology).** *Ruling:* not met. The integration layer is portable, but the exit plan as a whole has no steps, cost or duration. One restated A10 merges both architects' asks, including partner-to-staff.
- **Overlapping restatements.** Merged into one condition each: B9 (AI's model lifecycle and Technology's Kestrel-owned telemetry); B15 (AI's Azure Policy and Technology's transcript store; the abuse-monitoring *decision* sits in A3); B17 (Application's internal engineers and Technology's run-ownership plan); C4 (Application's portable runtime and Technology's model swap and index rebuild). The pilot-gate items from Security, AI and Technology are gathered in B13.
- **ADR-0001.** *Ruling: Accepted.* The pattern is built and proven; the SIB and the roadmap already cite it.
- **ADR-0004: Accepted now or Proposed?** *Ruling: Proposed.* A6 is not met, and its missing evidence (Copilot Studio, auditable TCO) belongs in the ADR. The chair accepts it in the same written procedure on 29 January, once A6 closes; if the Copilot Studio assessment changes the outcome, it returns to the board.
- **Foundry outside the SIB: Phase H change or dispensation?** *Ruling:* Phase H change, not a dispensation. Azure OpenAI and AI Search are already *Standard*; Foundry orchestration in the same tenant is a natural extension. The board decides today to list it as *Trial* (B19), *Standard* after the Phase 1 quality gates.
- **Copilot Studio.** *Ruling:* stays *Trial* for internal low-code use; ADR-0004 must show why it does not fit the customer channel (pro-code tools, evaluation as code, own front end), not assume it.
- **Azure AD B2C dispensation.** *Ruling: granted* (see below). Blocking the APIs until Entra External ID is live would stall Phase 1 for an identity change outside the project's control; the design makes the switch a configuration change.
- **Phase 2 timing: Q3–Q4 2027 (December review) or 2028 (roadmap).** *Ruling: 2028, as the roadmap says.* The December ruling is superseded. Writing returns into SAP during peak and the change freeze (1 Nov to 6 Jan), while SAP RISE and the new OMS are in flight, is an avoidable risk. Phase 2 design and the createReturn contract review (C5) happen in 2027; the build starts after the freeze.
- **Go-live date.** *Ruling:* **15 June 2027 holds**, but the 12 April pilot becomes a gate (B13), reviewed on 8 April. If the pilot starts late, go-live moves with it to keep at least 8 weeks of pilot. Go-live later than 1 October 2027 is not allowed (peak preparation and freeze); it would move to after 6 January 2028.
- **Unit cost and run ownership.** The €0.22 figure is not accepted until A8 reconciles it. The partner's term ending in November 2027 is resolved by B17 before go-live, not left to the freeze.

## Principle compliance and dispensations
| Principle | Status |
|---|---|
| P1 Business value first | ✅ Driver clear; business case with sensitivity still due (B5) |
| P2 Reuse before buy before build | ⚠️ Option (b) reuses our Azure platform; Copilot Studio not yet assessed → A6, C3 |
| P3 Data is an owned asset | ⚠️ Owners named (A5); log pseudonymisation and transcript store not evidenced → A3, B14, B15 |
| P4 Secure and private by design | ❌ Partner has named accounts in our tenant without a supplier assessment → A4, B2, B12, B13, C6 |
| P5 Loosely coupled through standard interfaces | ✅ Contract-first APIs through API Management (A1); handover and returns follow the same pattern → B4, C5 |
| P6 Cloud-smart, with an exit | ⚠️ State in our tenant (A7) and exportable (A9); exit plan missing → A10, B17, C4 |
| P7 Standardise the platform | ⚠️ B2C token use under dispensation; Foundry added to the SIB as *Trial* → B19, C7 |
| P8 Responsible AI | ⚠️ Classification not signed or registered; evaluation and literacy pending → A2, B1, B9, B16 |
| P9 Design for operations | ⚠️ No cost breakdown; caps only in test → A8, B7, B8, B9, B17 |
| P10 Decisions are recorded | ⚠️ [ADR-0001](../decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md) Accepted; [ADR-0004](../decisions/ADR-0004-azure-ai-foundry-for-customer-facing-genai-assistants.md) Proposed until A6 closes |

**Dispensation D1 — Azure AD B2C tokens for the assistant's APIs (P7, SIB: Azure AD B2C is *Retire*).**
- **Scope:** `getOrderStatus`, `getInvoice` and the handover API (B4) may validate Azure AD B2C customer tokens. No other new B2C use.
- **Reason:** Entra External ID, the *Standard*, is not live yet; the identity programme runs in 2027.
- **Expiry:** at the Entra External ID cutover, and **at the latest 31 December 2027**. At expiry the APIs are compliant or the initiative returns to the board.
- **Exit plan:** token validation independent of the login provider, customer number from a stable claim, API regression test before cutover (design B18 by 12 April 2027; cutover C7). Owners: Integration lead and Identity programme lead.

## Review coverage
Five disciplines reviewed this checkpoint: Integration, Security, AI & Innovation, Application, and Technology & Cloud. Data protection input came through the DPO advice and the Security review. **Gaps, flagged:** the Business architect did not review; B5 (business case) and B6 (operating model, including the works council advice expected in March 2027) must be covered at the pilot-gate review on 8 April. The Information & Data architect should confirm the transcript store design (B15). The Solution architect joins now that option (b) is chosen, to own the solution design for the pilot gate.

*Assumptions:* the submission quotes the partner contract's terms, so the board assumes it is already signed; the CISO confirms this under A4. Pilot and go-live dates are as submitted.

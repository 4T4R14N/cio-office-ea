# ARB review: GenAI customer service assistant, written procedure (Phase G)

- **Date:** 2027-01-29
- **Requested by:** Head of Customer Service ([proposal](../proposals/genai-customer-assistant.md)); [closure evidence](../proposals/checkpoints/genai-customer-assistant-2027-01-29-closure.md)
- **Reviewers:** Security, AI & Innovation, Application, Technology & Cloud, and Business architects, by written confirmation
- **Chair:** Architecture Governance Lead
- **Prepared by:** AI architecture team: the reviewing architect agents, with the governance-lead agent drafting the verdict
- **Decided by:** Head of Enterprise Architecture, 2027-01-29 (approved as drafted, before the human decision gates were introduced)
- **Verdict:** **Endorse with conditions.** All six open A-conditions (A2, A3, A4, A6, A8, A10) are closed. The chair **signs the [Architecture Contract](../contracts/2027-01-21-genai-customer-assistant.md)** today and **accepts [ADR-0004](../decisions/ADR-0004-azure-ai-foundry-for-customer-facing-genai-assistants.md)** as updated. The build starts on 1 February 2027. Four conditions are restated (B1, B5, B13, B17) and three are added (B20, B21, B22).
- **Back at the ARB:** 2027-04-08 (pilot-gate review before the 10% pilot on live customers starts on 12 April 2027)
- **ADM phase:** Phase G, Implementation Governance (written procedure)
- **Compliance level:** Compliant as submitted; Conformant with the conditions met

## Summary
**The Architecture Contract is signed.** The chair ruled on 21 January that the contract would be signed by written procedure once A2, A3, A4, A6, A8 and A10 were confirmed closed. The [closure evidence](../proposals/checkpoints/genai-customer-assistant-2027-01-29-closure.md) and the written confirmations of five architects close all six. ADR-0004 is accepted with corrected figures, and the trade-off is recorded openly: Copilot Studio is €0.20m cheaper but is rejected on quality, on customer-token passing and on evaluation as code.

Three things stay under watch and become conditions:
- **The business case no longer pays back within 3 years.** With the reconciled €1.72m TCO, payback is 3.4 years at 20% deflection. The pilot does not start without a base case within the P1 limit or an approved fallback (B5).
- **The quality margin is thin.** Foundry scored 92% against a 90% threshold on a golden set that may be tuned to it. B1 must pass on a refreshed set before the pilot.
- **Security residuals from the P4 breach.** The partner contract was signed before the supplier assessment. This is recorded as SEC-2027-004 ("recorded, not excused") and remediated by addendum. Virtual-desktop-only access must be technically enforced, the earlier partner sign-ins reviewed (B21), and the procurement process fixed (B22).

| # | Status | Evidence |
|---|---|---|
| A2 | Met (29 Jan 2027) | Classification rationale *limited risk*, signed by the DPO and the AI architect on 25 Jan; Art. 50 notice in every chat and on hand-over summaries; register entry AI-001 with owner, evaluation set, oversight and review date 15 Jun 2027. Confirmed by the AI architect. |
| A3 | Met (29 Jan 2027) | Logs pseudonymised, 90 days, in our tenant (DPO reviewed a sample on 24 Jan); sub-processor list received and 30-day return/deletion addendum signed on 26 Jan; modified abuse monitoring applied for on 22 Jan, and DPO risk acceptance signed on 25 Jan for Phase 1. Residual: Microsoft's decision is pending, and the DPO advises but does not own the risk (B13). Confirmed by Security. |
| A4 | Met (29 Jan 2027) | NIS2 supplier assessment completed on 26 Jan: acceptable, medium risk. MFA, Entra PIM just-in-time, no standing production rights, sessions to Sentinel since 24 Jan. Contract signed on 8 Jan before the assessment: P4 breach logged as SEC-2027-004 and remediated by the 26 Jan addendum. Residuals in B21 and B22. Confirmed by Security. |
| A6 | Met (29 Jan 2027) | Two-week spike on a 300-question golden set: Foundry 92%, Copilot Studio 85%, contact-centre bot 63%, Agentforce on paper only. Auditable 5-year TCO (Foundry €1.72m). P2 satisfied. ADR-0004 updated and accepted today. Confirmed by AI and Application. |
| A8 | Met (29 Jan 2027), with corrections | Run cost per component (€279k a year), cost tags, budget alerts, provisioned throughput out with reason. The platform unit cost is **€0.165**, not €0.15 (€89k / 540,000 conversations); €0.52 all-in checks. AI Search sizing and the separate partner line are corrected under B20. Confirmed by Technology. |
| A10 | Met (29 Jan 2027) | One-page exit plan with steps, cost and duration for model swap, portable runtime, index rebuild (tested: 3h 10m) and partner to staff. Residuals: portable runtime untested (C4); second engineer not hired (B17). Confirmed by Application and Technology. |

## Conditions
Only conditions restated or added in this written procedure are listed. All other B- and C-conditions stay as set at the [return checkpoint](2027-01-21-genai-customer-assistant-checkpoint.md) and the [December review](2026-12-10-genai-customer-assistant.md), and are part of the signed contract.

### B. Before the pilot (12 April 2027) or before go-live (15 June 2027)
| # | Condition | Raised by | Owner | Due |
|---|---|---|---|---|
| B1 | **Evaluation framework (restated: refreshed golden set).** As on 21 January, and in addition the ≥90% grounded-and-correct threshold must be passed on a **refreshed golden set**: at least 300 questions, with at least a third new questions not seen during the spike or prompt tuning, drawn from real contact data and reviewed by the content owner. The result is shown at the pilot-gate review. | AI, App | Product owner, with the AI architect | 8 Apr 2027 (pilot-gate review) |
| B5 | **Business case at the pilot gate (restated: brought forward).** The rebuilt business case moves to the pilot-gate review, with the €1.72m TCO (as corrected under B20), a 12-month ramp-up and sensitivity at 15%, 20% and 30% deflection, plus the KPI baselines from December. If base-case payback is over 3 years, it includes an approved fallback: (a) a cost lever, (b) a scope change, or (c) a P1 dispensation signed off by the CFO and the investor. Without one, the pilot does not start. At the go-live gate, measured pilot deflection must confirm the case. | Bus | Business owner (Head of Customer Service) with Finance (controller) | 8 Apr 2027 (pilot-gate review); 15 Jun 2027 (pilot deflection confirmed) |
| B13 | **Pilot gate (restated: extended).** As on 21 January (B1, B2, B3, B4, B7, B8 caps, B12, B14, B15 met), and in addition B5, B20 and B21 are met. **Abuse monitoring:** by the gate, either Microsoft has granted modified abuse monitoring, or a renewed risk acceptance is co-signed by the DPO and the Head of Customer Service as risk owner. | Sec, Bus | Head of Customer Service (DPO for the abuse-monitoring item) | 8 Apr 2027 (pilot-gate review) |
| B17 | **Own the skills and the run (restated: fallback costed).** First AI engineer in post on 1 Mar 2027. Second engineer in post by 1 May 2027; if not, the partner extension is decided by then, costed (about €85k) in the TCO (B20, B5), and planned so that no hand-over happens during peak or the change freeze (1 Nov to 6 Jan): hand-over by 1 Oct 2027 or extension to 29 Feb 2028. Run-ownership decision before go-live. Any cost lever under B5 may not cut the two engineer roles without a board decision. | App, Tech | Customer & Commerce product lead (engineers); Head of Customer Service (extension and run decision) | 1 Mar 2027 (first engineer); 1 May 2027 (second engineer or extension); 15 Jun 2027 (run decision) |
| B20 | **Run cost corrected.** (1) Platform unit cost restated as €0.165 per conversation. (2) AI Search sizing confirmed (S1 with 2 replicas looks like about €6k a year, not €18k), and the run-cost table corrected. (3) Partner shown as a separate line, with the €85k extension fallback. (4) Token price stated per model, with the input/output split behind the ~€12 per million tokens. The corrected TCO feeds B5; if it moves by more than 10%, ADR-0004 is updated. | Tech | FinOps lead | 26 Feb 2027 |
| B21 | **Partner access enforced and looked back on.** Virtual-desktop-only access for partner accounts enforced by Entra Conditional Access (compliant-device or virtual-desktop condition), not by rule alone; review of all partner sign-ins and activity from account creation to 24 Jan 2027, with findings reported to the CISO and logged under SEC-2027-004. | Sec | CISO | 12 Feb 2027, and before any production role is activated for the partner |
| B22 | **Procurement fix for SEC-2027-004.** The procurement process blocks signature of any contract that gives a supplier access to Kestrel systems or data before the NIS2 supplier assessment is complete. Evidence: updated procedure and the check in the contract workflow. | Sec | Procurement lead, with the CISO | 31 Mar 2027 |

## Findings per discipline
### Security
A3 and A4 closed. The P4 breach is recorded as SEC-2027-004 and remediated, not excused. Residuals: abuse-monitoring risk must be owned by the business (B13); virtual-desktop-only access must be technically enforced and the period before 24 January reviewed (B21); the process gap sits in Procurement (B22). Sign: yes, with note.

### AI & Innovation
A2 and A6 (quality) closed. The 85% vs 92% gap is about three standard errors on 300 questions. The structural reasons weigh more: Copilot Studio needs a token workaround that weakens ADR-0001, and its evaluation is manual. The margin above 90% is thin and the set may be tuned to Foundry (B1). Accept ADR-0004 with the listed changes. Sign: yes, with note.

### Application
A6 and A10 closed; P2 satisfied: Copilot Studio fails two business-critical needs, and Foundry reuses the *Standard* Azure AI stack. Accept only the updated ADR-0004 text. Residuals: second engineer (B17), quality margin (B1), untested portable-runtime exit (C4). Sign: yes, with note.

### Technology & Cloud
A8 and A10 closed, with notes. Unit cost arithmetic wrong (€0.165, not €0.15); AI Search looks overstated; partner not a separate line; token price without model or split (B20). Extension fallback would run through peak and freeze (B17). Token caps only stated; checked at B7/B8 before the pilot. Sign: yes, with note.

### Business
The reconciled TCO puts payback at 3.4 years at 20% deflection, above the 3-year limit (P1, investor constraint). Sign, with B5 restated and brought forward to the pilot gate.

## Dissent and trade-offs
- **Sign today?** All five reviewers say yes, with notes. *Ruling: signed.* Every note is a follow-up the pilot gate can enforce, not a reason to hold the build.
- **Compliance level: Compliant, or still Non-conformant because of the P4 breach?** *Ruling: Compliant as submitted.* Under TOGAF, *Non-conformant* means something implemented is not in line with the specification. On 21 January the partner had access without assessment: that was Non-conformant. Today the assessment is complete, the security clauses are in the contract by addendum, and MFA, PIM, no standing production rights and SIEM logging are in place. What is implemented is now in line, and other features are not yet built, so the level is *Compliant*. The breach stays on record (SEC-2027-004). The rule that is not yet technically enforced (virtual-desktop-only) and the look-back are B21. If B21 shows misuse, the board reopens the level. *Conformant* with all conditions met.
- **Payback above 3 years: block the contract or gate the pilot?** *Ruling: gate the pilot (B5).* The build up to the pilot is the cheapest way to learn the real deflection rate. Spending on live customers, and the run cost, start at the pilot, so the 8 April gate is where the money question must be answered. P1 is ⚠️, not ❌: no business commitment beyond the build has been implemented against the case.
- **Cut cost through the engineers?** The two engineers are €190k of the €279k run cost, so they are the obvious cost lever under B5. But B17 and P6 depend on them. *Ruling:* a B5 cost lever may not cut the engineer roles without a board decision; look first at AI Search sizing (B20), token caps and scope.
- **Copilot Studio €0.20m cheaper.** *Ruling:* Foundry stands. Quality below the threshold, a token workaround against ADR-0001 and manual evaluation are business-critical failures, not preferences. ADR-0004 records the trade-off and a trigger to reassess at the Q1 2028 review, or earlier when Copilot Studio supports our token pattern.
- **Merged notes.** Technology's unit-cost correction, AI Search sizing, partner line and token price are one condition (B20). The abuse-monitoring residual is folded into the existing pilot gate (B13). The €85k extension risk is in B17, not a new condition.

## Principle compliance and dispensations
| Principle | Status |
|---|---|
| P1 Business value first | ⚠️ Payback 3.4 years at 20% deflection, above the 3-year limit → B5 (pilot gate), B13 |
| P2 Reuse before buy before build | ✅ Copilot Studio, the contact-centre bot and Agentforce assessed; Foundry reuses the *Standard* Azure AI stack ([ADR-0004](../decisions/ADR-0004-azure-ai-foundry-for-customer-facing-genai-assistants.md)) → C3 |
| P3 Data is an owned asset | ⚠️ Logs pseudonymised, 90 days (A3); transcript store and analytics retention still to do → B14, B15 |
| P4 Secure and private by design | ⚠️ Partner assessed and access controlled (A4); breach logged as SEC-2027-004 and remediated; enforcement, look-back and process fix → B21, B22, B13, B2, B12, C6 |
| P5 Loosely coupled through standard interfaces | ✅ Contract-first APIs through API Management (A1); handover and returns follow the same pattern → B4, C5 |
| P6 Cloud-smart, with an exit | ⚠️ Exit plan with steps, cost and duration (A10); portable runtime untested; second engineer not hired → C4, B17 |
| P7 Standardise the platform | ⚠️ B2C token use under dispensation D1; Foundry to the SIB as *Trial* → B19, B18, C7 |
| P8 Responsible AI | ⚠️ Classified and registered (A2); quality margin thin → B1, B9, B16 |
| P9 Design for operations | ⚠️ Cost breakdown in place (A8), figures to correct; caps to prove in production → B20, B7, B8, B9, B17 |
| P10 Decisions are recorded | ✅ [ADR-0001](../decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md) and [ADR-0004](../decisions/ADR-0004-azure-ai-foundry-for-customer-facing-genai-assistants.md) Accepted |

**Dispensation D1 — Azure AD B2C tokens for the assistant's APIs (P7, SIB: *Retire*)** stays in force as granted at the [return checkpoint](2027-01-21-genai-customer-assistant-checkpoint.md): scope `getOrderStatus`, `getInvoice` and the handover API; expiry at the Entra External ID cutover and at the latest 31 December 2027; exit plan B18 and C7. No new dispensations granted.

## Review coverage
Written confirmation from five disciplines: Security (A3, A4), AI & Innovation (A2, A6), Application (A6, A10), Technology & Cloud (A8, A10) and Business (payback). The Business architect gap flagged on 21 January is closed for B5; B6 (operating model, works council advice expected in March 2027) is still to be covered at the pilot-gate review. Not consulted in this procedure, and not needed for the A-conditions: Integration (no integration A-condition open) and Information & Data (the transcript store under B15 is checked at the pilot gate). The Solution architect owns the solution design for the pilot gate.

*Assumptions:* the evidence dates in the closure submission are accurate; the contract addendum of 26 January is signed by both parties; Microsoft's abuse-monitoring decision may not arrive before 8 April, which is why B13 has a co-signed fallback.

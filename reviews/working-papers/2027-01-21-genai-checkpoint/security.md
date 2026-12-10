# Working paper: Security Architect

**Phase G checkpoint, GenAI customer assistant, 21 January 2027.** Raw review by the [`security-architect`](../../../.claude/agents/security-architect.md) agent, unedited apart from this header and the list of files it read. The board's outcome is in the [checkpoint review](../../2027-01-21-genai-customer-assistant-checkpoint.md); see the [overview](README.md) for where the architects disagreed.

Condition numbers here are this architect's proposals. The chair renumbered them in the final review, so a "B12" here is not the B12 in the register.

---

**1. A-conditions**

| # | Verdict | Reasoning |
|---|---|---|
| A1 | **Met** (for build) | The contract-first, customer-scoped APIs are built in test, the B2C token is validated server-side, there is no service account and createReturn is deferred. Gap: the only evidence is the Integration lead's sign-off. There is no independent authorisation test for cross-customer access (BOLA/IDOR). I carry that into B13. |
| A2 | **Met** | The DPIA, the OWASP-LLM threat model with the CISO's team and the limited-risk AI Act classification under Art. 50 are all done. The DPO's three recommendations are still open, so they become B12. Assumption: all three artefacts are filed in the repository. |
| A3 | **Not met** (partly superseded) | Met: no training on our data, the Microsoft DPA, logs in our tenant for 90 days, and asset ownership with a DPA in the partner contract. Missing: (a) evidence that logs are **pseudonymised**; (b) the partner's **sub-processor list** and a **30-day return/deletion clause**; (c) a recorded position on Azure OpenAI abuse-monitoring retention, which Microsoft holds outside our workspace. Either get modified abuse monitoring or have the DPO accept the risk. |
| A4 | **Not met.** "Not applicable" is rejected. | Microsoft is covered by the NIS2 supplier programme. The partner is not. It has named accounts in our tenant, which gives it more privileged reach than the SaaS vendor would have had. P4 and NIS2 Art. 21(2)(d) require a supplier assessment **before contract**. If the partner contract is already signed, that is a P4 breach and must be recorded. **Restate A4:** a partner assessment (ISO 27001/SOC 2, EU-based staff, screening, 24h incident notification, audit rights) plus access controls: MFA, Entra PIM just-in-time access, no standing production rights, and session logging to the SIEM. |
| A7 | **Met** | Everything runs in our tenant in the EU Data Zone with Kestrel-managed keys, and orchestration is stateless. |

**2. ADR-0001: yes, it can move to Accepted.** The decision does not depend on the platform choice and has been shown to work in practice. The standards list (SIB) already cites it. The platform choice needs its own ADR (A6). Optional amendment: "the end user's token is never exposed to the model context."

**3. New or changed conditions**
- **A4 (restated):** as above. Owner: CISO. Due before the contract is signed, and before the partner gets any access to production or personal data.
- **B12, DPO recommendations:** a shorter retention period for pseudonymised analytics transcripts; an opt-out to a human that is always visible; PII detection and redaction of free text before logging. Owner: DPO + Product owner. Due before the pilot.
- **B13, pilot gate:** a 10% pilot on real customers counts as go-live for security. Before **12 April**, the following must be in place: B2 (pen and red-team test, including cross-customer authorisation tests), B3, the B7 kill switch, the production APIs (A1) and the production token caps (A8). Owner: CISO / Platform team.
- **C5, partner offboarding:** revoke the partner's accounts and rotate secrets at the end of the engagement. Owner: Platform team. Due at partner exit (about Q4 2027).

**4. Architecture Contract and compliance level**
- **Do not sign today.** A3 and A4 are open, and the framework (§6) requires all A-conditions to be met before signature. I recommend delegating signature to the chair once the CISO confirms A4 and the DPO confirms the A3 gaps. No new board session is needed for that. If the partner works only in non-production with synthetic data until then, the 1 February start can still hold. The Governance lead should decide this.
- **Compliance as submitted: Non-conformant.** A supplier is in place and holds tenant access without the assessment P4 requires.
- **With the conditions met: Conformant.**

**Verdict: Endorse with conditions** (A3 closed, A4 restated and met, B12–B13 and C5 added).

---

*Read for this review: the [checkpoint submission](../../../proposals/checkpoints/genai-customer-assistant-2027-01-21.md), the [December review](../../2026-12-10-genai-customer-assistant.md) and, depending on the discipline, the [standards](../../../standards/standards-information-base.md), [principles](../../../principles/architecture-principles.md), [framework](../../../framework/tailored-architecture-framework.md), [ADR-0001](../../../decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md), [landscape](../../../landscape/application-landscape.md) and [roadmap](../../../roadmaps/strategic-it-roadmap-2027-2029.md).*

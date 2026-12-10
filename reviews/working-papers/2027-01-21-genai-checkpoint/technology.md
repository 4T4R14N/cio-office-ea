# Working paper: Technology & Cloud Architect

**Phase G checkpoint, GenAI customer assistant, 21 January 2027.** Raw review by the [`technology-architect`](../../../.claude/agents/technology-architect.md) agent, unedited apart from this header and the list of files it read. The board's outcome is in the [checkpoint review](../../2027-01-21-genai-customer-assistant-checkpoint.md); see the [overview](README.md) for where the architects disagreed.

Condition numbers here are this architect's proposals. The chair renumbered them in the final review, so a "B12" here is not the B12 in the register.

---

**1. A-conditions (my discipline)**

| # | Status | Reasoning |
|---|---|---|
| A7 | **Met** (design) | Azure OpenAI (EU Data Zone), AI Search and Log Analytics sit in Kestrel's subscription with Kestrel keys, and orchestration is stateless. This matches the SIB GenAI standard. Two gaps go to B (see below): (a) the store for analytics transcripts (DPO recommendation 1) is not named; (b) Microsoft's abuse-monitoring retention of prompts sits outside our Log Analytics unless we get an exemption. |
| A8 | **Not met** | The submission gives one 5-year figure (€1.31m) with no breakdown by tokens/throughput, AI Search tier and replicas, Log Analytics ingestion, APIM, partner and the 2 FTE. The €0.22 target does not reconcile: about €262k a year all-in implies about 99k conversations a month, against 24k simple contacts. Token caps exist only in test. |
| A10 | **Not met** | There is a paragraph, not a plan. Both named alternatives are weak. Agentforce puts data outside our tenant, which the SIB does not permit. The contact-centre bot was rejected on quality, and its platform is up for renewal in Q3 2027. The real exit events now are Microsoft retiring a model and lock-in to Foundry-specific orchestration. The partner's 6 months of hand-over support is fine. |
| A9 | **Met** | Prompts, flows and tools are kept as code in Git, and the swap to a second model family has been tested. The Application architect has the lead on this one. |
| A3 | **Partly superseded** | There is no vendor contract any more. The 90-day log retention in our tenant is met technically. |

**2. New and changed conditions**

- **A8 (keep as A, due 31 Jan 2027, FinOps lead):** run cost per year by component, cost tags in the landing zone, and a unit cost reconciled to volume assumptions. State whether provisioned throughput (B8) is in the TCO.
- **A10 (keep as A, due 31 Jan 2027, Application architect):** a one-page exit plan: model swap within the EU (another family through Foundry), orchestration in portable code, index rebuilt from source. Give steps, cost and duration.
- **B9 restated (Platform team, before go-live):** Kestrel's own telemetry through OpenTelemetry / App Insights across the front end, orchestration, APIM and AI Search into the SIEM, plus synthetic checks and a Kestrel runbook with a partner RACI. The vendor's 90-day notice becomes **model lifecycle management**: pinned model versions with no auto-upgrade, a planned upgrade at least 90 days before Microsoft retires a model, and a B1 regression gate in the pipeline.
- **B7/B8 brought forward to before the pilot (12 Apr 2027):** kill switch, fallback to human handover, production token caps and the cost dashboard. The pilot is live customer traffic. Also: AI Search with at least 2 replicas, and an index rebuild tested within the 4h RTO.
- **B8 amended (Platform team, before 1 Oct 2027):** load test at **Black Friday peak**. The first peak falls inside the change freeze.
- **New B12 (Head of Customer Service, before go-live):** a run-ownership plan. The partner's 9 months end around November 2027, during the peak and freeze. Either complete the hand-over by 1 Oct or extend the partner to February 2028.
- **New B13 (Platform team, before go-live):** the analytics transcript store is in our tenant, and the decision on the abuse-monitoring exemption is recorded.
- **C4 restated:** swap the model family and the orchestration for a stub once, and rebuild the index in a second EU region.
- **For Integration and Security:** A1 validates Azure AD B2C tokens, and B2C is marked Retire. Plan the token validation for the move to Entra External ID.

**3. Contract and compliance**

**Endorse with conditions. Do not sign on 21 January.** Sign once A8 and A10 are delivered, by chair's confirmation by 31 Jan. That keeps the 1 February build start. Both are 1–2 weeks of desk work.

Compliance level:
- **As submitted: Compliant.** Nothing is implemented against the specification, but cost control, exit and operations are not yet in place.
- **With the remaining conditions met: Conformant.**

**Assumptions:** the partner contract is not yet signed. The TCO excludes provisioned throughput.

---

*Read for this review: the [checkpoint submission](../../../proposals/checkpoints/genai-customer-assistant-2027-01-21.md), the [December review](../../2026-12-10-genai-customer-assistant.md) and, depending on the discipline, the [standards](../../../standards/standards-information-base.md), [principles](../../../principles/architecture-principles.md), [framework](../../../framework/tailored-architecture-framework.md), [ADR-0001](../../../decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md), [landscape](../../../landscape/application-landscape.md) and [roadmap](../../../roadmaps/strategic-it-roadmap-2027-2029.md).*

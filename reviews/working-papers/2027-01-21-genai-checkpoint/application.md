# Working paper: Application Architect

**Phase G checkpoint, GenAI customer assistant, 21 January 2027.** Raw review by the [`application-architect`](../../../.claude/agents/application-architect.md) agent, unedited apart from this header and the list of files it read. The board's outcome is in the [checkpoint review](../../2027-01-21-genai-customer-assistant-checkpoint.md); see the [overview](README.md) for where the architects disagreed.

Condition numbers here are this architect's proposals. The chair renumbered them in the final review, so a "B12" here is not the B12 in the register.

---

**1. A-conditions in my discipline**
- **A6: Not met.** Choosing (b) is defensible, but the condition itself is not satisfied, for three reasons:
  - There is no ADR. The project asks the board to write one, but A6 required the analysis to be recorded as an ADR.
  - Copilot Studio was dropped without a word. It is licensed under E5, Trial in the SIB, and named in A6(b). P2 says every options analysis "starts with reuse of existing platforms and licences".
  - The TCO is not auditable. It does not show volumes, token prices, the size of the partner and staff share in each option, or whether Agentforce's implementation cost is counted. The claim that the CCaaS bot "does not meet quality" has no test evidence behind it.
- **P2 reading of (b):** this is reuse at the platform level (Azure OpenAI, AI Search and APIM are all Standard) plus custom build at the application level. That passes P2 only if the ADR records why Copilot Studio, Agentforce and the CCaaS bot cannot meet the need. Note also that Foundry's orchestration is not in the SIB, so under P7 it needs to be added through Phase H or given a dispensation.
- **A9: Met.** Prompts, flows, tools and evaluation sets are in Kestrel's Git and deployed as code, the front end is Kestrel's code, and a test with a second model family passed. Remaining risk: Foundry-specific orchestration formats.
- **A10: Not met.** There is only a list of names, not a technical plan:
  - Alternative (c) is rejected in the project's own A6, and its platform is up for renewal in Q3 2027.
  - Alternative (a) moves data outside the target architecture.
  - The plan does not cover the two real exits: (i) Foundry orchestration to a portable runtime, and (ii) the partner's work to Kestrel staff, given that the two internal hires are not confirmed. That second gap is the key-person risk P2 cites with KestrelOMS.
- **A4 (for the Security architect):** "Not applicable" is too strong. The partner works in our tenant and has not been assessed.
- **Process:** the partner contract appears to be agreed already, but A3, A9 and A10 were due "before contract". Please confirm whether it has been signed.

**2. ADR-0004: yes.** It should decide:
- Phase 1 runs on Azure OpenAI and AI Search in our tenant, with Foundry orchestration and our own front end.
- Options (a), (c) and (d) are rejected, and Copilot Studio is excluded for the customer channel, each with its reason.
- Foundry orchestration gets SIB status *Trial* until the Phase 1 quality gates are passed.
- This stack is the seed of the enterprise AI-assistant capability (C3), and all later use cases must reuse it.

**3. New or changed conditions**
- **A6/A10 rework** (I own it): the ADR, the Copilot Studio assessment, the TCO assumptions with sensitivity, and an exit plan for both platform and partner. Due **30 Jan 2027**.
- **B10:** register the "Kestrel Customer Assistant" as a custom application. TIME: *Invest* for the capability and the assistant, *Tolerate* for Foundry-specific orchestration with a review in Q1 2028, plus an end-of-life plan. Owner: Application architect. Due **15 Jun 2027**.
- **B11:** one chat entry point, with Service Cloud messaging used only for human handover. The CCaaS native bot is not activated and is left out of the Q3 2027 renewal scope. Owner: business owner. Due **1 Apr 2027**, as input to the renewal.
- **B12 (new):** two internal AI engineers in post and paired with the partner, with a knowledge-transfer plan. Owner: Customer & Commerce product lead. Due **12 Apr 2027**, before the pilot.
- **C4 (reworded):** the exit test swaps Foundry orchestration for a portable runtime. Owner: Platform team. Due before Phase 2.

**4. Contract and compliance level**
- **Do not sign today.** Under the framework (§6), all A-conditions must be met before signature. The board can accept option (b) in principle now, and the chair can sign by written procedure once A6 and A10 are closed (target 30 Jan), which keeps the 1 Feb build start. The Integration and Technology architects should say whether the production parts of A1 and A8 can be re-timed to before the 12 Apr pilot.
- **As submitted: Compliant.** What has been built is in line with the specification, but the ADR, the exit plan and the production controls are still missing. This assumes the board treats Foundry as part of the Standard Azure AI stack. If it does not, the level is Non-conformant until it is added to the SIB.
- **With the remaining conditions met: Conformant.**
- **Verdict: Endorse with conditions.**

**Assumption:** I could not confirm the volumes behind €0.22 per conversation.

---

*Read for this review: the [checkpoint submission](../../../proposals/checkpoints/genai-customer-assistant-2027-01-21.md), the [December review](../../2026-12-10-genai-customer-assistant.md) and, depending on the discipline, the [standards](../../../standards/standards-information-base.md), [principles](../../../principles/architecture-principles.md), [framework](../../../framework/tailored-architecture-framework.md), [ADR-0001](../../../decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md), [landscape](../../../landscape/application-landscape.md) and [roadmap](../../../roadmaps/strategic-it-roadmap-2027-2029.md).*

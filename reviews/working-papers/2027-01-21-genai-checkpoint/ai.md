# Working paper: AI & Innovation Architect

**Phase G checkpoint, GenAI customer assistant, 21 January 2027.** Raw review by the [`ai-architect`](../../../.claude/agents/ai-architect.md) agent, unedited apart from this header and the list of files it read. The board's outcome is in the [checkpoint review](../../2027-01-21-genai-customer-assistant-checkpoint.md); see the [overview](README.md) for where the architects disagreed.

Condition numbers here are this architect's proposals. The chair renumbered them in the final review, so a "B12" here is not the B12 in the register.

---

**1. A-conditions**
- **A2: Not met (small gap, can close by 31 Jan).** The DPIA and threat model are done. "Limited risk + Art. 50 notice" is plausible: the assistant makes no Annex III decisions, does no profiling and plays no part in eligibility or credit decisions. But the submission gives no classification rationale and no entry in the AI use-case register. P8 says every use case is "classified … and registered before build". Missing: a signed classification record with that rationale, plus the register entry.
- **A5: Met.** A business owner and a content owner are named, with a quarterly review and an owner per article category.
- **A6: Not met (formally).** The substance is good: four options compared on 5-year TCO, with Foundry cheapest and the best fit. Two gaps. Copilot Studio, half of option (b), was not assessed on its own. And the condition says "recorded as an ADR", which has not happened yet. The board can close A6 today by accepting ADR-0004.
- **A7: Met by design.** The model (EU Data Zone), AI Search and logs sit in our subscription with our keys, and orchestration is stateless. One caveat: Azure OpenAI abuse monitoring can keep prompts at Microsoft for up to 30 days. That needs confirming against A3 (see B12).
- **A9: Met.** Prompts, flows, tools and evaluation sets are kept as code in Git, and the model is chosen through configuration. A second model family passed the evaluation set at a lower score. That proves a swap is feasible, not that the quality would be equal.
- **A4: Superseded in part.** The SaaS vendor is gone, but the implementation partner has not been assessed. That is Security's call.

**2. ADR-0004: yes.** It should decide:
- Azure AI Foundry in Kestrel's tenant is the platform for pro-code, customer-facing GenAI assistants.
- Copilot Studio stays Trial, for internal low-code assistants only.
- Orchestration is kept as code. The model is reached through an API Management (APIM) AI gateway and can be swapped.
- Only EU Data Zone deployments are allowed, and Foundry features that send data outside the tenant are disabled.

**3. New or changed conditions**
- **B1 (changed): due before the pilot (12 Apr 2027), not at go-live**, because the pilot puts real customers in front of the assistant. Owner: Product owner.
- **B9 (changed):** replace "vendor notice" with pinned model versions, monitoring of Azure's model retirement calendar, and a B1 regression run before every model upgrade. Owner: Platform team. Due: before go-live.
- **B12 (new):** confirm Microsoft's abuse-monitoring retention against A3 (request the exemption, or accept the residual risk through the DPO), and enforce Data-Zone-only deployments by Azure Policy. Owner: Platform team + DPO. Due: 12 Apr 2027.
- **B13 (new):** AI-literacy training (Art. 4) for contact-centre staff and the people overseeing the AI. Owner: Head of Customer Service. Due: 12 Apr 2027.
- **C3 (changed): pull forward.** Phase 1 is where the reusable patterns get built, so a reference architecture draft (APIM AI gateway, shared guardrails, evaluation harness) is due by 12 Apr 2027 and the final version before Phase 2. Owner: AI architect.
- **C5 (new):** Phase H change to the SIB. Add Azure AI Foundry under the "Standard for GenAI" line, with the constraints above. Copilot Studio stays Trial; this project does not use it, so it needs no dispensation. Owner: Governance lead. Due: 31 Mar 2027.

**4. Contract and compliance level**
- **Contract:** do not sign today. Sign once ADR-0004 is accepted (closes A6), the A2 classification record and register entry are in, and Security has ruled on the partner. All of this can be done by 31 Jan, so the 1 Feb build start holds.
- **Compliance level:**
  - As submitted: **Compliant.** Nothing is built against the specification. Some features are not there yet: the ADR, the register entry, production token caps, the evaluation framework and guardrails.
  - With the remaining conditions met: **Conformant**. All relevant features are in place, plus a reusable capability beyond the specification.

**Assumption:** "Azure OpenAI in tenant" in the SIB is taken to cover Foundry as the layer around it. If the board reads it strictly, Foundry needs C5 before build or a short dispensation.

---

*Read for this review: the [checkpoint submission](../../../proposals/checkpoints/genai-customer-assistant-2027-01-21.md), the [December review](../../2026-12-10-genai-customer-assistant.md) and, depending on the discipline, the [standards](../../../standards/standards-information-base.md), [principles](../../../principles/architecture-principles.md), [framework](../../../framework/tailored-architecture-framework.md), [ADR-0001](../../../decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md), [landscape](../../../landscape/application-landscape.md) and [roadmap](../../../roadmaps/strategic-it-roadmap-2027-2029.md).*

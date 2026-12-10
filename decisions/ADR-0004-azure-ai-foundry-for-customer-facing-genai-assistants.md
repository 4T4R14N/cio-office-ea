# ADR-0004: Azure AI Foundry in Kestrel's tenant is the platform for customer-facing GenAI assistants

- **Status:** Accepted
- **Date:** 2027-01-29
- **Architecture domain:** Application, Technology, Data, Security
- **Deciders:** Architecture Review Board (accepted by the chair by [written procedure on 29 January 2027](../reviews/2027-01-29-genai-customer-assistant-written-procedure.md))
- **Decided by:** Head of Enterprise Architecture, 2027-01-29 (approved as drafted, before the human decision gates were introduced)
- **Consulted architects:** AI & Innovation, Application, Technology & Cloud, Integration, Security, Business

## Context
The ARB review of the GenAI customer service assistant ([10 December 2026](../reviews/2026-12-10-genai-customer-assistant.md)) required an options analysis (condition A6) before any contract: (a) Agentforce in Service Cloud, (b) Copilot Studio / Azure AI Foundry in our tenant, (c) the contact-centre platform's bot, (d) the vendor SaaS. The project chose option (b) with Azure AI Foundry ([checkpoint submission](../proposals/checkpoints/genai-customer-assistant-2027-01-21.md)). The [return checkpoint of 21 January 2027](../reviews/2027-01-21-genai-customer-assistant-checkpoint.md) agreed with the direction but found A6 not yet met. The [closure evidence of 29 January 2027](../proposals/checkpoints/genai-customer-assistant-2027-01-29-closure.md) adds a separate assessment of Copilot Studio, test evidence and an auditable 5-year TCO.

Azure OpenAI and Azure AI Search in our tenant are already *Standard* for GenAI in the [Standards Information Base](../standards/standards-information-base.md); Foundry orchestration is not listed. Copilot Studio is *Trial*. Agentforce is not licensed, and the contact-centre platform is up for renewal in Q3 2027. More assistants will follow (roadmap: AI-assisted store staff in 2029), so this choice sets the enterprise pattern.

**Evidence and its limits.** A two-week spike (11–22 January 2027) ran one 300-question golden set, the same knowledge base and the same two APIs on each option that could be built in that time. The threshold is at least 90% grounded and correct answers. Results: Foundry 92%, Copilot Studio 85%, contact-centre bot 63%; Agentforce was assessed on paper only (not licensed) and the vendor SaaS was dropped in December. The 7-point gap between Foundry and Copilot Studio is about three standard errors, so it is real but not large. Foundry's margin above the threshold is only 2 points, and the golden set may be tuned to Foundry. The pilot gate therefore requires a pass on a refreshed set (condition B1). TCO assumptions: 45,000 conversations a month, 7,000 tokens per conversation, list prices of January 2027, partner for 9 months, two internal AI engineers.

## Decision
1. **Customer-facing, pro-code GenAI assistants are built on Azure AI Foundry in Kestrel's Azure tenant**, with Azure OpenAI and Azure AI Search, and Kestrel's own front end in the webshop and app.
2. **Orchestration is code** (prompts, flows, tools, evaluation sets in Kestrel's Git, deployed through pipelines), so it can move to a portable runtime.
3. **The model sits behind an API Management AI gateway** and can be swapped by configuration; versions are pinned and upgraded after a regression run.
4. **EU Data Zone only**, enforced by Azure Policy; Foundry features that send data out of the tenant are disabled.
5. **Core systems are reached only through managed, customer-scoped APIs** ([ADR-0001](ADR-0001-ai-access-to-core-systems-via-managed-apis.md)).
6. **Copilot Studio stays *Trial* for internal, low-code assistants**; it is not used for the customer channel.
7. Foundry orchestration is listed in the SIB as ***Trial***, moving to *Standard* after the Phase 1 quality gates. This stack seeds the reference architecture for the enterprise AI-assistant capability (condition C3).

**Trade-off accepted.** Copilot Studio is **€0.20m cheaper** over 5 years (€1.52m against €1.72m). It is rejected for the customer channel because it fails two business-critical needs: it did not reach the 90% quality threshold (85%), and passing the customer's token needed a workaround that weakens ADR-0001. Its evaluation is also largely manual, while conditions B1 and B9 need evaluation as code.

**Reassessment trigger.** Copilot Studio for the customer channel is reassessed at the Q1 2028 review of Foundry orchestration (*Tolerate*, condition B10), or earlier when Copilot Studio supports our customer-token pattern without a workaround.

## Options considered
5-year TCO as reconciled on 29 January 2027 (one-off plus 5 years of run, including the partner and two internal engineers).

| Option | Pros | Cons |
|---|---|---|
| (a) Agentforce in Service Cloud | Close to agents' case data; strong for agent assist | Assessed on paper only: not licensed; 5-year TCO €1.98m; per-conversation pricing grows with success; customer data partly leaves our Azure tenant; not in the SIB |
| **(b1) Azure AI Foundry in our tenant (chosen)** | 92% grounded and correct in the spike; tool use works, customer-scoped, per ADR-0001; evaluation as code in the pipeline; model, index and logs in our tenant; builds on *Standard* Azure OpenAI and AI Search; reusable for later assistants. 5-year TCO €1.72m | Not the cheapest full-fit option: €0.20m more than Copilot Studio; only 2 points above the quality threshold; Kestrel needs AI engineering skills (partner for 9 months, two internal hires); Foundry-specific features create some lock-in |
| (b2) Copilot Studio (M365 E5, licensed) | Already licensed; fast low-code build; 5-year TCO €1.52m, the lowest of the options that reach useful quality | 85% in the spike, below the 90% threshold; customer-token passing needs a workaround that weakens ADR-0001; evaluation largely manual; web channel billed per message. Fits internal use better |
| (c) Contact-centre platform bot | Lowest cost: 5-year TCO €1.00m | 63% in the spike, rejected on quality; no support for our token pattern without the vendor's professional services; platform up for renewal in Q3 2027 |
| (d) Vendor SaaS (original proposal) | Fast to start | Highest 5-year TCO (€2.10m); vendor lock-in; state outside our tenant; dropped at the December review |

## Consequences
- Kestrel owns and runs the assistant: skills and run ownership become critical (conditions B17, C6); the partner phase must end in a hand-over, not a dependency.
- Kestrel pays about €0.20m more over 5 years than the cheapest option that reaches useful quality, in return for quality, clean customer-token passing and evaluation as code.
- The quality margin is thin: the pilot does not start unless B1 passes on a refreshed golden set.
- Later assistants reuse the platform, gateway, guardrails, evaluation harness and APIs instead of buying new silos (C3).
- Foundry-specific orchestration is classified *Tolerate* with a review in Q1 2028; the exit test (C4) proves it can be replaced. Copilot Studio is reassessed at the same review.
- The contact-centre bot is not activated and is out of scope of the Q3 2027 renewal (B11).
- Follow-up: SIB change for Foundry (B19); Azure Policy for EU Data Zone (B15); model lifecycle management (B9); run cost corrections (B20). If the corrected TCO moves by more than 10%, this ADR is updated.

## Principles
Assessed against the [architecture principles](../principles/architecture-principles.md).
Supports P2 (reuses the *Standard* Azure AI stack and our APIs; Copilot Studio, the contact-centre bot and Agentforce assessed and rejected for the customer channel on recorded grounds), P3 and P4 (state and keys in our tenant), P5 (access only through API Management, per ADR-0001), P6 (orchestration as code, swappable model, exit test), P7 (one platform for customer-facing assistants, SIB updated), P8 (evaluation and model lifecycle as code) and P10. Tension with P1: not the lowest-cost option, and payback is tested at the pilot gate (B5). Risk to P9 (operations skills) is mitigated by B9 and B17.

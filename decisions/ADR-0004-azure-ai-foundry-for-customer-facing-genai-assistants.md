# ADR-0004: Azure AI Foundry in Kestrel's tenant is the platform for customer-facing GenAI assistants

- **Status:** Proposed
- **Date:** 2027-01-21
- **Architecture domain:** Application, Technology, Data, Security
- **Deciders:** Architecture Review Board
- **Consulted architects:** AI & Innovation, Application, Technology & Cloud, Integration, Security

## Context
The ARB review of the GenAI customer service assistant ([10 December 2026](../reviews/2026-12-10-genai-customer-assistant.md)) required an options analysis (condition A6) before any contract: (a) Agentforce in Service Cloud, (b) Copilot Studio / Azure AI Foundry in our tenant, (c) the contact-centre platform's bot, (d) the vendor SaaS. The project chose option (b) with Azure AI Foundry ([checkpoint submission](../proposals/checkpoints/genai-customer-assistant-2027-01-21.md)). The [return checkpoint of 21 January 2027](../reviews/2027-01-21-genai-customer-assistant-checkpoint.md) agreed with the direction but found A6 not yet met: Copilot Studio was not assessed on its own and the TCO cannot be audited.

Azure OpenAI and Azure AI Search in our tenant are already *Standard* for GenAI in the [Standards Information Base](../standards/standards-information-base.md); Foundry orchestration is not listed. Copilot Studio is *Trial*. Agentforce is not licensed, and the contact-centre platform is up for renewal in Q3 2027. More assistants will follow (roadmap: AI-assisted store staff in 2029), so this choice sets the enterprise pattern.

## Decision
1. **Customer-facing, pro-code GenAI assistants are built on Azure AI Foundry in Kestrel's Azure tenant**, with Azure OpenAI and Azure AI Search, and Kestrel's own front end in the webshop and app.
2. **Orchestration is code** (prompts, flows, tools, evaluation sets in Kestrel's Git, deployed through pipelines), so it can move to a portable runtime.
3. **The model sits behind an API Management AI gateway** and can be swapped by configuration; versions are pinned and upgraded after a regression run.
4. **EU Data Zone only**, enforced by Azure Policy; Foundry features that send data out of the tenant are disabled.
5. **Core systems are reached only through managed, customer-scoped APIs** ([ADR-0001](ADR-0001-ai-access-to-core-systems-via-managed-apis.md)).
6. **Copilot Studio stays *Trial* for internal, low-code assistants**; it is not used for the customer channel.
7. Foundry orchestration is listed in the SIB as ***Trial***, moving to *Standard* after the Phase 1 quality gates. This stack seeds the reference architecture for the enterprise AI-assistant capability (condition C3).

**Open before acceptance (condition A6, due 27 January 2027):** add the separate assessment of Copilot Studio, the test evidence for rejecting the contact-centre bot, and the auditable 5-year TCO (volumes, token prices, partner and staff share, Agentforce implementation cost). The chair accepts this ADR by written procedure on 29 January 2027 if that evidence confirms the decision; otherwise it returns to the board.

## Options considered
| Option | Pros | Cons |
|---|---|---|
| (a) Agentforce in Service Cloud | Close to agents' case data; strong for agent assist | Not licensed; per-conversation pricing grows with success; customer data partly leaves our Azure tenant; not in the SIB |
| **(b1) Azure AI Foundry in our tenant (chosen)** | Model, index and logs in our tenant; builds on *Standard* Azure OpenAI and AI Search; orchestration as code; reusable for later assistants; lowest TCO of the full-fit options (€1.31m, to be verified) | Kestrel needs AI engineering skills (partner for 9 months, two internal hires); Foundry-specific features create some lock-in |
| (b2) Copilot Studio (M365 E5, licensed) | Already licensed; fast low-code build | Assessment to be added under A6. Expected: weaker for pro-code tool use, evaluation as code and an embedded customer front end; fits internal use better |
| (c) Contact-centre platform bot | Lowest cost (€0.74m) | Limited RAG and tool use; quality too low for order and invoice questions (test evidence to be added); platform up for renewal in Q3 2027 |
| (d) Vendor SaaS (original proposal) | Fast to start | Highest TCO once the conditions are priced in (€1.62m); vendor lock-in; state outside our tenant |

## Consequences
- Kestrel owns and runs the assistant: skills and run ownership become critical (conditions B17, C6); the partner phase must end in a hand-over, not a dependency.
- Later assistants reuse the platform, gateway, guardrails, evaluation harness and APIs instead of buying new silos (C3).
- Foundry-specific orchestration is classified *Tolerate* with a review in Q1 2028; the exit test (C4) proves it can be replaced.
- The contact-centre bot is not activated and is out of scope of the Q3 2027 renewal (B11).
- Follow-up: SIB change for Foundry (B19); Azure Policy for EU Data Zone (B15); model lifecycle management (B9).

## Principles
Assessed against the [architecture principles](../principles/architecture-principles.md).
Supports P2 (reuses the *Standard* Azure AI stack and our APIs; Copilot Studio assessment pending), P3 and P4 (state and keys in our tenant), P5 (access only through API Management, per ADR-0001), P6 (orchestration as code, swappable model, exit test), P7 (one platform for customer-facing assistants, SIB updated), P8 (evaluation and model lifecycle as code) and P10. Risk to P9 (operations skills) is mitigated by B9 and B17.

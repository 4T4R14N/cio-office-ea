# Advice: can we use a public LLM for product descriptions?

- **Date:** 2027-02-08
- **For:** CIO
- **Question from:** e-commerce team, through the CIO
- **Prepared by:** Claude as Chief Enterprise Architect, combining the [AI](inputs/2027-02-08-public-llm-product-descriptions/ai.md), [Security](inputs/2027-02-08-public-llm-product-descriptions/security.md), [Information & Data](inputs/2027-02-08-public-llm-product-descriptions/data.md) and [Business](inputs/2027-02-08-public-llm-product-descriptions/business.md) architects' input
- **Type:** advice. No decision is taken here; the decisions it needs are listed at the end with who takes them.

## Short answer

**Yes to AI-written product descriptions. No to the free consumer chatbot.** All four architects agree. Use the AI service Kestrel already runs in its own Azure tenant, feed it only the product facts from the product information system (PIM), and let editors approve every text before it goes live. Start with a six-week pilot of 500 kitchenware products in Dutch, French and German.

The copywriters who tried a free chatbot at home should stop now and move to the approved route. That is a change of tool, not an incident: no customer data was involved.

## Why this is a yes when DraftWise was a no

Four days ago the board refused [DraftWise](../reviews/2027-02-04-ai-email-drafting-tool.md), a public AI tool for customer e-mails. The architects compared the two cases directly:

| | DraftWise (refused) | Product descriptions (this advice) |
|---|---|---|
| Data sent to the AI | Customer e-mails with names, addresses, health and payment details | Product attributes and supplier texts; no personal data |
| Main risk | Privacy breach; a 72-hour notification decision | Wrong or misleading claims on public product pages |
| Can design fix it? | Not with that tool: US hosting, training on our data, no single sign-on | Yes: our own tenant, facts only from the PIM, an automatic fact check, editor approval |
| What is the same | Staff on a free consumer tool, personal accounts, no contract, not in the AI register | Same, so the same stop-and-switch applies |

The lesson for the acceptable-use policy (DraftWise condition A6): **staff may use approved tools, whatever the data, and may not use unapproved tools, whatever the data.** A rule based on "is this personal data?" asks staff to make a call they cannot reliably make.

## What "public LLM" should mean here

- **Yes:** a leading commercial model used under enterprise terms, in Kestrel's tenant, with processing in the EU and no training on our data. Concretely: Azure OpenAI in our tenant, already *Standard* in the [standards list](../standards/standards-information-base.md).
- **No:** free or personal accounts, or a vendor feature that sends unreleased product data outside our tenant. The standards list marks the latter *Not permitted*.

## How it should work

1. **The PIM is the source of facts.** A batch job reads released product attributes from the PIM through API Management and generates the three languages from the same attributes, not by translating one text into the next. That keeps dimensions and materials consistent across languages.
2. **An automatic check** compares every number and material in each text with the attributes. Texts that fail go back, not to an editor.
3. **Drafts go back into the PIM**, marked as AI-generated with the attribute version they came from, and are approved in the PIM's own workflow. Generated text never feeds back into attribute fields; the webshop is never the master. If an attribute changes, the text is flagged for regeneration.
4. **Editors approve every text in the pilot.** At scale: every text in safety-relevant categories (kitchenware, children's items), samples for the rest.
5. **A list of claims the model must never make**: generic green claims such as "eco-friendly", unsupported safety claims such as "food-safe" or "fire-retardant", and anything about materials not in the attributes.

## Risks

| Risk | Why it matters | What controls it |
|---|---|---|
| Invented specifications ("solid oak", "dishwasher-safe") | Returns, product-safety and consumer-law exposure | Facts only from the PIM; the automatic check; editor approval |
| Misleading green claims | EU consumer rules restrict generic environmental claims (Legal to confirm) | The never-say list; Legal reviews it |
| Weak product data in, confident wrong text out | The PIM capability is rated as needing improvement | Start with the category with the cleanest attributes; measure attribute quality first |
| Supplier texts reused or rewritten | Their contracts may not allow it | Procurement checks the main supplier contracts before the pilot |
| Editor checks turn into rubber-stamping at 120,000 texts | The control quietly stops working | Risk-based review, sampling rules, error rate tracked |
| Confidential data in prompts (unreleased ranges, purchase prices) | Commercially sensitive until launch | Only released attributes go in; prices and contract terms are stripped first |

Under the EU AI Act this is minimal risk: register the use case and train the people who use it (AI literacy). The AI architect assumes no transparency label is legally required for product texts that an editor reviews; Kestrel may still choose to keep one internally.

## Where the architects differed, and what I advise

| Question | Views | Advice |
|---|---|---|
| **Which tool for the pilot?** | AI and Data: a batch job on Azure OpenAI. Security: also allows Microsoft 365 Copilot Chat for one-off drafting. Data: Copilot Studio would do for a small trial. | **Batch on Azure OpenAI for the pilot**, because the point of the pilot is to prove the PIM-to-text pipeline and the fact check, which a chat window cannot do. One-off use of Copilot Chat with released data can follow once the acceptable-use policy lists it. |
| **How big and how long?** | AI: 500 products, 6 weeks. Business: one category of about 2,000, 10–12 weeks. Data: the 2,000 best sellers with clean attributes. | **500 kitchenware products in 6 weeks, then 2,000.** Kitchenware has the most safety-relevant claims, so it tests the hardest part first. |
| **Clean the data first, or go fast?** | Data: measure attribute quality first. Business: speed matters for the online-share target. | Both: measure attribute quality in weeks 1–2 of the pilot, and pick the category for scale-up by data quality. |
| **The PIM vendor's own AI feature** | Business and AI: the reuse-first option ([P2](../principles/architecture-principles.md#p2-reuse-before-buy-before-build)), not yet assessed. | Assess it in the pilot, alongside the batch job. It qualifies only if it processes in our tenant or meets the DraftWise supplier criteria (A12). |

## Business case, roughly

Kestrel sells 38% online and aims for 50% by 2029. Better texts, especially in French and German, help findability, conversion and fewer "not as described" returns. New ranges could go live in three languages in days. Model costs are small (a few thousand euros for 120,000 texts, an AI architect assumption); the real cost is editor time. The pilot must show, against a control group: conversion at least level, editor time per text at least halved, and no factual errors on dimensions, materials or safety. Check against the three-year payback rule before scaling.

## Decisions needed

| Decision | Who decides | When |
|---|---|---|
| Stop personal-account use and move copywriters to the approved route | E-commerce lead, with the CISO | Now |
| Sponsor and fund the 6-week pilot; name the owner of published texts | CIO with the e-commerce lead and Product & Assortment | Next steering meeting |
| Extend ADR-0004 to batch content generation, together with the agent-assist decision record already owed by DraftWise (condition A9) | Architecture Review Board; the Head of Enterprise Architecture decides | 18 March 2027 |
| Inform the works council that copywriters' work changes; no use of the tool to measure individuals | HR director with the e-commerce lead | Before the pilot |
| Check supplier contracts for reuse of their texts | Procurement, with Legal | Before the pilot |

Principles: [P1](../principles/architecture-principles.md#p1-business-value-first), [P2](../principles/architecture-principles.md#p2-reuse-before-buy-before-build), [P3](../principles/architecture-principles.md#p3-data-is-an-owned-asset), [P4](../principles/architecture-principles.md#p4-secure-and-private-by-design), [P7](../principles/architecture-principles.md#p7-standardise-the-platform), [P8](../principles/architecture-principles.md#p8-responsible-ai).

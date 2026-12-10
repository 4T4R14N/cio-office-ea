# Input: Information & Data Architect

**CIO question of 8 February 2027: can we use a public LLM for product descriptions?** Raw input from the [`data-architect`](../../../.claude/agents/data-architect.md) agent, unedited apart from this header and the list of files it read. The combined advice is [here](../../2027-02-08-public-llm-product-descriptions.md).

---

**Short answer: yes, with conditions. But not with the free consumer chatbot, and not by copy-paste.** Product descriptions are a low-risk, high-value use of generative AI. What we need to control is the product data itself.

**Reasons**
- No personal data is involved, so this is not like DraftWise (the AI e-mail tool the ARB rejected on 4 Feb 2027). It is still Kestrel business data, though: unreleased ranges, supplier terms and supplier texts. The Standards Information Base marks "vendor-hosted models with Kestrel data outside Kestrel's tenant" as *Not permitted* (ADR-0001). A free consumer chatbot is exactly that, and its terms probably let the vendor train on what we paste in. Our standard route is Azure OpenAI in our own tenant (EU Data Zone), which is equally good at Dutch, French and German.
- P3, "Data is an owned asset": the PIM (Product Information Management system) is the single source of truth for product data. The capability is rated orange today. Generating 40,000 descriptions ×3 languages without fixing that would just multiply the data we already have.

**Risks**
1. **Errors get amplified.** The model writes fluent text even from wrong attributes, and it can invent new ones ("solid oak", "dishwasher-safe"). Editors catch tone, not a wrong dimension. Wrong specifications lead to returns and consumer-law exposure.
2. **Generated text treated as master data.** If AI text is stored as the "truth" or used to fill attribute fields, the master data gets polluted. The rule: attributes are the input and stay supplier- or Kestrel-owned. Descriptions are a derived output, labelled as generated, and never feed attributes back.
3. **Rights to supplier content.** Supplier texts may be copyrighted or licensed only for limited use. Rewording them does not remove that question. Contracts must allow it (assumption: most do not say).
4. **Three languages drifting apart.** If each language is generated separately, specifications can diverge. Generate from the same structured attributes and check the numbers automatically in every language, rather than translating one text into the next.
5. **Ownership.** Nobody has been named as owner yet. Product & Assortment owns the PIM. E-commerce owns the copy.

**How it should fit the product information flow**
Supplier data goes into the PIM, where attributes are validated and the data owner signs them off. A batch job reads the attributes from the PIM through a managed API and generates the descriptions in our tenant. The drafts go back into PIM description fields with a status of draft/AI-generated and a record of the source attribute version. An editor approves them in the PIM workflow, and the PIM then publishes to Commerce Cloud as it does today. Nobody pastes text into a chat window, and the webshop is never the master. If an attribute changes, the description is flagged for regeneration.

**Where others may differ**
- **AI architect:** may prefer a quick pilot on Copilot Studio (*Trial*) or M365 Copilot. That is fine for a 200-product trial, but at scale it should run as a pipeline. They will also want a risk classification under the EU AI Act (assumption: minimal risk, with a label saying the text is AI-generated).
- **Security:** will treat the home use by copywriters as shadow AI under condition A6 of the DraftWise review (shadow-AI discovery and an acceptable-use policy), even without personal data.
- **Business:** will push for speed and volume. I would phase it: start with the top-selling 2,000 products and those with the cleanest attributes.

**Assumptions:** the PIM can hold descriptions per language with status and version fields. PIM data quality is unmeasured, so a quality baseline is needed first. Supplier contracts are silent on reuse of their texts.

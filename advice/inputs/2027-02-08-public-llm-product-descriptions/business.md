# Input: Business Architect

**CIO question of 8 February 2027: can we use a public LLM for product descriptions?** Raw input from the [`business-architect`](../../../.claude/agents/business-architect.md) agent, unedited apart from this header and the list of files it read. The combined advice is [here](../../2027-02-08-public-llm-product-descriptions.md).

---

**Short answer: yes, if.** Yes to generative AI (GenAI) for product texts. No to the free consumer chatbot used at home. The text has to be produced in a tool Kestrel approves, it has to be written back into product information management (PIM), and it has to go through a real editorial process. The need is solid. The way it is being done now is not.

**Business value**
- **Online share (38% to 50% by 2029):** product pages are the shop window online. Thin or supplier-only texts, especially in French and German, hold back findability and conversion. *Assumption: many of the 40,000 products have weak or untranslated text today. We need to measure this first.*
- **Conversion and returns:** clear dimensions, materials and care instructions mean fewer "not as described" returns and fewer contact-centre questions. That helps CSAT (customer satisfaction) and supports Strategy 1.
- **Time to market for new ranges:** a new range could go live in three languages in days, not weeks.
- **Copywriter capacity:** 40,000 products in 3 languages is about 120,000 texts. Copywriters move from writing first drafts to editing and setting the brand voice.
- It strengthens product information management, which is rated 🟠 (needs improvement) on the capability map. It is a low-risk, back-office use that fits Strategy 5.

**First step and success measure**
- Run a 10–12 week pilot on one category (*assumption: kitchenware, about 2,000 products*) in all three languages, using an approved tool.
- Take a baseline before starting: text coverage per language, conversion, return reasons, and copywriter hours per text.
- Success means:
  - higher conversion on pilot pages than on a control group
  - at least 50% less editor time per text
  - zero factual errors on dimensions, materials or safety
  - a new range live in all three languages within X days (target to be set)
- Check the result against the investor's 3-year payback rule before scaling up.

**Operating-model questions**
- **Who owns the text?** The e-commerce or content lead is accountable, and PIM is the single source. Generated text must not live in spreadsheets.
- **Editorial process:** at 120,000 texts, "an editor checks it" quietly turns into rubber-stamping. We need sampling rules, mandatory fact checks against product attributes, and native-language editors (Belgian French is not French French).
- **Brand voice:** one style guide per language, built into the prompts.
- **Claims:** be careful with sustainability and "circular" wording. Misleading green claims are a consumer-law risk. *Assumption: Legal should confirm this.*
- **Works council (OR):** copywriters' jobs change. Inform the works council early and agree that freed capacity is redeployed, not cut. Do not use the tool to measure individual copywriters' output.
- **Supplier texts:** check that supplier contracts allow us to reuse and rewrite their texts.

**Where colleagues may see it differently**
- **Security:** will see the home use as shadow AI, the same pattern as the DraftWise review (its conditions A6 and C1). Supplier data is not harmless either: unreleased ranges and costs are confidential. Expect an instruction to stop the home use now.
- **AI:** probably minimal risk under the EU AI Act. Still, expect a register entry, an evaluation set and AI-literacy training. The AI architect will likely point to Azure OpenAI in our own tenant (ADR-0004) or Microsoft 365 Copilot rather than a "public LLM".
- **Data:** will say the real limit is the quality of the product data. Missing or wrong attributes produce confident, wrong texts. PIM data ownership must be clear before scaling.
- **Application (not consulted):** the PIM vendor may already offer GenAI text generation. Under P2 (reuse before buy before build), that should be the first option to check.

**Main risk:** scaling to 120,000 texts before the editorial process is proven. One wrong dimension or safety statement multiplied across a whole range costs more than the copywriters it saves.

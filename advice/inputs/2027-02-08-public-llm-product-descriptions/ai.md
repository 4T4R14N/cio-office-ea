# Input: AI & Innovation Architect

**CIO question of 8 February 2027: can we use a public LLM for product descriptions?** Raw input from the [`ai-architect`](../../../.claude/agents/ai-architect.md) agent, unedited apart from this header and the list of files it read. The combined advice is [here](../../2027-02-08-public-llm-product-descriptions.md).

---

**Short answer: yes, with conditions.** The use case is sound and low risk. The free consumer chatbot is not the way to do it.

**Same as DraftWise (ARB, 4 February 2027)**
- Staff are using a free consumer tool with no contract. Its terms probably allow the vendor to train on what is pasted in.
- The use case has no AI Act register entry, which principle P8 requires.
- Supplier texts and product data that is not yet published are Kestrel's confidential data. Sending them to a model outside our tenant breaks the Standards Information Base (SIB) entry "vendor-hosted models with Kestrel data outside Kestrel's tenant: Not permitted". Supplier contracts may also forbid it.

**Different from DraftWise**
- No personal data is involved, so there is no GDPR breach question.
- The use is experimental, done at home, and nothing has been published yet. *Assumption: no AI-written text is live on the webshop today.*
- The risk moves from privacy to the **accuracy of public claims**. That makes this fixable by design, not a refusal.

**What "public LLM" should mean here**
- **Should mean:** a commercial frontier model used under enterprise terms. Concretely, Azure OpenAI in our tenant with EU Data Zone, which is already *Standard*.
- **Should not mean:** personal or free accounts, or vendor AI features that send our data outside the tenant.

**Risks**
- **Made-up specifications.** The model may invent dimensions, "solid oak", "dishwasher-safe" or "food-safe". That creates product-safety exposure under the EU General Product Safety Regulation (GPSR) and claims that are misleading under consumer law.
- **Green claims.** Generic environmental claims ("eco-friendly", "sustainable") are banned under the EU directive on empowering consumers for the green transition (in force since September 2026). The tool needs a list of claims it must never make.
- **Copyright.** Rewriting supplier texts needs a licence to adapt them. Purely AI-written text may have weak copyright protection of its own.
- **EU AI Act.** Minimal risk. The transparency duty for AI-generated text (Art. 50(4)) applies to text on matters of public interest, so it does not bite here, especially with an editor's review. Still: register the use case, and train staff in AI literacy (Art. 4).
- **Brand voice and drift across 120,000 texts.** We need a style guide built into the prompt, and quality sampling.

**Recommended route**
1. **Now:** copywriters stop pasting supplier texts into personal accounts. This sits under the acceptable-use policy from the DraftWise ruling (condition A6).
2. **Pilot, about 6 weeks:** 500 products in one category, in Dutch, French and German, as batch jobs on Azure OpenAI in our tenant.
   - The **only facts** the model gets are structured attributes from the Product Information Management system (PIM).
   - An automated check compares every number and material in the text against those attributes.
   - An editor approves every text before publication.
   - Measures: factual error rate (target below 1%, *assumption*), how much editors change, time per product, and later conversion and search traffic.
3. **Scale:** run the batch through API Management between the PIM and Azure OpenAI. Store an "AI-generated, reviewed by" field in the PIM. Editors then review by risk: every text for safety-relevant categories (kitchenware, children's items), samples for the rest.
4. **Cost** *(assumption: about 120,000 texts at roughly 2,000 tokens each)*: a few thousand euros in model costs. The real cost is editors' time.
5. **Decision record:** ADR-0004 covers customer-facing assistants only. Record "batch content generation" as an extension, together with the internal agent-assist decision record due from DraftWise (condition A9).

**Where colleagues may see it differently**
- **Application (and Business, on speed):** the PIM vendor's built-in AI features would be the natural "reuse first" option. If that model runs outside our tenant, it conflicts with the SIB rule.
- **Security:** probably keeps a strict tenant-only line, even for product data that is not personal.
- **Data:** PIM data quality is rated "needs improvement". Weak attributes produce weak or wrong texts, and the PIM data owner must sign off on the facts used. Data may want attribute clean-up first.
- **Business:** the copywriter role changes, and the benefit case needs a baseline.

**Open questions**
- Do supplier contracts allow us to adapt their texts?
- Who is legally accountable for published claims: the e-commerce team or Product & Assortment?

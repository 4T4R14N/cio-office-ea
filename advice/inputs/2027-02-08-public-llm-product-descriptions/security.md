# Input: Security Architect

**CIO question of 8 February 2027: can we use a public LLM for product descriptions?** Raw input from the [`security-architect`](../../../.claude/agents/security-architect.md) agent, unedited apart from this header and the list of files it read. The combined advice is [here](../../2027-02-08-public-llm-product-descriptions.md).

---

**Short answer: yes, if.** Yes to generative AI (GenAI) for product copy. No to the free consumer chatbot the copywriters used at home. Product data is a low-risk use case. The risk comes from the channel (personal accounts, consumer terms), not from the task.

**Same as DraftWise (ARB, 4 Feb 2027):** staff are already using a consumer tool on personal accounts, outside single sign-on, with no supplier assessment, and the free terms probably allow the vendor to train on what they paste. That is the shadow-AI pattern that condition A6 (acceptable-use policy and discovery) targets. **Different:** no personal data, so no GDPR breach, no 72-hour clock and no Data Protection Impact Assessment (DPIA). Most of the content is public once it is published, and an editor checks every text.

**Risks (proportionate)**
- **Confidential business data.** Supplier texts and data sheets can carry contract terms, purchase prices, margins or exclusivity clauses. Unreleased products, launch dates and planned retail prices are commercially sensitive until launch. *Assumption:* Kestrel classifies these as Confidential. Published attributes are Public.
- **Accounts.** Personal or free accounts mean no single sign-on, no multi-factor authentication (MFA), no offboarding and no audit trail. The vendor's terms also decide who owns the output.
- **Prompt injection through supplier texts.** Supplier content is untrusted input. Hidden instructions or plain errors can produce false claims (safety, materials, "fire-retardant"), and those carry consumer-law and product-liability exposure. The editor's check is the control, so it must be a real check, not a rubber stamp.
- **Precedent.** If this is waved through, the A6 policy becomes "consumer tools are fine without personal data". Staff cannot reliably tell where that line is. The policy should allow approved tools, not data types in unapproved tools.

**Controls needed**
1. Use an approved, enterprise-licensed tool with Entra ID sign-on, MFA, EU processing, no training on Kestrel data by contract, and logging. Preferred: Azure OpenAI in our tenant (*Standard*, ADR-0004 platform), or Microsoft 365 Copilot Chat (in pilot) for ad-hoc use. For 40,000 products, a batch job that reads from the product information system (PIM) beats manual pasting (P2 reuse, P4 secure by design).
2. Apply the A12 supplier criteria to any other tool.
3. Feed only released, public attributes. Strip prices and contract terms from supplier texts first.
4. Editor sign-off with a check on safety and material claims. Record which texts were AI-generated.
5. Copywriters stop using personal accounts now and move to the approved route. This is a containment step and needs no incident handling.
6. Write this case into the A6 policy as a worked example, and list the approved tool in the C1 catalogue.

**Where others may differ**
- **Business** will want speed and may see the consumer tool as "good enough" for public text. My answer is that the enterprise route is already licensed, so it should not slow them down.
- **AI** owns AI Act transparency questions and the model and evaluation choice. I expect minimal risk.
- **Data** should confirm who owns product data and how supplier data is classified. Supplier contracts may forbid passing their texts to third parties, so Procurement or Legal should check that.

**Assumptions:** no personal data in the supplier texts; there is a classification scheme; the PIM can export released attributes.

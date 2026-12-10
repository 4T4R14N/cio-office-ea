# Working paper: Information & Data Architect

**ARB of 4 February 2027, AI e-mail drafting tool ("DraftWise").** Raw review by the [`data-architect`](../../../.claude/agents/data-architect.md) agent, unedited apart from this header and the list of files it read. The board's outcome is in the [review](../../2027-02-04-ai-email-drafting-tool.md); the [overview](README.md) shows where the architects differed.

Condition numbers here are this architect's own. The board renumbered them, so an "A1" here is not the A1 in the register.

---

**Assessment**
- **The serious issue is what is already happening, not the purchase.** Since October 2026, 35 agents have been pasting customer personal data into a free US tool. That data includes complaint details, sometimes payment details, and health data (special-category under GDPR Article 9). There is no processor agreement and no known transfer mechanism. The vendor's standard terms let it train its models on the content. In effect Kestrel is handing customer data to a third party for that party's own use, and has no lawful basis for doing so. The Data Protection Officer (DPO) should treat this as a possible personal data breach. Under GDPR, a breach must be assessed and, if notifiable, reported within 72 hours of Kestrel becoming aware of it.
- **The enterprise version makes the problem bigger.** The Salesforce plug-in would send the whole case, including customer record, order history and earlier e-mails, to US hosting. That is the opposite of data minimisation, and it creates a fifth uncontrolled copy of customer data. ADR-0003 rules out exactly this kind of copy.
- **Ownership is wrong.** ADR-0003 makes Customer & Commerce the owner of customer data. A local customer service manager cannot accept this risk, and neither the DPO nor the works council has been involved.
- **Standards are breached directly.** The Standards Information Base marks two things as *Not permitted*: vendor-hosted models processing Kestrel data outside Kestrel's tenant (ADR-0001), and vendor connectors that bypass Azure Integration Services. The tool has no single sign-on and no EU region before 2028.
- **The business need is real.** Handling time fell by about a third, and that need should be met another way.

**Recommendation**
Refuse both requests. Stop the free use now. Meet the need with an agent-assist drafting feature built on the platform we already have: Azure OpenAI in Kestrel's tenant, EU Data Zone (*Standard* in the Standards Information Base), reaching Salesforce data through the managed APIs required by ADR-0001 and ADR-0004. The drafting feature only needs the e-mail and a small, scoped set of case fields.

**Risks & trade-offs**
- **Easter peak.** The backlog risk is real. Interim relief is Salesforce templates and macros, plus temporary staff.
- **Agents going round the ban.** If we only ban the tool, agents may move to other free tools. The ban needs a fast alternative and a clear policy alongside it.
- **Where others may disagree.** The Business Architect may favour a time-boxed dispensation for the quick win. I would not grant one: Article 9 data and model training cannot be fixed by conditions before March. The Application Architect may prefer Salesforce's own AI features over a custom build; I accept either if processing stays in the EU and inside the agreed contracts. The AI Architect owns the EU AI Act classification and the works-council angle.

**Open questions**
- Is the vendor certified under the EU-US Data Privacy Framework? *Assumption: unknown, so treated as no.*
- Has customer content already been used to train the vendor's models, and can it be deleted?
- Are agents using personal or work e-mail accounts? *Assumption: a mix.*

**Conditions**

*A: immediate containment and before anything proceeds*
- A1. Stop all use of DraftWise and block the domain. Owners: Head of Customer Service and CISO. Due 5 Feb 2027.
- A2. DPO assesses the incident as a possible breach and decides on notification to the supervisory authority within the 72-hour window. Owner: DPO. Due 7 Feb 2027.
- A3. Request deletion of Kestrel data from the vendor, get written confirmation, and close all accounts. Owners: Procurement and DPO. Due 19 Feb 2027.
- A4. Inform the German works council and the Belgian employee representatives. Owner: HR director. Due 19 Feb 2027.
- A5. Issue an acceptable-use policy for generative AI tools and communicate it to all staff. Owner: CISO. Due 28 Feb 2027.

*B: before go-live of the replacement*
- B1. Data protection impact assessment (DPIA) covering the minimal field set, redaction of payment and health data, and retention of prompts and drafts. Owners: DPO and Customer & Commerce data owner. Due 30 Apr 2027.
- B2. Build on the ADR-0004 platform with EU Data Zone, sign-in through Entra ID, and no training on Kestrel data. Owner: Solution Architect. Due 30 Apr 2027.
- B3. A human approves every draft before it is sent, and evaluation covers all three languages (German, French, Dutch). Owner: AI & Innovation lead. Due 30 Apr 2027.

*C: later*
- C1. Fold the drafting feature into the enterprise AI-assistant capability (condition C3 of the GenAI customer assistant review). Owner: Head of Data & AI. Due 31 Oct 2027.

**Principles**
- P1 Business value first ⚠️ (benefit plausible but not verified)
- P2 Reuse before buy before build ❌ (the *Standard* Azure AI stack was ignored)
- P3 Data is an owned asset ❌
- P4 Secure and private by design ❌
- P5 Loosely coupled through standard interfaces ❌ (plug-in bypasses Azure Integration Services)
- P6 Cloud-smart, with an exit ❌ (US hosting, no exit plan)
- P7 Standardise the platform ❌ (*Not permitted* in the Standards Information Base)
- P8 Responsible AI ⚠️ (a human reviews drafts, but there is no evaluation or transparency)
- P9 Design for operations ⚠️
- P10 Decisions are recorded ⚠️ (the free use was an unrecorded decision)

**Compliance level**
- As submitted: **Non-conformant**.
- With the conditions met (which means a different solution): **Compliant**.

**Verdict: Do not endorse.**
Decision 2 (keeping the free version in use until licences arrive) is refused outright, and containment conditions A1 to A5 apply now.

---

*Read for this review: the [proposal](../../../proposals/ai-email-drafting-tool.md), the [principles](../../../principles/architecture-principles.md), the [standards](../../../standards/standards-information-base.md) and, depending on the discipline, [ADR-0001](../../../decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md), [ADR-0003](../../../decisions/ADR-0003-enterprise-customer-master-and-consent.md), [ADR-0004](../../../decisions/ADR-0004-azure-ai-foundry-for-customer-facing-genai-assistants.md), the [landscape](../../../landscape/application-landscape.md) and the [organisation profile](../../../landscape/organisation-profile.md).*

# Working paper: Application Architect

**ARB of 4 February 2027, AI e-mail drafting tool ("DraftWise").** Raw review by the [`application-architect`](../../../.claude/agents/application-architect.md) agent, unedited apart from this header and the list of files it read. The board's outcome is in the [review](../../2027-02-04-ai-email-drafting-tool.md); the [overview](README.md) shows where the architects differed.

Condition numbers here are this architect's own. The board renumbered them, so an "A1" here is not the A1 in the register.

---

**Assessment**
- The need is real and the value looks large: 40% of contacts are e-mail and the backlog reaches four days. But the "a third faster" figure comes from team-lead anecdote about an unapproved free tool. There is no baseline yet.
- **Reuse has not been tried.** Agents work in Salesforce Service Cloud (*Invest*, *Standard*). ADR-0004 made Azure AI Foundry, with Azure OpenAI in our tenant, the enterprise GenAI platform and says later assistants reuse it rather than "buy new silos". Copilot Studio is *Trial* for internal assistants, and drafting replies for agents is internal. The proposal dismisses Copilot only "in Outlook" and never looks at the Foundry platform or Salesforce's own options.
- DraftWise would be a new, single-purpose application that overlaps the AI-assistant capability we are already building. It has no exit plan, its US hosting has no EU date before 2028, it may train on our data, it signs users in with its own passwords, and its plug-in connects straight to Salesforce. That breaks two *Not permitted* entries in the Standards Information Base (SIB): vendor-hosted models holding Kestrel data, and vendor connectors that bypass Azure Integration Services. On the TIME scale (Tolerate, Invest, Migrate, Eliminate) it would be *Eliminate* the day it arrived.
- **What is already happening is shadow IT handling confidential personal data**, sometimes health and payment details, in a US tool on free terms. It must stop now. We cannot "allow the free version to stay".

**Recommendation**
Do not buy DraftWise. Treat the problem as the first **internal agent-assist use case on the ADR-0004 platform**. A drafting panel inside the Service Cloud case view would call a Foundry endpoint through the API Management gateway, using managed, customer-scoped APIs as ADR-0001 requires. Before that is built, do a short options check: Foundry, Copilot Studio, or Salesforce-native drafting (Agentforce, not licensed today).
- **Bridge for the Easter peak:** Service Cloud macros and Quick Text templates in German, French and Dutch, which we already license.
- **Assumption:** a Foundry minimum viable product could go live in Q2 2027 if the partner team has capacity. The AI architect should confirm that.

**Risks & trade-offs**
- We lose the quick win for Easter. The backlog stays high for 2 to 3 months.
- Agents may find other free tools. Stopping DraftWise only works if they get an alternative and a clear message.
- Reuse puts more load on the Foundry team just before the pilot gate (B1). The business architect will probably push for speed. The AI architect may prefer Copilot Studio for an internal use case. Both are legitimate options to compare, unlike DraftWise.
- The cost moves from customer service's operating budget to IT. Agree a chargeback.

**Open questions**
- Was any of this data used to train the vendor's models? The data protection officer (DPO) decides whether it is a reportable breach.
- How was handling time measured? Without a baseline, the business case cannot be checked.
- Does Salesforce's renewal roadmap include licensing Agentforce or e-mail drafting?

**Conditions**
- **A0 (containment, now):** stop all use of the free DraftWise version and block the domain. Owner: CISO, with the Head of Customer Service. Due 6 Feb 2027.
- **A0b:** ask the vendor to delete our data and confirm it in writing. The DPO assesses whether there was a breach. Due 12 Feb 2027.
- **A0c:** inform the German works council before any AI tool for agents. Owner: Customer service manager Germany, with HR. Due 19 Feb 2027.
- **A1:** options analysis that starts with reuse (Foundry, Copilot Studio, Salesforce native), with a 5-year total cost of ownership. Owner: Application architect, with the AI architect. Due 12 Mar 2027.
- **A2:** register the use case and classify it under the EU AI Act, plus a data protection impact assessment (DPIA) covering health data. Owner: AI governance lead and DPO. Due 12 Mar 2027.
- **A3:** template bridge live in Service Cloud. Owner: Salesforce product owner. Due 15 Mar 2027.
- **B1:** pass an evaluation set in all three languages, with a human approving every draft. Owner: Solution architect. Before go-live.
- **B2:** measure the handling-time baseline before go-live. Owner: Head of Customer Service.
- **C1:** feed the use case into C3, the reference architecture for the enterprise AI-assistant capability. Owner: AI architect. Due 12 Apr 2027.

**Principles**
- P1 ⚠️ value plausible, but there is no baseline
- P2 ❌ the platform we already have was not considered
- P3 ❌ customer data copied into a vendor store outside our control
- P4 ❌ no DPIA, no single sign-on, US hosting, health data
- P5 ❌ the plug-in bypasses Azure Integration Services
- P6 ❌ no exit and no EU region
- P7 ❌ not in the SIB, and a duplicate platform
- P8 ❌ not classified or evaluated
- P9 ⚠️ no owner for operations
- P10 ⚠️ needs an ADR or review record

**Compliance level**
- As submitted: **Non-conformant**.
- With the conditions met (on the reuse path): **Compliant**, rising to **Conformant** once B1 and C1 are closed.

**Verdict: Do not endorse.** Reject both decisions asked for (the licences and keeping the free version in use). Order containment A0 to A0c straight away, and ask the team to come back with A1 by 12 March 2027.

---

*Read for this review: the [proposal](../../../proposals/ai-email-drafting-tool.md), the [principles](../../../principles/architecture-principles.md), the [standards](../../../standards/standards-information-base.md) and, depending on the discipline, [ADR-0001](../../../decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md), [ADR-0003](../../../decisions/ADR-0003-enterprise-customer-master-and-consent.md), [ADR-0004](../../../decisions/ADR-0004-azure-ai-foundry-for-customer-facing-genai-assistants.md), the [landscape](../../../landscape/application-landscape.md) and the [organisation profile](../../../landscape/organisation-profile.md).*

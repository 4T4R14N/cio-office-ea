# Working paper: AI & Innovation Architect

**ARB of 4 February 2027, AI e-mail drafting tool ("DraftWise").** Raw review by the [`ai-architect`](../../../.claude/agents/ai-architect.md) agent, unedited apart from this header and the list of files it read. The board's outcome is in the [review](../../2027-02-04-ai-email-drafting-tool.md); the [overview](README.md) shows where the architects differed.

Condition numbers here are this architect's own. The board renumbered them, so an "A1" here is not the A1 in the register.

---

**Assessment**
- **The need is real and the value looks credible.** E-mail drafting help for agents is a good first use of AI in the back office. Agents keep control of every reply, so the quality risk is manageable. The 30% time saving is anecdotal, though: there is no baseline and no quality measurement.
- **EU AI Act:** in my view this is *minimal risk*. It is not in the Annex III high-risk list, and a person reviews every draft, so the Art. 50 disclosure duty is not triggered. Two catches:
  - The AI-literacy duty (Art. 4) applies now.
  - If the tool's usage data were used to judge individual agents, it would move toward Annex III high-risk (employment). In Germany it would also need the works council's co-determination.
- **What is already happening is shadow AI with a serious data exposure.** Since October 2026, 35 agents have pasted confidential personal data into a free US tool. That includes payment data and health data, which GDPR Art. 9 treats as special-category. The vendor may train its models on that content. Nobody classified the use case, put it in the AI use-case register or did a DPIA.
- **The requested end state conflicts with our platform decisions:**
  - US hosting, with the EU region only "on the roadmap for 2028".
  - Password accounts instead of single sign-on (SSO).
  - A Salesforce plug-in that sends the whole case to the vendor, outside API Management. That breaches ADR-0001 and the standards rule against vendor connectors that bypass Azure Integration Services.
  - A second, separate AI platform next to the Standard Azure OpenAI stack in our own tenant (ADR-0004).
- **Inbound customer e-mail is untrusted input.** Prompt injection could produce drafts with false promises, for example a refund nobody approved. The proposal has no guardrails for this.

**Recommendation**
Refuse both requests: no licences, and the free version stops now. Fast-track a sanctioned alternative on our own stack instead:
- **Target:** agent-assist drafting in Service Cloud. It calls Azure OpenAI in our tenant (EU Data Zone) through the API Management AI gateway, gets case data through ADR-0001 APIs, and reuses the evaluation harness from the GenAI customer assistant.
- **Easter bridge (assumption):** Microsoft 365 Copilot Chat with enterprise data protection under Entra ID sign-in, with redaction rules and only if the DPO and CISO confirm it.

This is the agent-assist pattern for the enterprise reference architecture (contract condition C3).

**Risks & trade-offs**
- Stopping the free tool before Easter may grow the backlog. That is the price of ending an uncontrolled exposure of health data.
- The in-tenant build competes for the AI engineers who are already committed to the customer assistant (contract condition B17).
- **Where others may disagree:**
  - The Business Architect may favour a DraftWise enterprise plan with the training opt-out as a short bridge. I would not: US hosting, health data and no SSO remain.
  - Security and the DPO may treat this as a reportable breach and want stricter measures than mine.

**Open questions**
- What exactly was shared, and does the vendor delete it on request?
- Is Copilot Chat with enterprise data protection available under our E5 licence and inside the EU Data Boundary? (assumption)
- What are the e-mail volumes? We need them for token cost.
- Is shadow AI being used in other teams too?

**Conditions**

| # | Condition | Owner | Due |
|---|---|---|---|
| I1 | Containment: block DraftWise via Defender for Cloud Apps; tell agents | CISO + Head of Customer Service | 6 Feb 2027 |
| I2 | Containment: incident assessment, including the GDPR Art. 33 72-hour notification decision; vendor deletion request and training opt-out | DPO | 9 Feb 2027 |
| I3 | Containment: inform the German works council and Belgian employee representatives | Head of Customer Service + HR | 15 Feb 2027 |
| I4 | Containment: shadow-AI discovery across all departments | CISO | 28 Feb 2027 |
| A1 | AI Act classification signed; register entry AI-002 | AI architect + DPO | 19 Feb 2027 |
| A2 | Options analysis that starts from reuse (Azure OpenAI in tenant, Copilot, Salesforce Einstein, DraftWise) with a 5-year TCO | Application architect + AI architect | 5 Mar 2027 |
| A3 | DPIA covering Art. 9 health data and data minimisation | DPO | 5 Mar 2027 |
| A4 | Any vendor: EU processing, no training on our content (by contract), Entra SSO, NIS2 supplier assessment | Procurement + CISO | 5 Mar 2027 |
| A5 | Case data only through ADR-0001 APIs, minimum fields | Integration lead | 5 Mar 2027 |
| B1 | Evaluation set of at least 200 anonymised e-mails in German, French and Dutch; thresholds for correctness, no unauthorised commitments, tone; track acceptance and edit rate | Product owner + AI architect | Before go-live, 30 Apr 2027 |
| B2 | Human in the loop: no auto-send, drafts labelled as AI, prompt-injection and output filters, personal data redacted from logs | Platform team | 30 Apr 2027 |
| B3 | AI-literacy training for all users | Head of Customer Service | 30 Apr 2027 |
| B4 | Works council agreement: no individual performance monitoring | Head of Customer Service + HR | 30 Apr 2027 |
| B5 | Benefits baseline: handling time, backlog, CSAT, repeat contacts | Business owner | 30 Apr 2027 |
| C1 | Agent-assist pattern in the reference architecture (C3); an ADR, or an extension of ADR-0004 to internal assistants | AI architect | 30 Nov 2027 |
| C2 | Benefits review | Business owner | 31 Oct 2027 |

**Principles**
- P1 ⚠️ value plausible, baseline missing
- P2 ❌ reuse of existing platforms and licences not assessed
- P3 ❌ uncontrolled copies of customer data
- P4 ❌ no DPIA, no supplier assessment, password accounts, health data sent to the US
- P5 ❌ plug-in bypasses API Management
- P6 ❌ US hosting, vendor trains on our data, no exit plan
- P7 ❌ not in the Standards Information Base; a second AI platform
- P8 ❌ not classified, not registered, not evaluated
- P9 ⚠️ no operations owner; IT not involved
- P10 ⚠️ needs an ADR for the agent-assist pattern

**Compliance level:** *Non-conformant* as submitted. *Compliant* with the conditions met on the in-tenant option. DraftWise as offered stays at best *Consistent* until it processes data in the EU.

**Verdict: Do not endorse.** This rejects the tool, not the need. I would support a fast-tracked return with the A2 options analysis on 5 March 2027.

---

*Read for this review: the [proposal](../../../proposals/ai-email-drafting-tool.md), the [principles](../../../principles/architecture-principles.md), the [standards](../../../standards/standards-information-base.md) and, depending on the discipline, [ADR-0001](../../../decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md), [ADR-0003](../../../decisions/ADR-0003-enterprise-customer-master-and-consent.md), [ADR-0004](../../../decisions/ADR-0004-azure-ai-foundry-for-customer-facing-genai-assistants.md), the [landscape](../../../landscape/application-landscape.md) and the [organisation profile](../../../landscape/organisation-profile.md).*

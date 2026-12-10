# Working paper: Business Architect

**ARB of 4 February 2027, AI e-mail drafting tool ("DraftWise").** Raw review by the [`business-architect`](../../../.claude/agents/business-architect.md) agent, unedited apart from this header and the list of files it read. The board's outcome is in the [review](../../2027-02-04-ai-email-drafting-tool.md); the [overview](README.md) shows where the architects differed.

Condition numbers here are this architect's own. The board renumbered them, so an "A1" here is not the A1 in the register.

---

**Assessment**
- **The problem is real and urgent.** Customer service is a red (critical-gap) capability on our capability map. E-mail is 40% of contacts in Germany and Belgium, the backlog reaches four days in peak weeks, and it hurts the CSAT (customer satisfaction) target of 7.1 → 8.0. The GenAI assistant covers chat only. Agent-assist for e-mail is a genuine gap on the roadmap.
- **The solution fails on business grounds, not only on technical ones.**
  - 35 agents have been pasting confidential personal data, including health details, into a free US tool since October. That tool may train on the content.
  - The German works council was never informed, although the tool changes how agents work and its use can be measured.
  - So this is a live incident, not a proposal.
- **The business case is not evidenced.**
  - "30% faster, 6 FTE, €300k" is a team-lead estimate with no baseline.
  - The €54k cost leaves out single sign-on, the DPIA (data protection impact assessment), integration, review time and incident cost.
  - The 6 FTE are only a cash saving if headcount falls, which needs works council involvement. More likely the benefit is backlog and CSAT, not euros.
- **It splits the contact-centre operating model.** Two AI tools would run on separate governance and two vendors, while GenAI assistant condition B6 (target operating model for the contact centre) is still open.

**Recommendation**
- Say no to DraftWise and no to keeping the free version.
- Say a clear yes to the need. Ask for a fast-track resubmission of e-mail agent-assist on what we already have, by 18 March 2027:
  - Azure OpenAI in our own tenant, which is *Standard* in our technology standards, surfaced inside Salesforce Service Cloud.
  - Assessed alongside Copilot and Salesforce-native options.
- Bridge the Easter peak without AI: refreshed Service Cloud templates, triage of "where is my order" e-mails, temporary capacity.

**Risks & trade-offs**
- **Saying no without a fast alternative breeds more shadow IT.** Agents will lose a tool they value just before peak. My view is that the business deserves a faster answer than other disciplines may want to give. Security and AI architects may prefer to wait until after the assistant pilot in June. I would accept a time-boxed spike, provided it does not take engineers away from the assistant (B17).
- **No compliant option will be live by mid-March.** Easter relief has to come from non-AI measures.

**Open questions**
- What did agents actually paste, and does the DPO judge it a notifiable breach? (Data protection, Security)
- Which Belgian staff-consultation duties apply? (HR)
- Assumption: the claimed time saving is plausible but not yet proven.

**Conditions**
| # | Condition | Owner | Due |
|---|---|---|---|
| A1 | **Containment:** stop free DraftWise use (block the site, instruct agents), list all accounts | Head of Customer Service + CISO | 6 Feb 2027 |
| A2 | **Containment:** breach assessment under the GDPR 72-hour rule; request deletion from the vendor | DPO with CISO | 7 Feb 2027 |
| A3 | **Containment:** inform the German works council (and Belgian staff bodies) of the past use and the plan | Customer service manager Germany + HR | 18 Feb 2027 |
| A4 | Easter backlog plan without AI | Head of Customer Service | 20 Feb 2027 |
| A5 | Baseline from Salesforce, before and after October: handling time, backlog, e-mail CSAT per country | Customer service manager Germany + Finance controller | 4 Mar 2027 |
| A6 | Reuse-first options analysis and resubmission, set inside one contact-centre operating model (linked to GenAI B6) | Head of Customer Service + Solution architect | 18 Mar 2027 |
| B1 | DPIA, EU AI Act classification and register entry, human review of every draft | DPO + AI architect | Before pilot |
| B2 | Works council consent; agreement on whether freed capacity is redeployed or reduced | Head of Customer Service + HR | Before pilot |
| B3 | Benefits model in euros with KPIs, paying back within 3 years | Business owner + Finance | Before pilot |
| C1 | Benefits review 6 months after go-live | Business owner | Go-live + 6 months |

**Principles**
- ⚠️ P1 Business value first: capability and KPI named, but no baseline
- ❌ P2 Reuse before buy before build: Azure OpenAI and Copilot not assessed
- ❌ P3 Data is an owned asset: copies of case data at the vendor
- ❌ P4 Secure and private by design: in use, no DPIA, no supplier assessment
- ⚠️ P5 Loosely coupled through standard interfaces: vendor plug-in is a direct link into Salesforce
- ❌ P6 Cloud-smart, with an exit: US hosting, no exit plan
- ❌ P7 Standardise the platform: not in our technology standards
- ❌ P8 Responsible AI: not classified or registered
- ⚠️ P9 Design for operations: no run owner
- ⚠️ P10 Decisions are recorded: no decision record (ADR) yet

**Compliance level**
- **As submitted: Non-conformant.** The free tool is already in use, and not in line with our architecture.
- **With A1–A6 met and a resubmission on the in-house platform: Compliant.** It becomes Conformant once the B-conditions are met.
- **DraftWise itself cannot become Conformant before 2028** at the earliest, because it has no EU hosting until then.

**Verdict: Do not endorse** (both DraftWise and continued use of the free version). The containment actions A1–A3 apply immediately. The fast-track resubmission is invited for 18 March 2027.

---

*Read for this review: the [proposal](../../../proposals/ai-email-drafting-tool.md), the [principles](../../../principles/architecture-principles.md), the [standards](../../../standards/standards-information-base.md) and, depending on the discipline, [ADR-0001](../../../decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md), [ADR-0003](../../../decisions/ADR-0003-enterprise-customer-master-and-consent.md), [ADR-0004](../../../decisions/ADR-0004-azure-ai-foundry-for-customer-facing-genai-assistants.md), the [landscape](../../../landscape/application-landscape.md) and the [organisation profile](../../../landscape/organisation-profile.md).*

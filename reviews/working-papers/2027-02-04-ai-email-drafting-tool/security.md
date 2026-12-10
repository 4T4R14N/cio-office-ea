# Working paper: Security Architect

**ARB of 4 February 2027, AI e-mail drafting tool ("DraftWise").** Raw review by the [`security-architect`](../../../.claude/agents/security-architect.md) agent, unedited apart from this header and the list of files it read. The board's outcome is in the [review](../../2027-02-04-ai-email-drafting-tool.md); the [overview](README.md) shows where the architects differed.

Condition numbers here are this architect's own. The board renumbered them, so an "A1" here is not the A1 in the register.

---

**Verdict: Do not endorse.** Refuse decision 2 (keeping the free version in use) today.

**Assessment**
- The agents' problem is real and the time saving looks plausible. But the proposal mostly asks us to approve something that is already running and that we would never have allowed.
- **What is happening now:** since October 2026, 35 agents have pasted confidential personal data into a free US consumer tool. That data includes payment details and health details (special-category data under the General Data Protection Regulation, GDPR). There is no data processing agreement, no supplier assessment and no checked legal basis for sending the data to the US. The free terms probably allow the vendor to train its models on our customers' data. This is an ongoing data incident, not a pilot.
- **What is being asked:** the plug-in would send whole Salesforce cases to a US tenant through a broad technical account. That bypasses ADR-0001 (AI reaches core systems only through managed, customer-scoped APIs), and the standards list says vendor connectors may not bypass the integration platform. Sign-in uses local passwords, and single sign-on is a paid extra. EU hosting is only promised "for 2028". The vendor uses our data for training unless we opt out.
- **Repeat pattern:** this is the second time in a month that a supplier got Kestrel data before a security assessment (see the January breach record SEC-2027-004).

**Recommendation**
Contain the current use now. Then send the need back as a scoped request for agent-assist drafting, judged against what we already run: Azure OpenAI in our own tenant (a *Standard* technology), Copilot Studio (*Trial*, already licensed), and Salesforce's own AI. DraftWise can compete only if it meets the A-conditions.

**Conditions**

*Containment (already happening):*
| # | Action | Owner | Due |
|---|---|---|---|
| A1 | Block the free DraftWise service at the web proxy and cloud-app control layer. Tell the agents to stop and give them an interim fallback (templates) | CISO, Head of Customer Service | 5 Feb 2027 |
| A2 | Decide whether this is a personal data breach the regulator must be told about (Art. 33 GDPR, 72-hour clock, arguably running since 1 Feb). Log it as a security incident | DPO, with CISO | 5 Feb 2027 |
| A3 | List every account in use. Ask the vendor to confirm deletion and that no training happened. Close the accounts | CISO, with vendor management | 19 Feb 2027 |
| A4 | Inform the German works council of what has already happened | Head of Customer Service | 19 Feb 2027 |

*Before anything proceeds:*
- **A5:** an options analysis that includes the *Standard* Azure stack, with an ADR on whether ADR-0004 also covers tools that help agents.
- **A6:** a DPIA (data protection impact assessment), with health data excluded or justified.
- **A7:** a NIS2 supplier assessment, completed before any contract (this is condition B22 in practice).
- **A8:** processing in the EU, no use of our data for training, and a deletion clause, all in the contract.
- **A9:** sign-in through Entra ID single sign-on with multi-factor authentication, and no local accounts.
- **A10:** Salesforce access only through managed, customer-scoped APIs. No full-case plug-in.

*Before go-live:*
- **B1:** payment data hidden before it reaches the tool.
- **B2:** logs sent to our security monitoring system (Sentinel), with set retention.
- **B3:** an agent reviews every draft, and the tool is entered in the AI register with AI-literacy training.
- **B4:** an exit and deletion plan.

*Later:*
- **C1:** an acceptable-use policy for GenAI plus a catalogue of approved AI tools.
- **C2:** quarterly scans for unapproved ("shadow") AI tools.

**Principles**
| Principle | Status |
|---|---|
| P1 Business value first | ⚠️ Benefit rests on team leads' reports, not a measured baseline |
| P2 Reuse before buy before build | ❌ Licensed and *Standard* options not assessed |
| P3 Data is an owned asset | ❌ Customer data copied into a store we do not control |
| P4 Secure and private by design | ❌ No DPIA, no supplier assessment, password-only sign-in, data sent to the US |
| P5 Loosely coupled through standard interfaces | ❌ Plug-in bypasses ADR-0001 and the integration platform |
| P6 Cloud-smart, with an exit | ❌ No exit plan; hosting region not chosen by us |
| P7 Standardise the platform | ❌ Not in the Standards Information Base; no dispensation asked |
| P8 Responsible AI | ❌ Not registered, not evaluated. The only human check is copy and paste |
| P9 Design for operations | ⚠️ No monitoring or run ownership |
| P10 Decisions are recorded | ⚠️ ADR needed on how far ADR-0004 reaches |

**Compliance level:** *Non-conformant* as submitted, because live use is not in line with the specification. *Compliant* with the conditions met; I would expect a reused platform, not DraftWise, to get there.

**Risks and trade-offs**
- **Easter peak:** stopping the tool brings the backlog back. Business and the Head of Customer Service will push back. That is an operations problem we must help solve, not a reason to keep data leaking.
- **Driving use underground:** a hard block alone pushes agents to other tools. We need to offer an approved alternative quickly, which is why C1 matters.
- **Where others may disagree:** Business may argue for a time-boxed dispensation on the enterprise plan. I would not grant one: the EU region does not exist, single sign-on is an add-on, and health data is involved. AI and Application may see Copilot or Agentforce as quicker routes. I have no objection, provided A6 to A10 are met.
- **Residual risk owner:** the Head of Customer Service owns the business risk of any interim tool. The DPO advises on it but does not own it.

**Open questions and assumptions**
- *Assumption:* Kestrel's M365 E5 licence includes cloud-app discovery and blocking (Defender for Cloud Apps), so A1 and C2 need no new spend.
- *Assumption:* the vendor's free terms allow training on our data. Not verified.
- Did any data go into the vendor's training? Can it prove deletion?
- When did the CISO or the DPO first learn of this? That sets the 72-hour clock.
- Are other teams using similar tools?

---

*Read for this review: the [proposal](../../../proposals/ai-email-drafting-tool.md), the [principles](../../../principles/architecture-principles.md), the [standards](../../../standards/standards-information-base.md) and, depending on the discipline, [ADR-0001](../../../decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md), [ADR-0003](../../../decisions/ADR-0003-enterprise-customer-master-and-consent.md), [ADR-0004](../../../decisions/ADR-0004-azure-ai-foundry-for-customer-facing-genai-assistants.md), the [landscape](../../../landscape/application-landscape.md) and the [organisation profile](../../../landscape/organisation-profile.md).*

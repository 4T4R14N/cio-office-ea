# ARB review: AI e-mail drafting tool for customer service, "DraftWise" (DEMO)

- **Date:** 2027-02-04
- **Requested by:** Customer service manager, Germany, for the customer service team leads in Germany and Belgium ([proposal](../proposals/ai-email-drafting-tool.md))
- **Reviewers:** Security, Information & Data, AI & Innovation, Application, and Business architects
- **Chair:** Architecture Governance Lead
- **Prepared by:** AI architecture team: the reviewing architect agents, with the governance-lead agent drafting the verdict
- **Decided by:** Head of Enterprise Architecture, 2027-02-04 (approved as drafted, before the human decision gates were introduced)
- **Verdict:** **Do not endorse.** The board rejects **the tool, not the need**. Both decisions asked for are refused: no DraftWise enterprise licences or Salesforce plug-in (decision 1), and the free version does **not** stay in use (decision 2). The current use is a live exposure of customer personal data, including health and payment details, and is contained now (A1 to A6). The need for help with e-mail replies is real and is invited back as a fast-track, reuse-first resubmission on **18 March 2027** (A7 to A13). The Easter peak is bridged without AI (A5).
- **Back at the ARB:** 2027-03-18 (fast-track resubmission: reuse-first options analysis, benefits baseline and decision record for e-mail agent-assist)
- **ADM phase:** Phase A, Architecture Vision (a Request for Architecture Work). The containment actions are Phase G, Implementation Governance, of a use that is already live without approval.
- **Compliance level:** Non-conformant as submitted; Compliant with the conditions met (on a reuse option resubmitted on 18 March, not on DraftWise as offered)

## Summary
**The need is real.** E-mail is 40% of contacts in Germany and Belgium, the backlog reaches four days in peak weeks, and customer service is a critical-gap capability that weighs on the One Kestrel CSAT target (7.1 to 8.0). The GenAI customer assistant covers chat only. E-mail help for agents is a genuine gap, and the agents have shown they will use it.

**What is already happening is an incident, not a pilot.** Since October 2026, 35 agents have pasted customer e-mails into a free US tool: names, addresses, order numbers, complaint details, sometimes payment details and health information (special-category data under GDPR Art. 9). There is no processor agreement, no supplier assessment, no checked basis for the transfer to the US, and the free terms probably let the vendor train its models on the content. The German works council was not informed. All five architects reached the same view independently.

**What is asked for would make it worse and cannot be fixed by conditions.** The plug-in would send whole Salesforce cases to US hosting, bypassing the managed, customer-scoped APIs of [ADR-0001](../decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md) and the integration platform. Two Standards Information Base entries are *Not permitted*: vendor-hosted models processing Kestrel data outside our tenant, and vendor connectors that bypass AIS. Sign-in is by local password, single sign-on is a paid extra, and an EU region is only "on the roadmap for 2028". It would add a second GenAI platform next to the *Standard* Azure OpenAI stack in our tenant ([ADR-0004](../decisions/ADR-0004-azure-ai-foundry-for-customer-facing-genai-assistants.md)), and on the TIME scale it would be *Eliminate* on arrival. The business case (30% faster, 6 FTE, €300k a year) rests on team-lead estimates with no baseline.

**What the requesters should bring back on 18 March 2027:**
1. A **benefits baseline** from Salesforce, before and after October 2026, and a benefit stated as backlog, CSAT and capacity, not only euros (A7).
2. A **reuse-first options analysis** for e-mail agent-assist inside Service Cloud: Azure OpenAI in our tenant on the ADR-0004 platform, Copilot Studio and Salesforce-native drafting, with a 5-year TCO and a capacity check, set inside one contact-centre operating model (A8).
3. A **draft decision record** for internal agent-assist GenAI (A9), an **AI Act classification and register entry** (A10), a **draft DPIA** on a minimal field set (A11), and the integration and supplier criteria applied (A12, A13).

This is the second case in a month of Kestrel data reaching a supplier before any assessment (after SEC-2027-004). The board therefore also asks for shadow-AI discovery and an acceptable-use policy (A6), and an approved AI tool catalogue later (C1).

## Conditions
One consolidated set. The architects' own numbering (including the AI architect's I1 to I4) is replaced by the ids below; how they were merged is under Dissent and trade-offs. A = containment now, and before the resubmission on 18 March 2027; B = before the pilot or go-live of the chosen replacement; C = later. Papers for the resubmission are due one week before the session, on 11 March 2027.

### A. Containment (now)
| # | Condition | Raised by | Owner | Due |
|---|---|---|---|---|
| A1 | **Stop and block.** Block the free DraftWise service at the web proxy and with Defender for Cloud Apps; instruct every agent in writing to stop; no new accounts. Decision 2 of the proposal is refused. | All five | CISO (block) + Head of Customer Service (instruction) | 5 Feb 2027 |
| A2 | **Incident and breach decision.** Log the use as a security incident. The DPO decides whether it is a personal data breach to notify to the supervisory authority (GDPR Art. 33) and whether customers must be told (Art. 34, given health data). The board treats Kestrel as aware **no later than 1 February 2027** (the date of the proposal), so the 72-hour window has already run: decide today and, if notifiable, notify by 5 February with the reasons for the delay. | Sec, Data, AI, App, Bus | DPO, with the CISO | 5 Feb 2027 |
| A3 | **Accounts and vendor deletion.** List every DraftWise account in use (work and personal e-mail addresses); ask the vendor in writing to delete Kestrel data and to confirm whether it was used for training; close all accounts. | Sec, Data, AI, App | CISO + Procurement, with the DPO | 19 Feb 2027 |
| A4 | **Employee representatives informed.** Inform the German works council and the Belgian employee representatives of the past use and of the plan. Usage data from the past use is not used to assess individual agents. | Sec, Data, AI, App, Bus | Head of Customer Service + HR director | 19 Feb 2027 |
| A5 | **Easter bridge without AI.** A backlog plan for the Easter peak: refreshed Service Cloud macros and Quick Text templates in German, French and Dutch; triage of "where is my order" e-mails; temporary capacity. Templates live before the peak. | Bus, Data, App | Head of Customer Service (plan); Salesforce product owner (templates) | Plan 19 Feb 2027; templates live 12 Mar 2027 |
| A6 | **Shadow-AI discovery and interim policy.** Discovery of unapproved GenAI tools across all departments with Defender for Cloud Apps; an acceptable-use policy for GenAI tools issued to all staff. | Sec, Data, AI | CISO | 28 Feb 2027 |

### A. Before the resubmission (18 March 2027)
| # | Condition | Raised by | Owner | Due |
|---|---|---|---|---|
| A7 | **Benefits baseline.** From Salesforce, before and after October 2026: handling time, backlog and e-mail CSAT per country. State whether freed capacity is redeployed or reduced (works council). | Bus, App, AI | Customer service manager Germany + Finance controller | 11 Mar 2027 |
| A8 | **Reuse-first options analysis.** E-mail agent-assist inside the Service Cloud case view, assessed on: (a) Azure OpenAI on the ADR-0004 platform in our tenant, (b) Copilot Studio (*Trial*, licensed), (c) Salesforce-native drafting (Agentforce, not licensed today), (d) Microsoft 365 Copilot Chat. DraftWise only on the terms of the ruling below. A 5-year TCO including a chargeback to customer service; a capacity check against the AI engineers committed to the GenAI assistant (its condition B17); set inside one contact-centre operating model (GenAI assistant condition B6). No go-live in the change freeze (1 November to 6 January). | Sec, Data, AI, App, Bus | Application architect + AI architect, with the Solution architect; Head of Customer Service as business owner | 11 Mar 2027 |
| A9 | **Decision record.** A proposed ADR for internal, agent-facing GenAI assistants: either an extension of ADR-0004 or a new ADR, recording the A8 outcome. The board decides on it on 18 March. | Sec, AI, App, Bus | AI architect | 11 Mar 2027 |
| A10 | **AI Act classification and register.** A signed classification rationale (minimal risk expected: human review of every draft, not in Annex III) and an entry in the AI use-case register. Records that tool data will not be used to judge individual agents, which would move it towards Annex III (employment). | AI, App, Bus | AI architect + DPO | 11 Mar 2027 |
| A11 | **Draft DPIA for the chosen option.** Data minimisation (the e-mail and a small set of case fields, not the whole case); payment and health data redacted or their use justified; retention of prompts and drafts. | Sec, Data, AI, App | DPO + Customer & Commerce data owner | 11 Mar 2027 (draft); final before the pilot (B1) |
| A12 | **Supplier criteria for any third-party component.** Processing in the EU; no training on Kestrel data, by contract; a deletion clause; sign-in through Entra ID single sign-on with MFA and no local accounts; a NIS2 supplier assessment completed before any contract is signed. | Sec, AI | Procurement + CISO | 11 Mar 2027 (applied in A8); met before any contract |
| A13 | **Integration.** Case data reaches the drafting service only through managed, customer-scoped APIs in API Management (ADR-0001), with the minimum fields. No full-case vendor plug-in. | Sec, Data, AI, App | Integration lead | 11 Mar 2027 (design in A8) |

### B. Before the pilot or go-live of the replacement
| # | Condition | Raised by | Owner | Due |
|---|---|---|---|---|
| B1 | **DPIA final.** The A11 DPIA completed and DPO advice recorded for the chosen design. | Sec, Data, AI | DPO + Customer & Commerce data owner | 30 Apr 2027 (before pilot) |
| B2 | **Evaluation.** At least 200 anonymised e-mails in German, French and Dutch; thresholds for correctness, no unauthorised commitments (such as refunds) and tone; acceptance and edit rate tracked. | AI, Data, App | Product owner + AI architect | 30 Apr 2027 (before pilot) |
| B3 | **Human in the loop and guardrails.** No auto-send; drafts labelled as AI; prompt-injection and output filters, since inbound e-mail is untrusted input; payment data masked before it reaches the model; personal data redacted from logs. | Sec, AI, Data | Platform team | 30 Apr 2027 (before pilot) |
| B4 | **AI literacy (AI Act Art. 4).** Training for all agents and team leads who use the tool. | Sec, AI | Head of Customer Service | 30 Apr 2027 (before pilot) |
| B5 | **Works council agreement.** Co-determination in Germany and consultation in Belgium completed; no individual performance monitoring; agreed use of freed capacity. | AI, Bus | Head of Customer Service + HR director | 30 Apr 2027 (before pilot) |
| B6 | **Benefits model.** Benefits in euros and KPIs (handling time, backlog, CSAT, repeat contacts) on the A7 baseline, with payback within 3 years. | Bus, AI | Head of Customer Service + Finance controller | 30 Apr 2027 (before pilot) |
| B7 | **Operations and exit.** Logs to Sentinel (SIEM) with set retention; a named run owner; an exit and deletion plan. | Sec, App | Platform team | 30 Jun 2027 (before go-live) |

### C. Later
| # | Condition | Raised by | Owner | Due |
|---|---|---|---|---|
| C1 | **Approved AI tool catalogue and recurring scans.** A catalogue of approved AI tools linked to the A6 policy, and quarterly scans for unapproved AI tools. | Sec, Data | CISO | 30 Jun 2027 (catalogue); quarterly after that |
| C2 | **Agent-assist in the enterprise reference architecture.** The agent-assist pattern folded into the reference architecture for the enterprise AI-assistant capability (GenAI assistant condition C3). | Data, AI, App | AI architect | 12 Apr 2027 (input to the C3 draft); 30 Nov 2027 (final) |
| C3 | **Benefits review.** Six months after go-live, against the B6 model. | Bus, AI | Head of Customer Service | 31 Dec 2027, or 6 months after go-live if later |

## Findings per discipline
### Security
An ongoing data incident: confidential and special-category data in a free US tool without a processor agreement, supplier assessment or transfer basis. The requested plug-in bypasses ADR-0001 and the integration platform; password sign-in; no EU region. A repeat of the SEC-2027-004 pattern. Containment now; a hard block alone drives use underground, so an approved alternative and policy are needed. Non-conformant as submitted. Do not endorse.

### Information & Data
A fifth uncontrolled copy of customer data, contrary to ADR-0003; the plug-in is the opposite of data minimisation. A local manager cannot accept this risk: Customer & Commerce owns customer data. Two *Not permitted* SIB entries breached. Build on the platform we have, with a minimal field set. Do not endorse.

### AI & Innovation
A good first back-office AI use case, minimal risk under the AI Act if a person reviews every draft, but with an Art. 4 literacy duty now and an employment risk if usage data judges agents. Inbound e-mail is untrusted input (prompt injection). Target: agent-assist in Service Cloud on our Azure OpenAI stack through the AI gateway. Proposed Microsoft 365 Copilot Chat as an Easter bridge, subject to the DPO and CISO. Do not endorse.

### Application
Reuse never tried: Service Cloud (*Invest*), the ADR-0004 platform and Copilot Studio are all in place. DraftWise would be a single-purpose silo overlapping the AI-assistant capability: *Eliminate* on arrival. Bridge with Service Cloud templates. Cost moves from customer service to IT; agree a chargeback. Do not endorse.

### Business
Real, urgent need on a critical-gap capability. The business case is unevidenced, the €54k omits single sign-on, DPIA, integration and incident cost, and 6 FTE is only cash if headcount falls, which needs the works council. A second AI tool would split the contact-centre operating model. Clear no to the tool, clear yes to the need; bridge Easter without AI. Do not endorse.

## Dissent and trade-offs

The five architects' own reviews, before the board combined them, are kept as [working papers](working-papers/2027-02-04-ai-email-drafting-tool/README.md).

- **Containment due dates (5 to 9 February) and the 72-hour clock.** *Ruling:* the earliest date each architect gave wins, because the exposure is live. Block and instruct by **5 February** (A1). On the clock: Security said "arguably running since 1 February", Data and Business set 7 February, AI 9 February, Application 12 February. Under GDPR Art. 33 the 72 hours run from when the controller becomes aware, not from when a decision is convenient. The proposal reached the board, the DPO and the CISO on 1 February 2027, so the board treats that as the latest possible awareness date: **the window has already run**. The DPO decides today and, if notifiable, notifies by 5 February with reasons for the delay (A2). If the DPO or CISO knew earlier, the earlier date applies. Vendor deletion and employee representatives stay at **19 February** (A3, A4), the date most architects gave; shadow-AI discovery at 28 February (A6).
- **The Easter bridge.** Business and Data: no AI, templates and temporary capacity. Application: Service Cloud templates. AI: Microsoft 365 Copilot Chat with enterprise data protection, if the DPO and CISO confirm. *Ruling:* **the bridge is without AI** (A5), combining the Business, Data and Application proposals. Copilot Chat is not approved as a bridge: it has no DPIA, no AI Act record and no case context, so agents would again copy and paste customer e-mails, health data included, into a chat window, which is the behaviour we are stopping. Six weeks is too short to assess it properly. It is assessed as option (d) in A8 on its merits and may be part of the answer after 18 March.
- **The return date (AI 5 March, Application 12 March, Business 18 March).** *Ruling:* **18 March 2027**, papers by 11 March. A credible options analysis, a draft DPIA and a baseline from Salesforce need about six weeks, and the Easter bridge does not depend on the return date because it is without AI. An earlier date would produce a thinner analysis without relieving the peak.
- **May DraftWise still compete in the options analysis?** Security and AI: yes, if it meets the A-conditions. Application: no, *Eliminate* on arrival. *Ruling:* **DraftWise as offered is excluded**; A8 records in one line why (US hosting until 2028, two *Not permitted* SIB entries, local accounts, training on content). It may re-enter only if the vendor **evidences, not promises,** every A12 criterion and the A13 integration pattern by 11 March 2027. In practice that rules it out before 2028, which meets the Application architect's point while keeping the board's decision based on criteria rather than on a named product.
- **Is an ADR needed to extend ADR-0004 to internal, agent-facing assistants?** Security: yes, before anything proceeds. AI: later, by November, with the reference architecture. Application and Business: an ADR or review record. *Ruling:* **yes, and before the return**, because the 18 March decision sets the pattern for every later internal assistant (P10). ADR-0004 is scoped to customer-facing assistants and does not cover this case. The AI architect drafts it with the A8 outcome (A9); the board does not write it today. The wider pattern still goes into the reference architecture (C2).
- **Duplicated condition numbers.** Each architect used their own A/B/C numbering, and the AI architect used I1 to I4 for containment. *Ruling:* one consolidated set, with containment as A-conditions (A1 to A6). Merged: the five block-and-stop conditions into A1; the four breach-and-deletion conditions into A2 and A3; the works council conditions into A4 (and B5 for the agreement); the three bridge proposals into A5; shadow-AI discovery and the acceptable-use policy into A6, with the catalogue and scans in C1; the options analyses of Security, AI, Application and Business into A8; the supplier, sign-in and EU-processing conditions into A12. Owners follow the discipline that owns the decision: the DPO for the breach decision, the CISO for blocking and supplier assessment.
- **Owner of the residual business risk.** *Ruling:* the Head of Customer Service owns the business risk of the bridge and of any interim tool, on DPO advice. A local manager or team lead cannot accept the data risk; Customer & Commerce owns the customer data (ADR-0003).
- **Compliance level with the conditions met: Compliant or Conformant.** *Ruling:* **Compliant**, as four architects said. The resubmitted option will be in line with the architecture as far as it is implemented by the pilot; full conformance depends on the B-conditions, judged at the pilot gate.

## Principle compliance and dispensations
| Principle | Status |
|---|---|
| P1 Business value first | ⚠️ Real need on a critical-gap capability; benefit rests on team-lead estimates with no baseline → A7, B6, C3 |
| P2 Reuse before buy before build | ❌ The *Standard* Azure OpenAI stack, Copilot Studio and Service Cloud options not assessed → A8 |
| P3 Data is an owned asset | ❌ Customer data copied into a vendor store outside our control, without the data owner → A2, A3, A11, B1 |
| P4 Secure and private by design | ❌ Special-category data in a US tool, no DPIA, no supplier assessment, password sign-in → A1 to A3, A11, A12, B3, B7 |
| P5 Loosely coupled through standard interfaces | ❌ Full-case plug-in bypasses ADR-0001 and AIS → A13 |
| P6 Cloud-smart, with an exit | ❌ US hosting, training on our content, no exit plan → A8, A12, B7 |
| P7 Standardise the platform | ❌ Two *Not permitted* SIB entries; a second GenAI platform → A8, A9 |
| P8 Responsible AI | ❌ Not classified, registered or evaluated; no literacy training → A10, B2, B3, B4 |
| P9 Design for operations | ⚠️ No run owner, no monitoring → B7 |
| P10 Decisions are recorded | ⚠️ The free use was an unrecorded decision; agent-assist needs a decision record → A9 |

No dispensations granted. The board does not grant a time-boxed dispensation for the DraftWise enterprise plan: the EU region does not exist, single sign-on is an add-on and health data is involved, so the gap cannot close before the Easter peak.

## Review coverage
Five disciplines reviewed: Security, Information & Data, AI & Innovation, Application and Business. **Gaps, flagged:** the Integration architect did not review; the Integration lead owns A13 and signs off the API design before 18 March. The Technology & Cloud architect did not review; hosting is on the existing ADR-0004 platform, and the TCO and capacity check in A8 should be checked by the FinOps lead. The Solution architect joins A8 to own the design for the resubmission.

*Assumptions:* Kestrel's Microsoft 365 E5 licence includes Defender for Cloud Apps, so A1, A6 and C1 need no new spend. The vendor's free terms allow training on content (not verified; A3 asks). Whether the vendor is certified under the EU-US Data Privacy Framework is unknown and treated as no. Pilot and go-live dates for the replacement are set at the return; the B dates are planning dates.

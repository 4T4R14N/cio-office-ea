# Working papers: AI e-mail drafting tool, 4 February 2027

The five architects' own reviews of the [AI e-mail drafting tool proposal](../../../proposals/ai-email-drafting-tool.md), written in parallel and **before** the chair (the governance lead) combined them into the [board's outcome](../../2027-02-04-ai-email-drafting-tool.md). None of them saw the others' reviews.

This is the board's first **Do not endorse**. Customer service agents had been using a free US AI tool for four months, pasting customer e-mails with names, addresses and sometimes health and payment details into it, and asked the board to buy licences and connect it to Salesforce.

| Architect | Working paper | Their bottom line |
|---|---|---|
| Security | [security.md](security.md) | Do not endorse. "This is an ongoing data incident, not a pilot." Treats the 72-hour breach clock as arguably already running. |
| Information & Data | [data.md](data.md) | Do not endorse. The enterprise plug-in makes things worse: the whole Salesforce case would go to the US. No dispensation, not even time-boxed. |
| AI & Innovation | [ai.md](ai.md) | Do not endorse, but bridge the Easter peak with Microsoft 365 Copilot Chat. Flags prompt injection: inbound e-mail is untrusted input. |
| Application | [application.md](application.md) | Do not endorse. DraftWise would be *Eliminate* on the day it arrived; build on the platform we already chose (ADR-0004). |
| Business | [business.md](business.md) | Do not endorse, but give the business a faster answer than the others want, or agents will find the next free tool. |

## Where they differed, and what the chair did

All five rejected the tool. They disagreed on everything around that decision.

| Question | What the architects said | Chair's ruling |
|---|---|---|
| **How fast is the breach decision?** | Security: by 5 Feb, clock arguably running since 1 Feb. Data and Business: 7 Feb. AI: 9 Feb. | The earliest date wins. The board counts awareness from 1 Feb at the latest, so the 72 hours have **already run**: the DPO decides today and notifies by 5 Feb with reasons for the delay. |
| **How to get through the Easter peak?** | Business, Data, Application: no AI; templates and temporary staff. AI: Microsoft 365 Copilot Chat, if the DPO and CISO agree. | **No AI.** Copilot Chat would mean agents again pasting customer e-mails into a chat window, the very behaviour being stopped. It is assessed properly as one of the options instead. |
| **When do they come back?** | AI: 5 March. Application: 12 March. Business: 18 March. | **18 March.** A real options analysis, a draft privacy assessment and a baseline need six weeks, and the bridge does not depend on the date. |
| **May DraftWise still compete?** | Security and AI: yes, if it meets the conditions. Application: no. | Excluded as offered. It may come back only with **evidence, not promises**, of EU hosting, no training on Kestrel data and single sign-on, which in practice rules it out before 2028. |
| **Is a decision record (ADR) needed?** | Security, AI, Application, Business: yes, ADR-0004 covers customer-facing assistants only. Data: did not ask. | Yes, before the return (A9), so the board decides on agent-facing assistants once, not tool by tool. |

## Things only one architect saw

- **Security:** this is the second supplier in a month to get Kestrel data before a security assessment.
- **Data:** the tool would create a fifth uncontrolled copy of customer data, exactly what ADR-0003 rules out.
- **AI:** if usage data were used to judge individual agents, the tool would move towards high-risk under the EU AI Act, and need works council consent in Germany.
- **Application:** the cost moves from customer service's budget to IT; agree a chargeback.
- **Business:** the claimed six FTE saving is only cash if headcount falls, which needs the works council; the real benefit is backlog and customer satisfaction.

## Why this one matters

A board that only ever says "yes, with conditions" is a rubber stamp. Here every architect said no, yet the useful work was in the details: how fast to act on the data exposure, what to offer agents instead, and how to say no to the tool while saying yes to the need. Each architect also numbered their conditions their own way (the AI architect used I1 to I4); the chair merged them into one set of 23.

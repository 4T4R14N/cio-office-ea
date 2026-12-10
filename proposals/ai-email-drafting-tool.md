# Request for Architecture Work: AI e-mail drafting tool for customer service (DEMO)

*Fictional proposal for the Kestrel demo organisation. "DraftWise" is an invented product name.*

> TOGAF Phase A input, submitted on the [Request for Architecture Work template](../templates/request-for-architecture-work.md).

- **Sponsor:** Customer service manager, Germany
- **Requested by:** Customer service team leads, Germany and Belgium
- **Date:** 2027-02-01
- **Architecture level:** Capability
- **Stakeholders affected:** Head of Customer Service, DPO, CISO, works council (Germany), customer service agents

## Problem and business goals
E-mail is 40% of contacts in Germany and Belgium. Agents write every answer by hand, in German, French and Dutch, and the e-mail backlog runs to four days in peak weeks. That hurts the One Kestrel CSAT target (7.1 → 8.0) and agent workload. The [GenAI customer assistant](genai-customer-assistant.md) answers customers in chat, but it does nothing for agents answering e-mail, and its pilot only starts in April.

## Proposed change
Buy enterprise licences for **DraftWise**, a US SaaS tool that drafts replies to customer e-mails with a large language model.

- **What is already happening:** 35 agents in Germany and Belgium have used the free version since October 2026. They copy the customer's e-mail, including name, address, order number and sometimes payment or complaint details, into DraftWise in the browser, and paste the draft back into Salesforce. Team leads report e-mail handling time down by about a third.
- **What we ask:** 120 enterprise licences, and the vendor's Salesforce plug-in so the full case (customer record, order history, previous e-mails) goes to DraftWise without copy and paste.
- The vendor hosts in the United States. It offers an EU region "on the roadmap for 2028". Its standard terms let it use customer content to improve its models unless the customer opts out on the enterprise plan.
- Sign-in with DraftWise accounts (e-mail and password); single sign-on is a paid add-on.

## Strategic fit
Supports the One Kestrel CSAT and cost-to-serve goals. The team leads see it as a quick win while the GenAI assistant is being built.

## Constraints
- Budget: €54k a year (120 licences at €30 a month, plus €10.8k for the Salesforce plug-in). Paid from the customer service operating budget; no IT budget asked.
- The team wants the licences before the Easter peak, mid-March 2027.
- The works council in Germany has not been informed.

## Expected benefits and business case
- E-mail handling time down 30%: about 6 agent FTE across Germany and Belgium, roughly €300k a year.
- Backlog under one day in peak weeks.
- Payback within the first year.

## Requirements
- Drafts in German, French and Dutch.
- Data involved: customer names, addresses, e-mail addresses, order history, complaint details; occasionally payment details and health information customers mention in complaints (for example a mobility aid in a delivery request). Classification: **Confidential, personal data**.

## Options already considered
- Writing the answers by hand, with templates: what we do today.
- The GenAI customer assistant: chat only, and not before April 2027.
- Microsoft Copilot in Outlook: not tried; agents work in Salesforce, not Outlook.

## Decisions needed from the Architecture Board
1. Approve DraftWise enterprise licences and the Salesforce plug-in.
2. Allow the free version to stay in use until the licences are in place.

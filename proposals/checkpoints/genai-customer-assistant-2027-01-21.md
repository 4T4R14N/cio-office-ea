# Checkpoint submission: GenAI customer service assistant, 21 January 2027

*Fictional project report for the Kestrel demo. It is the input for the ARB return checkpoint set in the [ARB review of 10 December 2026](../../reviews/2026-12-10-genai-customer-assistant.md). The demo moves forward in time to this date.*

- **Submitted by:** Head of Customer Service (business owner), with the Application architect and the Integration lead
- **Original request:** [GenAI customer service assistant](../genai-customer-assistant.md)
- **Asked of the board:** confirm that conditions A1–A10 are met, accept the platform choice, and sign the Architecture Contract so that the build of Phase 1 can start on 1 February 2027.

## What changed since December

The options analysis (A6) chose **option (b): Azure AI Foundry in Kestrel's own Azure tenant**, with a chat front end built by the Customer & Commerce product team in the webshop and the app. The vendor SaaS (option d) is **dropped**. Kestrel now builds and runs the assistant itself, with an implementation partner for the first 9 months.

## Status of the A-conditions

| # | Condition | Status claimed | Evidence and notes |
|---|---|---|---|
| A1 | No direct access to SAP or Salesforce; customer-scoped APIs through API Management | Met | `getOrderStatus` and `getInvoice` designed contract-first (OpenAPI 3.0) and built in the test environment of API Management. Each call validates the customer's B2C token server-side and only returns that customer's data; the assistant has no service account. `createReturn` is deferred to Phase 2 (C2). Production deployment of the APIs is planned for 1 March 2027. Signed off by the Integration lead on 14 January. |
| A2 | DPIA, threat model (OWASP Top 10 for LLMs), EU AI Act classification | Met | DPIA completed; DPO advice of 15 January is positive with **three recommendations** (shorter retention of chat transcripts for analytics, a clear opt-out to a human, and a check on free-text personal data in prompts), all accepted and planned before go-live. Threat model completed with the CISO's team. AI Act: **limited risk**; customers see a notice that they are talking to an AI (Art. 50). |
| A3 | Contract terms (no training on our data, logs at most 90 days in our tenant, DPA, exit, we own the assets) | Met | No vendor contract is needed for the platform: Microsoft's existing enterprise agreement and Data Protection Addendum apply; Azure OpenAI does not train on customer data. Logs stay in Kestrel's Log Analytics workspace, retention 90 days. The implementation partner's contract states that Kestrel owns all prompts, flows, evaluation sets and the index, and includes a DPA. |
| A4 | Vendor security assessment | Not applicable (claimed) | There is no external SaaS vendor any more. Microsoft Azure is already assessed under the NIS2 supplier programme. The implementation partner works in Kestrel's tenant with named accounts; it has **not** been assessed separately. |
| A5 | Business owner and content owner, with a review cycle | Met | Business owner: Head of Customer Service. Content owner: the Knowledge manager of customer service, with a quarterly review of the 1,200 articles and an owner per article category. |
| A6 | Options analysis with 5-year TCO, recorded as an ADR | Met | See below. The project asks the board to record the choice as an ADR. |
| A7 | Model, RAG index and logs in our tenant, EU Data Zone | Met | Azure OpenAI (EU Data Zone deployment), Azure AI Search and Log Analytics run in the Kestrel production subscription with Kestrel-managed keys. The orchestration in Azure AI Foundry is stateless; conversation state is held for the session only. |
| A8 | Cost breakdown, unit-cost target, budget alerts, token caps | Met | 5-year TCO €1.31m (see below). Unit-cost target: **€0.22 per conversation** (all-in) by month 6. Budget alerts at 80% and 100% of the monthly budget are live. Token caps per conversation and per day are configured in **test**; production follows with the production deployment. |
| A9 | Exportable front end, prompts, flows and tools; model can be swapped | Met | Prompts, flows, tool definitions and evaluation sets are kept in Kestrel's Git repository and deployed as code. The front end is Kestrel's own code. The model is selected through configuration; a test with a second model family passed the evaluation set at a lower score. |
| A10 | Technical exit plan: 6 months transition support and a named alternative | Met | Because Kestrel owns the solution, exit means replacing the platform or the partner. Named alternatives: (a) Agentforce in Service Cloud, (c) the contact-centre bot. The partner contract includes 6 months of hand-over support to Kestrel's own team. |

## Options analysis (A6)

5-year total cost of ownership, Phase 1 and Phase 2, including the implementation partner and Kestrel's own staff:

| Option | 5-year TCO | Fit with the target architecture | Main issue |
|---|---|---|---|
| (a) Agentforce in Service Cloud | €1.58m | Good for agents; customer data partly leaves our Azure tenant to the Salesforce platform | Not licensed today; licence per conversation makes cost grow with success |
| **(b) Azure AI Foundry in our tenant (chosen)** | **€1.31m** | Full: model, index and logs in our tenant; front end ours; access only through API Management | Kestrel needs AI engineering skills (partner for 9 months, two internal hires) |
| (c) Contact-centre platform bot | €0.74m | Weak: limited RAG and tool use; tied to a platform up for renewal in Q3 2027 | Does not meet the quality we need for order and invoice questions |
| (d) Vendor SaaS (original proposal) | €1.62m | Only after major changes (A1, A7, A9) | Highest cost once the conditions are priced in; vendor lock-in |

## Plan for Phase 1

- Build from 1 February 2027.
- Pilot with 10% of logged-in web traffic from 12 April 2027.
- **Go-live of Phase 1 on 15 June 2027**, well before the change freeze on 1 November.
- The existing "contact us" chat in Service Cloud messaging becomes the human-handover channel (B4, B11).

## Business case update

Benefits are unchanged in the base case: 30% deflection of simple contacts after 12 months. The rebuilt case with sensitivity at 15%, 20% and 30% (condition B5) is due before go-live. At 20% deflection the payback is 2.9 years.

## Open points the project flags itself

- Production deployment of the APIs (A1) and of the token caps (A8) is not done yet; both are planned for 1 March 2027.
- The works council has been informed; its formal advice on the change to contact-centre work is expected in March 2027.

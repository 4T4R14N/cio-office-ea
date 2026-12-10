# Proposal: GenAI customer service assistant (TEST CASE)

*Fictional proposal for the Kestrel demo organisation, used to test the ARB process.*

- **Requested by:** Head of Customer Service
- **Budget:** €450k one-off, ~€180k per year run cost
- **Desired go-live:** Q2 2027

## Problem
The contact centre handles ~60,000 contacts a month. About 40% are simple questions: order status, delivery dates, returns, invoice copies. Waiting times average 9 minutes, and satisfaction (CSAT) has fallen from 7.8 to 7.1.

## Proposed solution
A GenAI chat assistant on the website and in the customer app that:
1. Answers general questions using the knowledge base (about 1,200 articles in SharePoint).
2. Looks up order status, delivery and invoice data for logged-in customers in the CRM (Salesforce) and ERP (SAP S/4HANA).
3. Starts return requests on the customer's behalf (writes to SAP).
4. Hands over to a human agent, with a conversation summary, when it can't help or the customer asks.

## Technology (vendor proposal)
- An LLM from Azure OpenAI (hosted in the EU region), with a vendor-built chat front end and an orchestration layer that runs on the vendor's own Kubernetes cluster (vendor-hosted SaaS)
- Retrieval-augmented generation (RAG) over a copy of the SharePoint knowledge base, synchronised nightly to the vendor environment
- Direct connections from the vendor platform to the Salesforce REST API and SAP OData services, using one technical service account with broad read/write rights
- Conversation logs stored by the vendor for 24 months for "quality improvement and model tuning"
- Customer login is handled by the existing customer portal (Azure AD B2C); a session token is passed to the assistant

## Expected benefits
- 30% of contacts handled fully automatically within 12 months
- Average waiting time under 3 minutes
- Payback in 2.5 years

## Not yet worked out
- Who owns the knowledge base content and keeps it up to date
- How the quality of answers is measured
- The exit strategy if the vendor relationship ends

# ADR-0003: Customer master, identity resolution and consent are enterprise capabilities; any CDP is an activation layer

- **Status:** Proposed
- **Date:** 2026-12-10
- **Architecture domain:** Data, Application
- **Deciders:** Architecture Review Board
- **Decided by:** pending (the board decides when the ADR is accepted)
- **Consulted architects:** Information & Data, Business, Application, Security, AI & Innovation

## Context
Marketing proposed a marketing-run SaaS Customer Data Platform as the "golden customer record" ([ARB review](../reviews/2026-12-10-customer-data-platform.md)). Customer data sits in four stores today: Salesforce, the loyalty platform, marketing automation and Commerce Cloud. About 18% of profiles are duplicates, and customer data management and personalisation are both red capabilities. Strategy 2 (Kestrel Club revenue from 45% to 60%) depends on a single customer view.

Customer service (Salesforce) needs the same record, so the customer master is an enterprise object, not a marketing one. Today, consent lives in the marketing automation tool, which is rated *Tolerate* and has no enterprise owner. The roadmap puts data governance before the CDP and plans a lakehouse (2027) and a customer data product (2028). A tool-owned golden record would be a fifth copy and a second golden record, with an identity graph that is hard to exit.

The processing covers about 2.3m profiles with clickstream and AI profiling, so it needs a DPIA, and some proposed inferences touch special-category data (GDPR Art. 9).

## Decision
1. **The customer master and identity resolution are an enterprise capability** with a named **business owner in Customer & Commerce**. They provide the golden customer ID and the match and merge rules. Marketing and customer service are both consumers; Data & AI is the custodian. The capability converges on the lakehouse **customer data product** (2028).
2. **Consent and preferences come from one central consent service**, which is the single source of truth and is owned by the same business owner. Consent is moved out of marketing automation. Every consumer checks consent per purpose and per attribute before it processes or activates data.
3. **Any CDP or activation tool is a consumer and activation layer, never the system of record.** If identity resolution runs inside a tool as an interim implementation, three conditions apply: Kestrel owns the identity graph and match rules and can export them in full; the golden ID is published through our interfaces; and the capability moves to the lakehouse or a recorded decision explains why it stays.
4. **All feeds and all activation run through Azure Integration Services** (API Management, Service Bus) or the lakehouse, on contract-first, versioned interfaces. There are no vendor connectors that bypass AIS and no point-to-point feeds. This is the same pattern as [ADR-0001](ADR-0001-ai-access-to-core-systems-via-managed-apis.md) and [ADR-0002](ADR-0002-one-wms-standard-for-distribution-centres.md): consumers use our contracts, so the tools behind them can be replaced.
5. **Inference of special-category data (GDPR Art. 9), including pregnancy and health, is not permitted** in any customer-data or personalisation capability.

The product choice is decided through a time-boxed options analysis (condition A1 of the ARB review, due 12 February 2027). The options are (a) a composable CDP on the lakehouse with a reverse-ETL/activation tool, (b) extending existing tools, or (c) a standalone SaaS CDP. This ADR is accepted with that outcome, including where identity resolution physically runs, at the ARB checkpoint of 12 March 2027.

## Options considered
| Option | Pros | Cons |
|---|---|---|
| CDP as the golden record, run by marketing | Fastest for marketing; one tool | Marketing owns an enterprise object; customer service gets a second-hand copy; fifth customer store; vendor identity-graph lock-in; consent stays in a *Tolerate* tool; point-to-point feeds; against P3, P5, P6 |
| **Enterprise customer master, identity and consent with a business owner; CDP as activation layer through AIS (chosen)** | One golden record for marketing and service; consent enforced everywhere; tools are replaceable; fits the lakehouse and customer data product; supports governance | Needs a data owner and governance first; integration work through AIS; may delay the first release to February 2028 if capacity collides with WMS |
| Wait for the 2028 lakehouse customer data product before any personalisation | Cleanest target state; no interim tool | Leaves a red Strategy 2 gap open for another 18+ months; no early learning or benefit |

## Consequences
- Customer data gets one owner, one golden ID and one consent source. Marketing, the webshop, customer service and later paid media consume them.
- The CDP choice becomes a replaceable activation decision. Contracts must allow full export of profiles, the identity graph, features and scores, and pricing must not penalise dedup.
- Marketing automation and loyalty need a TIME decision (replace, shrink to a consumer, or keep) so that the number of customer stores falls.
- The customer domain is pulled forward in the 2027 data governance programme: steward, classification and retention per attribute, and data-quality KPIs including a duplicate-rate target.
- Before go-live, the consent service and the AIS interfaces must be live. This is extra work up front, and the first release may move to February 2028 if it cannot go live by 30 September 2027.
- Paid-media activation and non-sensitive life-event models are phase 2. They need a DPIA update, opt-in or another valid legal basis, and for paid media, joint-controller agreements and server-side hashed identifiers only.
- **Follow-up:**
  - record the A1 outcome and the location of identity resolution here
  - add the consent service and customer master to the application landscape
  - define the AIS customer and consent contracts
  - review convergence on the lakehouse in 2028

## Principles
Assessed against the [architecture principles](../principles/architecture-principles.md).
- **Supports:** P3 (owned data, one source of truth), P4 (privacy by design: central consent, no Art. 9 inference), P5 (loosely coupled through AIS), P6 (exit: portable identity graph), P7 (one data platform), P8 (responsible AI) and P10.
- **P1:** supported by tying personalisation to a measured, phased business case.
- **P2:** applied through the options analysis, which considers reuse of the lakehouse and existing tools before a new purchase.

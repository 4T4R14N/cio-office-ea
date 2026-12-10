# ADR-0001: AI assistants access core systems only through managed, customer-scoped APIs

- **Status:** Accepted
- **Date:** 2026-12-10
- **Architecture domain:** Application, Security
- **Deciders:** Architecture Review Board
- **Decided by:** Head of Enterprise Architecture, 2027-01-21 (approved as drafted, before the human decision gates were introduced)
- **Consulted architects:** Business, AI & Innovation, Security, Information & Data, Integration

## Context
The GenAI customer service assistant ([ARB review](../reviews/2026-12-10-genai-customer-assistant.md)) proposed direct connections from a vendor platform to SAP and Salesforce through one broad read/write service account. LLM-based systems can be manipulated through prompt injection, so their output can't be relied on to enforce authorisation. More AI and agent use cases are expected to follow.

## Decision
Every AI assistant or agent, internal or vendor-hosted, reaches core systems **only** through our API management layer:
- narrow, purpose-built, contract-first APIs (OpenAPI, versioned)
- each call authorised against the authenticated end user's identity, enforced deterministically outside the LLM
- least-privilege scopes for each operation; no broad technical accounts
- write operations are idempotent, audited, and need explicit user confirmation

## Options considered
| Option | Pros | Cons |
|---|---|---|
| Direct vendor access with a service account | Fast, cheap | Breaks least privilege, risk of data leaks or fraud through prompt injection, vendor lock-in |
| **Managed, customer-scoped APIs (chosen)** | Secure, reusable for later AI use cases, vendor can be replaced | 4–8 weeks of extra work at first |
| Replicate data to the vendor | Low latency | Unmanaged copies, data goes stale, privacy risk |

## Consequences
- The first AI use case pays for the API foundation; later use cases reuse it.
- Vendors consume our contracts, so switching vendor changes only the consumer.
- Small extra latency, which the chat response budget must allow for.
- Accepted at the [ARB return checkpoint of 21 January 2027](../reviews/2027-01-21-genai-customer-assistant-checkpoint.md): the pattern is built and proven for `getOrderStatus` and `getInvoice`; least privilege per operation behind API Management follows in condition B12.

## Principles
Assessed against the [architecture principles](../principles/architecture-principles.md).
Supports P3, P4, P5, P6 and P8.

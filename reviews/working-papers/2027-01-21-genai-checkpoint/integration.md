# Working paper: Integration Architect

**Phase G checkpoint, GenAI customer assistant, 21 January 2027.** Raw review by the [`integration-architect`](../../../.claude/agents/integration-architect.md) agent, unedited apart from this header and the list of files it read. The board's outcome is in the [checkpoint review](../../2027-01-21-genai-customer-assistant-checkpoint.md); see the [overview](README.md) for where the architects disagreed.

Condition numbers here are this architect's proposals. The chair renumbered them in the final review, so a "B12" here is not the B12 in the register.

---

**1. A-conditions (integration lens)**
- **A1: Met.** The condition is due "before build". The evidence covers it: getOrderStatus and getInvoice are contract-first (OpenAPI 3.0) and built in API Management (test), the customer token is validated server-side, the assistant has no service account, and the vendor path is gone. Deferring createReturn matches the board's own phasing (C2). Two things are missing from the evidence. First, the identity each API uses to reach SAP and Salesforce. ADR-0001 requires least privilege per operation, so a broad technical user behind API Management would only move the risk. Second, the sign-off is self-attested by the condition owner. I want the OpenAPI specs and the API Management policies in the repo for review (see B13).
- **A9: Met.** Tool definitions point to our own API contracts, so any orchestrator can consume them.
- **A10: Met (integration part).** Options (a) and (c) can consume the same API Management contracts, so an exit does not touch the integrations.
- **A4: Superseded for the platform**, but the implementation partner has not been assessed and has access to our tenant and API Management test. The Security architect should rule on this.

**2. ADR-0001: yes, move it to Accepted.** The pattern is now proven in a build. The Standards Information Base and the roadmap already cite ADR-0001 as a source, so leaving it at Proposed is inconsistent. Its wording names no particular customer login system, so it still holds after the move to Entra External ID.

**3. New or changed conditions**
- **Dispensation plus B12 (new).** Azure AD B2C is *Retire* in the Standards Information Base, and these APIs are new use of B2C tokens. I recommend a dispensation for that use, expiring when the Entra External ID cutover happens (no later than 31 Dec 2027). Exit plan:
  - token validation that accepts tokens from more than one login system (B2C and Entra External ID), set by configuration;
  - the customer number taken from a stable claim, not the login system's own object ID (those IDs change in a migration);
  - a regression test of the APIs before cutover.
  - Owner: Integration lead with the Identity programme lead. Design due 12 Apr 2027.
- **B13 (new).** One least-privilege, read-only backend identity per operation, held as a managed identity or in Key Vault. Per-customer quotas and rate limits in API Management to protect SAP. Specs published to the API catalogue (feeds C3). Owner: Integration lead. Due 1 Mar 2027, before the production deployment.
- **B4 (changed).** Bring the due date forward to the pilot start (12 Apr 2027), because live customers need a working handover. Handover goes to Service Cloud messaging as a contract-first API or event, passing a minimal context payload: customer ID, intent and transcript reference. Do not couple it to the contact-centre platform ahead of its Q3 2027 renewal. Owner: Integration lead.
- **B2 (scope).** The pen test must include broken object-level authorisation tests on the APIs: can one customer get another customer's order or invoice by changing an ID? Owner: CISO, before the pilot.
- **C5 (new).** Integration reviews the createReturn contract before the Phase 2 build. The backend link sits behind an API facade so it survives the SAP RISE migration waves and the new OMS. Publish a ReturnCreated event on Service Bus (ADR-0002). Owner: Integration lead, before the Phase 2 build. The Governance lead should settle when Phase 2 runs: the review says Q3–Q4 2027, the roadmap says 2028, and the November change freeze applies.

**4. Contract and compliance level**
Integration does not block signing the Architecture Contract now, provided the B2C dispensation is recorded. A4 and A8 (token caps only in test) are for Security and Technology to call.
- **As submitted:** Compliant if the dispensation is granted. Without it, strictly Non-conformant on the use of B2C.
- **With the remaining conditions met** (production APIs, B12, B13, B4): Conformant.

**Assumption:** I assume getOrderStatus reads from KestrelOMS and SAP. The submission does not say which backends each API uses. Please confirm.

---

*Read for this review: the [checkpoint submission](../../../proposals/checkpoints/genai-customer-assistant-2027-01-21.md), the [December review](../../2026-12-10-genai-customer-assistant.md) and, depending on the discipline, the [standards](../../../standards/standards-information-base.md), [principles](../../../principles/architecture-principles.md), [framework](../../../framework/tailored-architecture-framework.md), [ADR-0001](../../../decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md), [landscape](../../../landscape/application-landscape.md) and [roadmap](../../../roadmaps/strategic-it-roadmap-2027-2029.md).*

# Input: Security Architect

**Impact analysis of 8 February 2027: moving the Azure AD B2C exit to 30 September 2027.** Raw input from the [`security-architect`](../../../.claude/agents/security-architect.md) agent, unedited apart from this header and the list of files it read. The combined analysis is [here](../../2027-02-08-impact-b2c-exit-30-september.md).

---

**What is affected**
- **D1** (GenAI assistant contract and checkpoint review). The text "at cutover, latest 31 Dec 2027" still works. D1 simply lapses earlier. What breaks is the fallback: a slip past 1 Nov hits the freeze, and D1 then expires on 31 Dec with no cutover window left.
- **C7** (Integration lead + Identity programme lead). Due date moves from 31 Dec to the cutover date. The contract checkpoint row ("D1 expiry 2027-12-31") moves with it.
- **B18** (same owners, 12 Apr). The date stays, but B18 is now on the critical path. The regression test must run against real Entra External ID test-tenant tokens, not a mock.
- **B2 pen test** (CISO). It tested B2C tokens only. A cutover changes the issuer, the claims and the customer-number mapping, so the cross-customer authorisation (BOLA) tests must be rerun on Entra tokens before cutover. This is a new condition the scan cannot see.
- **ADR-0003 / CDP B1** (customer data owner, 30 Sep). This lands in the same window. The customer number in the login token (B18's "stable claim") must be the ADR-0003 golden ID. Consent captured at sign-up must go to the central consent service, not into Entra attributes.
- **September capacity.** CDP go/no-go is 31 Aug and its go-live 30 Sep. WMS full cutover is 15 Sep. The Black Friday load test (B8) is 1 Oct. All of these draw on the same identity team and security operations centre (SOC).

**Security risks**
- *Earlier date:* hypercare is squeezed into October, one month before Black Friday. That is the peak for account takeover and loyalty-points fraud, and the freeze blocks fixes.
- *The migration itself* (2.3m Kestrel Club members):
  - Assumption: password hashes cannot be exported, so we would need either just-in-time migration (B2C kept alive in parallel) or forced resets.
  - Forced resets invite phishing that imitates Kestrel's reset emails, and credential stuffing.
  - Members must enrol in multi-factor authentication (MFA) again.
  - Old sessions and refresh tokens stay valid during the transition.
  - Loyalty points are an easy cash-out target after an account takeover.

**What must happen, and when**
1. Migration threat model and account-takeover controls (CISO + Identity programme lead), **by 31 May**: bot and credential-stuffing protection, rate limits, alerts on new devices and on points redemption, a phishing-aware customer communication plan, and token revocation.
2. B18 tested against an Entra test tenant, **12 Apr**.
3. B2 rerun on Entra tokens (CISO), **two weeks before cutover**.
4. Go/no-go **31 Aug**, cutover **by 7 Sep**, so at least three weeks of hypercare come before 1 Oct and eight weeks before the freeze.
5. A rollback path that does not depend on renewing B2C for 12 months. Assumption: procurement checks whether a short or pro-rata extension is possible.

**Flagged by the scan but not really affected**
- Standards Information Base line 64 (Entra External ID is already *Standard*).
- The 2026-12-10 review, the proposal and the checkpoint submission (historical descriptions).
- The P7 and compliance-level rulings, and the written procedure's restatement of D1.
- The roadmap row (still 2027).
- The ArchiMate elements (no dates in them).

Only Standards Information Base line 65, C7 and the contract checkpoint row need a date change.

**Recommendation: accept with conditions.** Treat 30 Sep as the latest date for B2C to be fully switched off, not as the cutover date. Conditions: cutover by 7 Sep after a 31 Aug go/no-go; items 1–3 above met; and a fallback agreed now. If the go/no-go fails, the cutover moves after 6 Jan 2028 and the board extends D1 to 31 Mar 2028 rather than run a migration during peak. Avoiding a licence renewal does not justify a risky cutover just before Black Friday.

**For other architects:** the Integration architect owns B18/C7, the Data architect the golden-ID and consent alignment, and the governance lead the D1 fallback. The Technology architect should confirm September capacity.

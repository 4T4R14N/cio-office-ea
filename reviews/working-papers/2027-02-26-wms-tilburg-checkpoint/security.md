# WMS Tilburg checkpoint: Security Architect review

> Working paper for the [checkpoint of 26 February 2027](../../../proposals/checkpoints/wms-tilburg-2027-02-26.md), unedited, from the [`security-architect`](../../../.claude/agents/security-architect.md) agent.

**Bottom line.** Do not sign today: A8, A7 and A9 are not met as worded. The security gaps look fixable in weeks, but the remote support fix must become a contract obligation, not something the vendor "can" do.

## Safe to sign today?
**No.** The board ruled that nothing is signed until A1–A10 are met. The discount is not in the business case, so losing it doesn't worsen the submitted figures. Signing now gives up our leverage over support access and recovery time.

Ask the vendor today to extend the discount in writing. Before signing:
1. The full A8 assessment is submitted, and the support restriction and incident notification are in the contract.
2. The contract sets 4-hour recovery at all times.
3. The second line has a separate route and is ordered.

## My conditions

| Condition | Verdict | Evidence | Still needed |
|---|---|---|---|
| **A8** NIS2 supplier assessment | **Not met** | Completed 19 February, "acceptable". But A8 names four topics: EU processing has an open finding, and the submission says nothing on incident notification or network access. Supply-chain risk is only summarised. | The report on all four topics; contract clauses (S1); a named person accepting any remaining risk |
| **A7** (security side) | **Not met** | Weekend recovery time is 8 hours; A7 requires ≤4. Incident notification is not listed (an A8 topic). EU *hosting* does not stop viewing from outside the EU. | 4 hours at all times (€35k a year); S1 clauses |
| **A9** (security side) | **Not met** | Two providers share one cable duct for 300 metres: one dig, fire or act of sabotage cuts both. That is not "diverse". | A separate route, or another independent path, ordered (Technology to choose) |

**Remote support finding.** Viewing production data from outside the EU counts as access even if nothing is copied. If it includes personal data, it is probably an international transfer under GDPR (**Legal to confirm**). The 1 June restriction precedes the 30 June pilot, so the timing works if it is binding and no real data is used before then. **Duisburg already runs on this WMS and may be exposed today; the submission does not say.**

## Risks & trade-offs
- **December scope no longer safe.** Security was left out because there was "no customer data". Shipment messages probably carry names and addresses (assumption), and picking speed per employee is personal data. No privacy impact (DPIA) screening is reported.
- **Carrier hub.** It widens what the vendor handles; the submission doesn't say A8 covered it. I can't support the dispensation until it does.
- **A4 unsigned.** The quote expires on 31 March, before the 15 August decision. A January 2028 fallback could run v9 without security fixes.
- **Cost of compliance.** €35k a year pushes payback just over 3 years (about 3.1; Business to confirm).
- **Waiting** uses some of the 5 weeks contingency.

## Conditions

| # | Condition | Owner | Date |
|---|---|---|---|
| A8 (restated) | Submit the assessment on all four topics, including the carrier hub and subcontractors | CISO | 12 Mar 2027 |
| S1 (new) | Contract: EU-only support from 1 June 2027; until then no real Tilburg data; named, time-limited, logged access; incident notice within 24 hours (Legal to confirm); audit rights | Procurement + CISO | Before signing |
| S2 (new) | Confirm Duisburg's exposure; restrict it or formally accept the risk | CISO | 12 Mar 2027 |
| S3 (new) | DPIA screening, covering customer and employee data | Supply Chain Director + privacy/Legal | 12 Mar 2027 |
| S4 (new) | Test that non-EU access is blocked | CISO | 15 Jun 2027 |

A7 and A9 stand as written.

## Principles
P4 (secure and private by design): not met. P9 (design for operations): not met. P6 (cloud-smart, with an exit): exit terms are claimed; no concern.

## Compliance level
**Now:** Non-conformant. **With conditions met:** Conformant.

## Open questions
1. What data can support staff see, from which country, and can they change it?
2. Does EU-only support cost extra or reduce service hours?
3. Does the assessment cover the whole vendor, or only Tilburg?
4. If personal data is viewed, what is the legal basis for the transfer? (Legal to confirm)

**Verdict: Do not endorse signing today. Endorse with conditions once the above is met.**

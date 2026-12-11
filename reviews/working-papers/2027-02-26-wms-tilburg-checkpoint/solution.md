# WMS Tilburg checkpoint: Solution Architect review

> Working paper for the [checkpoint of 26 February 2027](../../../proposals/checkpoints/wms-tilburg-2027-02-26.md), unedited, from the [`solution-architect`](../../../.claude/agents/solution-architect.md) agent.

**Bottom line.** The Duisburg warehouse system (WMS) is deliverable and I support it, but neither of my conditions is met and the dates do not add up. Endorse with conditions: do not sign today; return on 12 March.

## Safe to sign today?
**No.** The December ruling says no contract until A1–A10 are met. €150k does not buy back a plan without slack or a fallback without support.

First:
1. Sign v9 support (A4).
2. Approve a plan with 8 weeks contingency (A5).
3. Close the other architects' open A-conditions.

Ask the vendor today to extend the discount to 31 March, but plan without it. Waiting two weeks also costs time: the build starts in March, so September gets tighter.

## My conditions

| Condition | Verdict | Evidence and what is still needed |
|---|---|---|
| **A4** v9 support, priced and signed | **Not met** | Priced at €180k, not signed. The quote expires on 31 March; the project would sign after 15 August, 4½ months too late. Needed: signature. |
| **A5** Delivery plan and assurance | **Not met** | 5 weeks contingency against ≥8. One of two key users is backfilled; the other leaves on 31 May, a month before the pilot. The delivery lead and test partner are "selected", not shown as contracted. Not stated: bounded vendor scope, capture from the external consultant, phases after the pilot. |
| **Plan dates** | **Not feasible as committed** | See below. |

**Why the dates fail**
- Three more weeks of contingency moves cutover to about 6 October. The board ruled out October, and under 4 weeks of hypercare would remain, against 6.
- The plan jumps from one zone to full cutover. It shows no phases, dress rehearsals, rollback test or 1.5x peak test (B3). The product is proven only to 1.1x.
- Without the carrier dispensation, the rebuild takes 7 weeks: more than the whole contingency.
- September is crowded. The Customer Data Platform has its go/no-go on 31 August and go-live conditions on 30 September. The Platform team also has the assistant's exit test on 30 September.
- 15 August is a Sunday; hold the go/no-go on Friday 13 August.

## Risks & trade-offs
- **Recommendation:** commit to January 2028; keep 15 September as a target, only if the go/no-go criteria are met. This gives real contingency, but makes the €180k certain and delays roughly €250k of benefits (four months, base case). The board must amend B4.
- **Alternative:** keep September and accept 5 weeks. I advise against it: 70% of online orders run through Tilburg.
- **Payback has no margin:** €2.3m / €770k is 2.99 years. Adding the €180k makes it 3.2 years; even with the discount it is 3.03.

## Conditions

| # | Condition | Owner | Due |
|---|---|---|---|
| A4 (restated) | Sign v9 support to 30 June 2028, before the WMS contract | Vendor management | 12 Mar 2027 |
| A5 (restated) | Bottom-up plan with ≥8 weeks contingency, phases and B3 tests; contracted delivery lead and test partner; bounded vendor scope; backfill for both key users; consultant's knowledge captured | Supply Chain Director | 10 Mar 2027 |
| New | Second key user's knowledge captured, and checked by a successor running a shift unaided | Supply Chain Director | 14 May 2027 |
| New | Capacity check for June and August–October across all programmes | IT portfolio management | 10 Mar 2027 |
| B4 (amended) | Commit to January 2028; September only if criteria are met; go/no-go 13 August | Steering committee | Rule 12 Mar 2027 |

## Principles
- **P1:** at risk (payback).
- **P2, P7:** resolved by choosing Duisburg's system.
- **P9:** not met (fallback, peak proof).
- **P5:** breached by the carrier hub; Integration to judge.

## Compliance level
**Now:** Non-conformant. **With conditions met:** Conformant.

## Open questions
- Where do the 5 weeks sit: before or after the go/no-go?
- Will the vendor extend the discount?
- Are backfill, the delivery lead and the test partner inside the €2.3m?
- Does January 2028 collide with an SAP migration wave?
- Can the departing key user be retained or rehired part-time?

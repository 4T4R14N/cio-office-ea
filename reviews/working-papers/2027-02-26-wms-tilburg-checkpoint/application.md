# WMS Tilburg checkpoint: Application Architect review

> Working paper for the [checkpoint of 26 February 2027](../../../proposals/checkpoints/wms-tilburg-2027-02-26.md), unedited, from the [`application-architect`](../../../.claude/agents/application-architect.md) agent.

## Bottom line
The Duisburg warehouse management system (WMS) is the right choice, but none of my three conditions is met as worded. Do not sign today; return by 19 March with the fixes below. **Verdict: Endorse with conditions.**

*Disclosure: the submission was prepared "with the Application architect", who also co-owns A1. The board should not rely on my view alone for A1.*

## Safe to sign today?
**No.** The €150k discount is 3.6% of the €4.15m five-year cost. Signing for it would remove our negotiating strength while peak capacity is unproven and the safety net is unsigned.

Before signing:
1. Peak capacity is proven, or the contract lets us leave without penalty if the test fails.
2. Extended v9 support is signed.
3. Costs are restated.
4. ADR-0002 is amended and accepted.

Ask the vendor today to extend the discount to 31 March. Waiting also costs time: three weeks could cut the 5 weeks' contingency to about 2 and make January 2028 more likely. That is why A4 comes first.

## My conditions

| Condition | Verdict | Evidence | Still needed |
|---|---|---|---|
| **A1** Fit-gap, ADR-0002 | **Not met** | Requirements add up (41+3+2=46). Nothing is recorded in ADR-0002. FlowWMS's fit-gap result, interface reuse and rollout time are not reported. Peak is tested to 1.1x; B3 needs 1.5x. | Record the full comparison and both gaps |
| **A2** 5-year TCO | **Not met** | Totals are correct (€4.15m; €5.20m) and FinOps signed. No skills cost or breakdown; only FlowWMS's figure is stated to include integrations. Signed before the integration design. | Like-for-like breakdown, re-signed |
| **A4** v9 support | **Not met** | Priced to the right date, but unsigned. The quote **expires 31 March**; the project plans to sign after 15 August. | Sign, or sign a binding fixed-price option callable after 15 August |

**Accept ADR-0002 now? Not as written.** The direction is sound, but three things must be added:
- **Gap 1 (peak):** the test result. The operations manager's objection is legitimate.
- **Gap 2 (robotics):** ADR-0002 lets a roadmap item close a gap only with a committed date; there is none. Not blocking for 2027 (robotics is C1), but record it and assess a bounded extension.
- **Carriers:** Duisburg itself uses the vendor hub, contradicting decision 3.

**Cost check.** Adding carrier rebuild (€140k), full weekend recovery (€35k × 5) and v9 support (€180k) gives **€4.65m**, still €0.55m below FlowWMS. The ranking survives unless Duisburg integrations were omitted. Payback does not: carrier rebuild and weekend recovery alone make it **3.3 years** (3.1 with the discount), above the limit of 3.

## Risks & trade-offs
- **Late fit-gap:** December's ruling says that if it runs late, "the date moves to the fallback". It finished a week late, so the board must explicitly confirm September or move to January.
- **No safety net:** without A4, a missed go/no-go means an unsupported system at peak-critical Tilburg from January 2028.
- **Lock-in:** one vendor for both centres plus its carrier hub.

## Conditions

| Condition | Owner | Due |
|---|---|---|
| Sign v9 support or binding option (A4) | Vendor management | 19 Mar 2027 |
| 1.5x peak test, or penalty-free exit if it fails before the pilot | Supply Chain Director; Procurement | 19 Mar 2027 |
| Restated TCO (A2) | FinOps | 12 Mar 2027 |
| Amend ADR-0002 (A1) | Application architect; board accepts | 19 Mar 2027 |
| Robotics: committed date or bounded extension | Solution architect | Q1 2028 (C1) |

## Principles
P1 (payback), P5 and P7 (carrier hub), P6 (exit), P9 (peak, support), P10 (ADR). P2 is now supported: we reuse.

## Compliance level
**Now:** Non-conformant. **With conditions met:** Conformant; any carrier dispensation remains a recorded, expiring exception.

## Open questions
- Do Duisburg's €2.3m include integrations?
- How did FlowWMS score on the 46 requirements?
- Who agreed the criteria: both Supply Chain and EA?
- Is €180k on top of normal v9 fees?
- The standards list already shows ADR-0002's choice as "Standard" although it is only proposed; will governance correct this?

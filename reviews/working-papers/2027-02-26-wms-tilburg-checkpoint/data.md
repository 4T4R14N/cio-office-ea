# WMS Tilburg checkpoint: Information & Data Architect review

> Working paper for the [checkpoint of 26 February 2027](../../../proposals/checkpoints/wms-tilburg-2027-02-26.md), unedited, from the [`data-architect`](../../../.claude/agents/data-architect.md) agent.

**Bottom line.** The choice of the Duisburg warehouse system (WMS) raises no data objection, but the three-year payback depends on employee monitoring that the works council opposes and that has no reported privacy assessment. Do not sign today.

## Safe to sign today?
**No.** The discount expires on 28 February; works council advice comes on 15 April. By my calculation, payback stays within three years only at a gain of at least 14.9%, or 13.7% with the discount. The discount does not fix the dependency.

Before signing:
1. The base case reaches three years **without** per-employee figures, or the works council has agreed to them.
2. Legal confirms whether works council advice or consent must come **before** signature (*Legal to confirm*).
3. The contract makes EU-only support binding and per-employee reporting off by default.

Ask the vendor to extend the discount. If it refuses, I would still wait.

## My conditions

| Condition | Verdict | Evidence and what is still needed |
|---|---|---|
| **A3** Business case | **Not met** | The 3.0 years assumes per-employee visibility, so it is not yet achievable. Baselines are claimed but no values are given; a re-run on the A6 design, as A6 requires, is not stated. Needed: a team-level case and the baseline values. |
| **A10** Works council plan | **Met**, on its wording | It asks only for an engagement plan, and one was agreed on 11 February (not attached). This is **not** agreement to monitoring. Dutch law may require *consent*, not just advice (*Legal to confirm*). See D1. |
| **A6** Integration design (stock data) | **Not met** | It says "no vendor carrier hub", and the project uses one; a requested dispensation is not a granted one. On stock: SAP as source of truth and daily reconciliation are not mentioned. That is B2, due before the pilot, so not a reason to reject today. |
| **A8** Supplier assessment (data seen) | **Met**, finding open | The assessment is done. Support outside the EU sees production data; viewing may count as a transfer (*Legal to confirm*). The vendor "can" restrict this from 1 June, which is not a commitment. See D2. |

## Risks & trade-offs
- **Privacy:** December's review assumed no customer data and did not consider employee data. Delivery names and addresses are probably in the WMS (assumption).
- **Hiding the screen is not enough:** scans still record who did what. Access, purpose and retention need limits too.
- **Duisburg:** the system is live there, so outside-EU support may already see its data.
- **Trade-off:** waiting risks €150k and squeezes the 30 June pilot. Signing risks buying a benefit Kestrel may not be allowed to use. Team-level figures lower the privacy risk, but the gain may fall below 15%.

## Conditions

| # | Condition | Owner | Due |
|---|---|---|---|
| D1 | Privacy impact assessment (DPIA) done; team-level reporting by default; per-employee only after works council agreement | Supply Chain Director + HR, with Legal | Before build and before any per-employee use |
| D2 | Contract: EU-only support by 1 June 2027; no real personal data in build or test before then; data processing agreement | Procurement + CISO | Before signature |
| A3 (restated) | Team-level case, with baseline values | Supply Chain Director | Before signature |
| B2 (restated) | Name a business owner for stock; SAP is the source of truth; agree reconciliation tolerances | Supply Chain Director + Integration lead | Before pilot, 30 June 2027 |

## Principles
- **P1:** payback not proven.
- **P3:** stock owner not named.
- **P4:** no privacy screening reported; the main breach risk, since build starts in March.

## Compliance level
**Now: Non-conformant. With conditions met: Conformant.**

## Open questions
1. What gain does team-level measurement deliver?
2. Does the works council's 15 April advice cover only monitoring, or the whole project?
3. Does Duisburg already measure per employee, and has its works council agreed?
4. Which personal data do remote support and the carrier hub see?
5. Would the vendor extend the discount past 15 April?

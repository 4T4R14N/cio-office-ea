# WMS Tilburg checkpoint: Technology & Cloud Architect review

> Working paper for the [checkpoint of 26 February 2027](../../../proposals/checkpoints/wms-tilburg-2027-02-26.md), unedited, from the [`technology-architect`](../../../.claude/agents/technology-architect.md) agent.

## Bottom line
The Duisburg system is the right platform, but two resilience conditions claimed as met are not: weekend recovery takes 8 hours instead of 4 (A7), and both network lines share one cable duct (A9). **Endorse with conditions:** do not sign today; return by 19 March 2027.

## Safe to sign today?
**No.** The board ruled that no contract is signed until A1–A10 are met. Recovery time must be bought before signature, while we can still negotiate. The €150k is a one-off 6.5% of €2.3m; Tilburg handles 70% of online orders.

**True first:**
1. The contract text promises recovery within 4 hours, every day.
2. A second network route with no shared duct is designed and ordered.
3. FinOps and Business accept the corrected payback (below).

Ask the vendor today to hold the discount until 19 March and include the 4-hour recovery. If it refuses, let the discount go.

## My conditions
| Condition | Verdict | Evidence | Still needed |
|---|---|---|---|
| **A7** SLA, recovery, hosting, exit (API part: Integration) | **Not met** | Availability 99.9%, data loss ≤15 minutes, EU hosting and 6 months' exit help meet the wording. Weekend recovery of 8 hours breaks "≤4h". Export format not stated. | 4 hours at all times (list price €35k a year); named, usable export format |
| **A9** Connectivity | **Not met** | Two providers, both ordered; SAP link survives RISE. The last 300 metres share one duct, so one digging accident cuts both: dual, but not "diverse". | Separate last-300-metre route, ordered |
| **A2** 5-year cost (run-cost side) | **Met**, refresh | €2.3m + 5 × €370k = €4.15m; FlowWMS €5.20m. Both correct; FinOps signed off. | Add recovery option; confirm line costs are included |

**Fixing A7 breaks A3.** The extra €35k cuts the run-cost saving from €140k to €105k:

| At 15% gain | Payback |
|---|---|
| As submitted (€2.3m ÷ €770k) | 2.99 years |
| With 4-hour recovery (€2.3m ÷ €735k) | **3.13 years: fails** |
| Same, with the discount (€2.15m ÷ €735k) | 2.93 years |

The Duisburg system stays about €0.9m cheaper than FlowWMS over 5 years. The discount should not be the reason to sign: it only hides a case with no margin. Business should judge A3.

## Risks & trade-offs
- **Pilot on one line:** the second arrives on 20 July, three weeks after pilot start. B5 allows this; acceptable for one zone if the v9 rollback and outage runbook are tested first.
- **Both warehouses on one vendor:** one outage could stop Tilburg and Duisburg together. The price of one standard; it makes offline picking essential.
- **Capacity:** tested to 1.1 times peak; B3 requires 1.5. Make this a vendor commitment.
- **Safety net:** the v9 support quote expires on 31 March, but signing is planned after 15 August. The January fallback would be unsupported and unpriced.

## Conditions
| Condition | Owner | Date |
|---|---|---|
| A7 restated: ≤4 hours at all times, plus export format, in the contract | Procurement | 19 Mar 2027 |
| A9 restated: physically separate route ordered; otherwise wireless backup | Platform team | Ordered 19 Mar; live before 15 Aug 2027 |
| A2 refreshed: recovery, lines and parallel running of v9 | FinOps | 12 Mar 2027 |
| New, contract: vendor supports a 1.5-times-peak test, with right to leave if it fails | Procurement | 19 Mar 2027 |
| New: outage runbook and v9 rollback tested before pilot (B5 and B3 brought forward) | Platform team + delivery lead | 25 Jun 2027 |

## Principles
- **P6 (exit):** largely met; export format open.
- **P7 (standard platform):** met by Duisburg; the carrier hub conflicts with the standards (Integration to judge).
- **P9 (operations):** not met.

## Compliance level
**Non-conformant** now; **Conformant** with conditions met.

## Open questions
1. Does "recovery" cover the whole service, with penalties?
2. Do the two warehouses share one environment?
3. Does the €510k v9 cost include datacentre charges that continue until December 2028? If so, the saving starts later.
4. Is wireless backup feasible on site? (Assumed; not surveyed.)

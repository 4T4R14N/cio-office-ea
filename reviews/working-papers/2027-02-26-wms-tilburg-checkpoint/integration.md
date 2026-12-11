# WMS Tilburg checkpoint: Integration Architect review

> Working paper for the [checkpoint of 26 February 2027](../../../proposals/checkpoints/wms-tilburg-2027-02-26.md), unedited, from the [`integration-architect`](../../../.claude/agents/integration-architect.md) agent.

## Bottom line
The design direction is right, but **A6 is not met**: the carrier hub is exactly what A6 forbids, and only the board can allow it. I recommend a **narrow dispensation that ends on 31 March 2028**, with the exit funded now.

## Safe to sign today?
**No.** A-conditions must be met before signature, and A6 is not. Before signing:
1. The board grants the dispensation.
2. A3 is confirmed on this design, including the €140k exit. By my arithmetic, payback becomes **3.2 years** (€2.44m / €770k), or just under 3.0 with the discount.
3. I see the contract clauses on APIs and the hub.

This is about two weeks' work. Ask the vendor today, in writing, to hold the discount; losing €150k is bearable, but losing negotiating power over the hub exit lasts years.

## My conditions

| Condition | Verdict | Evidence | Still needed |
|---|---|---|---|
| **A6** no direct RFC | Likely met | SAP through AIS (our integration platform), RISE-ready | Alignment with SAP migration waves |
| **A6** intraday messages, replaceable adapter | Likely met | 15-minute messages; replaceable OMS adapter | Confirm canonical contracts, and that 15 minutes suits real-time waves |
| **A6** one carrier pattern, no vendor hub | **Not met** | Submission says the opposite | Dispensation and funded exit |
| **A6** business case re-run on this design | **Not met** | Not stated; the Duisburg figure, unlike FlowWMS's, does not say it includes integrations | Confirmation in A3 |
| **A6 overall** | **Not met** | The 12 February sign-off is claimed but not attached, and cannot waive a board condition | Above |
| **A7** (API and webhook part only) | **Met on wording** | APIs, webhooks and rate limits listed, no figures | Clause text; limits supporting 1.5x peak (B3) |

## Dispensation
**Grant, as a recorded exception to A6, ADR-0002 point 3, P5 and the standards list.** Duisburg already runs this hub, so Tilburg adds volume, not a new pattern. Rebuilding takes 7 weeks against 5 weeks' contingency. The project has not shown that it cannot run in parallel.

Terms:
1. **Scope:** carrier links only, for both warehouses. No new uses.
2. **Status through our platform from the pilot:** the WMS sends shipment status by webhook to AIS. No Kestrel system reads the hub directly.
3. **Exit funded now:** €140k and a named owner; design 30 September 2027, tested build 29 February 2028, both warehouses off by 31 March 2028.
4. **Contract:** carrier agreements in Kestrel's name, configuration exportable, no hub commitment beyond March 2028.
5. **No automatic extension.** If cutover moves to January 2028, the exit collides with hypercare; the 15 August go/no-go must bring a revised exit plan to the board.

**Ruling needed:** the standards list says *Not permitted* means "never use"; the framework allows exceptions to any standard. The chair should settle which prevails.

## Risks & trade-offs
- "Temporary" becomes permanent: funding and date prevent this.
- A hub outage stops dispatch at both warehouses: needs B5/B6 cover.
- Refusing is cleaner, but threatens 15 September.
- **For Security and Data:** the hub probably handles customer delivery addresses; December assumed no customer data. Link to A8's non-EU access.

## Conditions

| Condition | Owner | Date |
|---|---|---|
| A6 restated: signed design attached; A3 re-run | Integration lead + Supply Chain Director | 12 March 2027, before signature |
| A7 restated: rate-limit, webhook and hub-exit clauses | Procurement | Before signature |
| New B: carrier status through AIS, hub monitored, manual label fallback | Integration lead | 30 June 2027 |
| New C: hub retired at both warehouses | Integration lead | 31 March 2028 |

## Principles
P5 and P7 breached without dispensation; P6 at risk (hub lock-in); P9 needs hub monitoring; P4 for Security.

## Compliance level
**Now: Non-conformant. With conditions and dispensation: Compliant; Conformant once the hub is retired.**

## Open questions
- Does €2.3m include integrations and hub fees?
- Why can't the rebuild run alongside March–June build?
- Does the hub process customer addresses, and where?
- Will the vendor hold the discount?

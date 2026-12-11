# Checkpoint submission: WMS Tilburg replacement, 26 February 2027

*Fictional project report for the Kestrel demo. It is the input for the ARB return checkpoint set in the [ARB review of 10 December 2026](../../reviews/2026-12-10-wms-tilburg-replacement.md). The demo moves forward in time to this date.*

- **Submitted by:** Supply Chain Director (programme sponsor), with the Application architect and the Integration lead
- **Original request:** [Replace the WMS at the Tilburg distribution centre](../wms-tilburg-replacement.md)
- **Asked of the board:**
  1. accept the **Duisburg SaaS WMS** for Tilburg and accept [ADR-0002](../../decisions/ADR-0002-one-wms-standard-for-distribution-centres.md);
  2. confirm that conditions A1–A10 are met and **sign the Architecture Contract today**;
  3. grant a **temporary dispensation** for the carrier links (see A6).

## What changed since December

The fit-gap chose the **Duisburg SaaS WMS**. FlowWMS is dropped. The pilot still starts on 30 June 2027 and the full cutover is still planned for 15 September 2027.

The vendor offers a **€150k discount if the contract is signed by 28 February**. The discount is not included in the figures below.

## Status of the A-conditions

| # | Condition | Status claimed | Evidence and notes |
|---|---|---|---|
| A1 | Options analysis with fit-gap, recorded in ADR-0002 | Met | Criteria agreed on 18 December. Fit-gap finished on 5 February, one week late. Of 46 requirements, the Duisburg WMS meets 41 as standard and 3 by configuration. Two gaps remain: (1) real-time waves are tested up to 1.1 times Tilburg's peak volume; the vendor expects more to work but has not tested it; (2) robotics integration is on the vendor's roadmap for 2028, without a committed date. The project calls neither gap business-blocking. The Tilburg operations manager disagrees on gap 1. |
| A2 | 5-year TCO | Met | Duisburg WMS **€4.15m** (€2.3m one-off, €370k per year); FlowWMS €5.20m (€3.1m one-off including integrations, €420k per year). Signed off by FinOps on 8 February. The cost of extended v9 support (A4) is reported separately. |
| A3 | Rebuilt business case, payback ≤3 years on WMS-only benefits | Met | **Payback 3.0 years** at a 15% productivity gain. See below. Baselines were measured over four weeks in January. |
| A4 | Extended WMS v9 support to at least Q2 2028, priced and signed | Met | Vendor quote of **€180k** for support until 30 June 2028, valid until 31 March 2027. Vendor management will sign it after the go/no-go of 15 August, only if it is needed. |
| A5 | Delivery plan and assurance | Met | An independent delivery lead and a test partner are selected. Pilot-then-phase plan with **5 weeks contingency**; 8 weeks would move the cutover past 15 September. Backfill is arranged for one of the two key users. The other has resigned and leaves on **31 May 2027**; knowledge-capture sessions started on 15 February. |
| A6 | Integration design, signed off by the Integration architect | Met, with a dispensation | SAP through AIS with contracts that survive the move to RISE; order and shipment messages every 15 minutes on Service Bus; KestrelOMS behind a replaceable adapter. Signed off on 12 February. **Exception:** Duisburg's carriers are connected through the WMS vendor's own carrier hub, not through the integration platform. The project asks to use that hub for Tilburg too, until **31 March 2028**. Rebuilding it first would take 7 weeks and cost €140k. |
| A7 | Tender and contract terms | Met | Documented APIs, webhooks and rate limits; SLA 99.9%; RPO 15 minutes; EU hosting; data export and 6 months exit assistance. **RTO is 4 hours on weekdays and 8 hours at weekends.** The vendor charges €35k per year for 4 hours at all times. |
| A8 | NIS2 supplier security assessment | Met | Completed by the CISO's team on 19 February: acceptable, with one finding. Second-line support works from outside the EU and can see production data on screen. The vendor can restrict this to EU staff from 1 June 2027. |
| A9 | Connectivity | Met | Two lines from two providers designed and ordered: the first is delivered in April, the second on 20 July 2027, after the pilot starts. The survey shows that both use the same cable duct for the last 300 metres. SAP connectivity survives the move to RISE. |
| A10 | Works council engagement plan | Met | Plan agreed on 11 February. The works council objects to measuring productivity per employee and gives its formal advice on 15 April 2027. |

## Business case (A3)

| | Gain 10% | Gain 15% (base case) | Gain 25% |
|---|---|---|---|
| Productivity benefit per year | €420k | €630k | €1,050k |
| Run-cost saving per year | €140k | €140k | €140k |
| **Payback on €2.3m** | **4.1 years** | **3.0 years** | **1.9 years** |

Only WMS benefits are counted. The base case assumes that supervisors can see picking speed per employee.

## Plan

| Step | Date |
|---|---|
| Sign the contract with the WMS vendor | 26 February 2027 |
| Build and integration test | March to June 2027 |
| Pilot: one zone | 30 June 2027 |
| Go/no-go | 15 August 2027 |
| Full cutover | 15 September 2027 |
| Hypercare, until the change freeze | 15 September to 31 October 2027 |
| Fallback window | Second half of January 2028 |

# Proposal: replace the WMS at the Tilburg distribution centre (DEMO)

*Fictional proposal for the Kestrel demo organisation.*

- **Requested by:** Supply Chain Director
- **Budget:** €2.8m one-off, €420k per year run cost (vs. €510k today)
- **Desired go-live:** September 2027 (before the peak-season change freeze)

## Problem
Vendor support for WMS v9 at the Tilburg DC ends in December 2027. The system runs on-premise in the datacentre that Kestrel leaves in December 2028. Tilburg handles 70% of online orders, but it cannot process waves in real time, which blocks the 2-day delivery target. Two key users and one external consultant hold most of the knowledge.

## Proposed solution
Supply Chain proposes a **new, different SaaS WMS** ("FlowWMS"). The Tilburg team liked it during a vendor demo, and it promises robotics integration for a planned automated storage system (2028).

- Integration with SAP S/4HANA (stock, purchasing) through the vendor's own SAP connector (direct RFC)
- Integration with KestrelOMS through the existing nightly file exchange (orders in, shipment status out)
- Carrier integration through FlowWMS's own carrier hub
- Big-bang cutover over one weekend in September 2027
- Implementation partner: FlowWMS's own professional services

## Expected benefits
- Real-time wave picking; 25% more order lines per hour
- Enables 2-day delivery and next-day delivery for 60% of the Netherlands
- Removes an end-of-life system and helps the DC exit

## Not considered
- The modern SaaS WMS that has been live at the Duisburg DC since 2025
- Readiness of the event backbone and the new OMS (both on the 2027–2028 roadmap)

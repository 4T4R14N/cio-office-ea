# Kestrel: strategic IT roadmap 2027–2029 (draft)

> **TOGAF:** this is the Architecture Roadmap (Phases E and F). The baseline is the [landscape](../landscape/) of 2026; 2027 and 2028 are **Transition Architectures**; 2029 is the **Target Architecture**. Each cell is a work package. The same roadmap is modelled as plateaus in [ArchiMate view 7](../archimate/views/07-roadmap-plateaus.md).

> Fictional demo organisation. ⛔ = change freeze, 1 November to 6 January.

| Theme | 2027 | 2028 | 2029 |
|---|---|---|---|
| **Customer & AI** | Phase 1 of the GenAI customer assistant (ARB 2026-12-10); options analysis for the AI platform; Customer Data Platform decision | Phase 2 of the assistant (returns); personalisation on the CDP | AI-assisted store staff and sales |
| **Omnichannel order & stock** | Event backbone (stock and order events); start replacing KestrelOMS | New OMS live in NL; real-time stock across channels | OMS live in BE/DE; KestrelOMS eliminated |
| **Supply chain** | WMS Tilburg replaced before vendor support ends (Dec 2027) | Demand forecasting (AI) | 2-day delivery in all three countries |
| **Data** | Data governance and data ownership; data platform (lakehouse) foundation | Data products: customer, product, stock, CO₂ | Self-service analytics |
| **Sustainability** | CSRD data model; tooling decision | CSRD reporting that can be audited | Circular-range processes |
| **Platform & DC exit** | SAP RISE decision; migration waves 1–2 | SAP and the remaining on-prem systems migrated; DC exit **December 2028** | Optimise run cost (FinOps) |
| **Security (NIS2)** | PAM, an identity programme (Entra External ID), supplier assessments | Zero-trust network segmentation | Continuous compliance |

## Critical dependencies
- **WMS Tilburg (Dec 2027)** and **DC exit (Dec 2028)** are hard deadlines. Every other initiative competes with them for capacity.
- The **event backbone** comes before the new OMS and real-time stock.
- **Data governance** comes before the CDP and personalisation.
- **API management (ADR-0001)** comes before every AI use case.

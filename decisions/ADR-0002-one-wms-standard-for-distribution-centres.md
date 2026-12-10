# ADR-0002: One WMS standard for all distribution centres, integrated through AIS

- **Status:** Proposed
- **Date:** 2026-12-10
- **Architecture domain:** Application, Technology
- **Deciders:** Architecture Review Board
- **Decided by:** pending (the board decides when the ADR is accepted)
- **Consulted architects:** Business, Application, Integration, Technology & Cloud, Solution

## Context
WMS v9 at the Tilburg DC loses vendor support in December 2027 and runs in the datacentre Kestrel leaves in December 2028. Supply Chain proposed a new SaaS WMS ("FlowWMS"), chosen from a vendor demo ([ARB review](../reviews/2026-12-10-wms-tilburg-replacement.md)). The Duisburg DC has run a modern SaaS WMS since 2025, rated *Invest* and the candidate standard, but it was not considered. A second WMS product would mean two operating models, double licences, skills and integrations, against "One Kestrel" and the IT-cost target (≤2.8% of revenue). The proposed integrations (direct RFC to SAP, a nightly file to KestrelOMS, a vendor carrier hub) would all need rework when SAP moves to RISE and the new OMS replaces KestrelOMS.

## Decision
1. The **Duisburg SaaS WMS is the default WMS for all Kestrel distribution centres**.
2. A **deviation** needs a documented, time-boxed **fit-gap** that shows a **business-blocking gap** in the standard WMS (one that cannot be closed by configuration, a roadmap item with a committed date, or a bounded extension), plus a 5-year TCO comparison. The ARB decides on it as a **dispensation** (TOGAF), and a deviation comes with a plan to converge on one WMS.
3. **All WMS integrations go through Azure Integration Services** (API Management, Service Bus): contract-first, versioned interfaces; no direct RFC or point-to-point files; intraday messages on canonical contracts; carrier status through the integration platform. This follows the same pattern as [ADR-0001](ADR-0001-ai-access-to-core-systems-via-managed-apis.md): consumers use our contracts, so the systems behind them can be replaced.

For Tilburg, the fit-gap is condition A1 of the ARB review, time-boxed to 29 January 2027. This ADR is accepted, or amended with a recorded deviation, on that outcome.

## Options considered
| Option | Pros | Cons |
|---|---|---|
| Free choice of WMS per DC | Each DC picks the best fit; quick local decisions | Two operating models, double licences, skills and integrations; no shared processes; against P2 and P7 |
| **Duisburg WMS as default, deviation only on a business-blocking gap (chosen)** | Reuse of tenant, configuration, skills and interfaces; one operating model; probably the fastest route for Tilburg; lower 5-year TCO | Tilburg-specific needs (real-time waves at volume, robotics) must be proven in a fit-gap; dependence on one vendor, mitigated by exit clauses and AIS contracts |
| Select a new WMS for both DCs | Fresh market choice | Reworks a 2025 investment that works; two migrations; does not fit the December 2027 deadline |

## Consequences
- Tilburg's replacement starts from the Duisburg WMS; FlowWMS must beat it on the fit-gap, not on a demo.
- One set of WMS skills, processes, super-users and interfaces across both DCs; carrier integration has one pattern.
- WMS interfaces built on AIS are reused when SAP moves to RISE and the new OMS replaces KestrelOMS.
- Volume and vendor concentration increase: WMS contracts must include SLA, RTO/RPO, EU hosting, data export and exit assistance, and the vendor gets a NIS2 supplier assessment.
- Follow-up: record the Tilburg fit-gap outcome here; set the Duisburg WMS to "standard" in the application landscape; robotics integration (2028) is designed contract-first on the same platform.

## Principles
Assessed against the [architecture principles](../principles/architecture-principles.md).
Supports P2 (reuse), P5 (loosely coupled via standard interfaces), P6 (exit), P7 (standardise the platform), P9 (design for operations) and P10. Supports P1 by tying the WMS choice to measured business gaps rather than a demo.

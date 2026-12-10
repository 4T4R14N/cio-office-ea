# Kestrel: stakeholder map

> Fictional demo. TOGAF **stakeholder management** (Phase A): who has a stake in the architecture, what concerns them, how we engage them, and which views answer their concerns. Roles only; no names.

## Stakeholder map

| Stakeholder | Key concerns | Power / interest | Engagement | Views that answer their concerns |
|---|---|---|---|---|
| **CEO and executive board** | One Kestrel strategy, growth, payback, risk | High / medium | Keep satisfied: quarterly roadmap update by the CIO | [Capability map](../archimate/views/01-capability-map.md), [roadmap](../archimate/views/07-roadmap-plateaus.md) |
| **Private-equity investor** | Payback within 3 years, IT cost at 2.8% of revenue | High / low | Keep satisfied, through the CFO | Business cases in proposals, [roadmap](../roadmaps/strategic-it-roadmap-2027-2029.md) |
| **CIO** | Delivering the roadmap, IT cost, DC exit, NIS2 | High / high | Manage closely: sponsor of the EA team, escalation point for the board | All views; [ARB outcomes](../reviews/) |
| **CFO** | Business cases, run cost, CSRD reporting, SAP RISE | High / high | Manage closely | [Technology and hosting](../archimate/views/03-technology-and-hosting.md), [roadmap](../archimate/views/07-roadmap-plateaus.md) |
| **CMO (marketing)** | Personalisation, Kestrel Club growth, campaign speed | High / high | Manage closely; owner of the CDP request | [Customer data target (ADR-0003)](../archimate/views/06-target-customer-data-adr-0003.md) |
| **Customer & Commerce director** | One customer view, omnichannel order and stock; business owner of the customer master | High / high | Manage closely | [Application landscape](../archimate/views/02-application-landscape-current.md), [ADR-0003 view](../archimate/views/06-target-customer-data-adr-0003.md) |
| **Head of Customer Service** | Wait times, CSAT, agent workload, AI in the contact centre | Medium / high | Keep informed; owner of the GenAI request | [GenAI target (ADR-0001)](../archimate/views/04-target-genai-assistant-adr-0001.md) |
| **Supply Chain Director** | 2-day delivery, WMS before December 2027, stock reduction | High / high | Manage closely; owner of the WMS request | [One WMS standard (ADR-0002)](../archimate/views/05-target-warehouse-adr-0002.md) |
| **Store operations director** | Store stock, click and collect, staffing | Medium / medium | Keep informed | [Capability map](../archimate/views/01-capability-map.md) |
| **CISO** | NIS2, supplier risk, identity, PAM | High / high | Manage closely; reviews every proposal through the Security architect | [Technology and hosting](../archimate/views/03-technology-and-hosting.md), [standards](../standards/standards-information-base.md) |
| **Data Protection Officer** | GDPR, DPIAs, consent, special-category data | Medium / high | Keep informed; consulted on every initiative with personal data | [ADR-0003 view](../archimate/views/06-target-customer-data-adr-0003.md) |
| **Works council (OR)** | Impact on staff, AI at work, monitoring of employees | Medium / high | Keep informed early; formal consent where the law requires it | Proposal summaries in plain language |
| **Product teams and Platform team** | Clear standards, fast decisions, reusable platforms | Medium / high | Keep informed; consulted on designs | [Standards](../standards/standards-information-base.md), all ArchiMate views |
| **Key suppliers (SAP, Salesforce, SaaS vendors)** | Contract scope, integration approach | Low / medium | Monitor; through vendor management | [Standards](../standards/standards-information-base.md), integration ADRs |

## How to use it

- Every Request for Architecture Work names its sponsor and the stakeholders it affects, using this map.
- Reviews show which stakeholders' concerns drive the conditions.
- Update the map when the organisation or the strategy changes (Phase H).

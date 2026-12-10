# Kestrel Standards Information Base

> Fictional demo. The TOGAF **Standards Information Base (SIB)**: the technology and architecture standards that solutions must follow. [P7](../principles/architecture-principles.md#p7-standardise-the-platform) refers to this list. Using a technology outside it, or one marked *Contain* or *Retire* for new work, needs a **dispensation** from the [Architecture Board](../framework/tailored-architecture-framework.md#5-dispensations). Changes go through Phase H.

**Status**

| Status | Meaning for new work |
|---|---|
| **Standard** | Use it |
| **Trial** | Use only in a pilot agreed with the board |
| **Contain** | Existing use only; no new use |
| **Retire** | Being removed; no new use, exit planned |
| **Not permitted** | Never use |

## Architecture standards

| Area | Standard | Status | Source |
|---|---|---|---|
| Architecture framework | TOGAF Standard, 10th Edition, as [tailored for Kestrel](../framework/tailored-architecture-framework.md) | Standard | Preliminary phase |
| Modelling language | ArchiMate 3.1, kept as code in [`archimate/`](../archimate/) | Standard | Preliminary phase |
| Decision records | ADRs in [`decisions/`](../decisions/), [template](../templates/adr.md) | Standard | P10 |

## Integration

| Standard | Status | Source |
|---|---|---|
| Azure Integration Services: API Management, Service Bus, Logic Apps | Standard | ADR-0001, ADR-0002, ADR-0003 |
| Contract-first APIs described in OpenAPI 3, versioned | Standard | ADR-0001 |
| Intraday messages on canonical contracts through Service Bus | Standard | ADR-0002 |
| Point-to-point file interfaces | Retire | P5, roadmap (event backbone) |
| Direct RFC or database access into core systems | Not permitted | ADR-0001, ADR-0002 |
| Vendor connectors that bypass AIS | Not permitted | ADR-0003 |

## Hosting and platforms

| Standard | Status | Source |
|---|---|---|
| Microsoft Azure, EU regions, Kestrel landing zone | Standard | P6 |
| SaaS from vendors that passed the supplier security assessment | Standard | P4, P6 |
| On-premise datacentre (hosted) | Retire (exit December 2028) | Roadmap |
| SAP S/4HANA on RISE | Standard (decision 2027) | Roadmap |

## Applications per capability

| Capability | Standard | Status | Source |
|---|---|---|---|
| Warehouse management | SaaS WMS (Duisburg) | Standard | ADR-0002 |
| Warehouse management | WMS v9 (Tilburg) | Retire (December 2027) | ADR-0002 |
| CRM and customer service | Salesforce Service Cloud | Standard | Landscape |
| Webshop and app | Salesforce Commerce Cloud | Standard | Landscape |
| Order management | KestrelOMS | Retire (2029) | Roadmap |
| Customer master and consent | Enterprise customer master and central consent service (product open) | Standard (pattern) | ADR-0003 |
| Customer data activation | CDP as activation layer only (product open) | Trial, pending options analysis | ADR-0003 |
| Data and analytics | Data platform (lakehouse) | Standard (foundation 2027) | Roadmap |
| Data and analytics | SQL Server data warehouse | Contain (move to lakehouse) | Landscape |
| Reporting | Power BI | Standard | Landscape |
| CSRD reporting | Excel and SharePoint | Retire | Landscape |

## Identity, security and AI

| Standard | Status | Source |
|---|---|---|
| Entra ID for employees | Standard | Landscape |
| Entra External ID for customers | Standard | Roadmap |
| Azure AD B2C | Retire (move to Entra External ID); dispensation D1 for the GenAI assistant's APIs until the cutover, at the latest 31 Dec 2027 | Landscape, [GenAI checkpoint](../reviews/2027-01-21-genai-customer-assistant-checkpoint.md) |
| Microsoft Defender and Sentinel, managed SOC | Standard | Landscape |
| Privileged access management (product open) | Standard (2027) | Roadmap (NIS2) |
| Azure OpenAI and AI Search in Kestrel's tenant, EU Data Zone | Standard for GenAI | ADR-0001 |
| Copilot Studio (M365 E5) | Trial | Landscape |
| Vendor-hosted models with Kestrel data outside Kestrel's tenant | Not permitted | ADR-0001 |

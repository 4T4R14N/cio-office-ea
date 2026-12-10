# Kestrel: application landscape

> Fictional demo organisation. The product names stand for typical market solutions; licences and contracts are invented.
> TIME: **T**olerate · **I**nvest · **M**igrate · **E**liminate

| Application | Capability | Type / hosting | Owner (domain) | TIME | Notes |
|---|---|---|---|---|---|
| SAP S/4HANA (2022) | Finance, procurement, stock (central) | Package, on-prem DC | Finance & HR | **M** | Move to RISE/cloud before the DC exit in 2028 |
| Salesforce Sales & Service Cloud | Customer service, B2B sales | SaaS | Customer & Commerce | **I** | Licence includes Service Cloud messaging; Agentforce not licensed |
| Salesforce Commerce Cloud | Webshop & app back end | SaaS | Customer & Commerce | **I** | Platform for the NL/BE/DE webshops |
| "KestrelOMS" | Order management | Custom (.NET), on-prem | Customer & Commerce | **E** | 15 years old; nightly stock sync; key-person dependency |
| Manhattan-style WMS v9 | Warehouse management, Tilburg DC | Package, on-prem | Supply Chain | **E** | Vendor support ends Dec 2027 |
| Modern SaaS WMS | Warehouse management, Duisburg DC | SaaS | Supply Chain | **I** | Live since 2025; candidate standard |
| Retail POS suite | Store sales | Package, store servers + cloud | Store | **T** | Contract runs to 2029 |
| Loyalty platform | Kestrel Club | SaaS (niche vendor) | Customer & Commerce | **T** | Weak APIs; its own customer database |
| Marketing automation | Campaigns, e-mail | SaaS | Customer & Commerce | **T** | Its own customer database |
| PIM | Product information | SaaS | Product & Assortment | **I** | |
| Workforce management | Store scheduling | SaaS | Store | **T** | |
| SAP SuccessFactors | HR | SaaS | Finance & HR | **T** | |
| SharePoint / M365 | Knowledge, collaboration | SaaS | Platform | **I** | Copilot Studio licensed (E5); M365 Copilot piloting with 200 users |
| Contact-centre platform (CCaaS) | Telephony, chat routing | SaaS | Customer & Commerce | **T** | Has a native bot, not in use; contract renewal in Q3 2027 |
| Azure AD B2C | Customer login (web/app) | SaaS | Platform | **M** | Moving to Entra External ID |
| Data warehouse (SQL Server) | BI | On-prem | Data & AI | **M** | Power BI on top; no data platform |
| Excel + SharePoint | CSRD reporting | n/a | Finance | **E** | Can't be audited |

## Integration
- Mostly **point-to-point** and **nightly batch**, about 140 interfaces, 60% of them file-based.
- An **Azure Integration Services** platform (API Management, Service Bus, Logic Apps) has been in place since 2025, but only about 15% of interfaces use it so far.
- No event backbone yet. Stock and order changes are not published as events.

## Technology
- **On-premise datacentre** (hosted by a local provider, contract ends Dec 2028): SAP, KestrelOMS, the WMS v9 and the data warehouse.
- **Azure** (strategic cloud, EU regions): landing zone in place since 2024, managed by the Platform team.
- **Workplace:** M365 E5, Intune, Entra ID.
- **Security:** Microsoft Defender/Sentinel SIEM, a managed SOC, no PAM tooling yet.

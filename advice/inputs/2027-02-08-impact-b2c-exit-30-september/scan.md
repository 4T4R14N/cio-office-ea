# Impact finder: Azure AD B2C, B2C, Entra External ID, dispensation D1

Candidates only: every place in the repository that mentions the terms. The architects judge the impact.

## Standards (2): the status of the technology

- `standards/standards-information-base.md:64` | Entra External ID for customers | Standard | Roadmap |
- `standards/standards-information-base.md:65` | Azure AD B2C | Retire (move to Entra External ID); dispensation D1 for the GenAI assistant's APIs until the cutover, at the latest 31 Dec 2027 | Landscape, G…

## Architecture Contracts (5): commitments a delivery owner signed

- `contracts/2027-01-21-genai-customer-assistant.md:23` - Standards: from the Standards Information Base: Azure OpenAI and AI Search in Kestrel's tenant (Standard), Azure Integration Services / API Management, Entra…
- `contracts/2027-01-21-genai-customer-assistant.md:65` | B18 | B2C dispensation exit design | Integration lead + Identity programme lead | 12 Apr 2027 | Open |
- `contracts/2027-01-21-genai-customer-assistant.md:80` | C7 | B2C dispensation closed at Entra External ID cutover | Integration lead + Identity programme lead | 31 Dec 2027 | Open |
- `contracts/2027-01-21-genai-customer-assistant.md:83` **D1 — Azure AD B2C tokens (P7; SIB status *Retire*).** The assistant's APIs (`getOrderStatus`, `getInvoice`, handover) may validate Azure AD B2C customer toke…
- `contracts/2027-01-21-genai-customer-assistant.md:101` | Dispensation D1 expiry | 2027-12-31 | Conformant, D1 closed |

## ARB reviews (14): conditions, dispensations and rulings

- `reviews/2026-12-10-genai-customer-assistant.md:36` | A1 | **No direct access from the vendor to SAP or Salesforce.** All access goes through our API management, using narrow contract-first APIs (getOrderStatus,…
- `reviews/2027-01-21-genai-customer-assistant-checkpoint.md:23` All six are small, document-level fixes and can close in a week. The board also grants a **time-limited dispensation** for the new use of Azure AD B2C tokens (…
- `reviews/2027-01-21-genai-customer-assistant-checkpoint.md:69` | B18 | **B2C dispensation exit design.** Token validation independent of the login provider; customer number taken from a stable claim; an API regression test…
- `reviews/2027-01-21-genai-customer-assistant-checkpoint.md:79` | C7 | **B2C dispensation closed.** The APIs accept Entra External ID tokens and pass the B18 regression test at cutover; the dispensation lapses. | Int | Inte…
- `reviews/2027-01-21-genai-customer-assistant-checkpoint.md:83` A1 and A9 met; ADR-0001 proven in practice and should be Accepted. B2C tokens are new use of a *Retire* standard: dispensation needed. Least privilege behind A…
- `reviews/2027-01-21-genai-customer-assistant-checkpoint.md:101` - **Compliance level as submitted: Compliant (AI, Application, Technology) or Non-conformant (Security, Integration without dispensation).** *Ruling: Non-confo…
- `reviews/2027-01-21-genai-customer-assistant-checkpoint.md:109` - **Azure AD B2C dispensation.** *Ruling: granted* (see below). Blocking the APIs until Entra External ID is live would stall Phase 1 for an identity change ou…
- `reviews/2027-01-21-genai-customer-assistant-checkpoint.md:123` | P7 Standardise the platform | ⚠️ B2C token use under dispensation; Foundry added to the SIB as *Trial* → B19, C7 |
- `reviews/2027-01-21-genai-customer-assistant-checkpoint.md:128` **Dispensation D1 — Azure AD B2C tokens for the assistant's APIs (P7, SIB: Azure AD B2C is *Retire*).**
- `reviews/2027-01-21-genai-customer-assistant-checkpoint.md:129` - **Scope:** `getOrderStatus`, `getInvoice` and the handover API (B4) may validate Azure AD B2C customer tokens. No other new B2C use.
- `reviews/2027-01-21-genai-customer-assistant-checkpoint.md:130` - **Reason:** Entra External ID, the *Standard*, is not live yet; the identity programme runs in 2027.
- `reviews/2027-01-21-genai-customer-assistant-checkpoint.md:131` - **Expiry:** at the Entra External ID cutover, and **at the latest 31 December 2027**. At expiry the APIs are compliant or the initiative returns to the board.
- `reviews/2027-01-29-genai-customer-assistant-written-procedure.md:78` | P7 Standardise the platform | ⚠️ B2C token use under dispensation D1; Foundry to the SIB as *Trial* → B19, B18, C7 |
- `reviews/2027-01-29-genai-customer-assistant-written-procedure.md:83` **Dispensation D1 — Azure AD B2C tokens for the assistant's APIs (P7, SIB: *Retire*)** stays in force as granted at the return checkpoint: scope `getOrderStatu…

## Roadmap (1): planned dates

- `roadmaps/strategic-it-roadmap-2027-2029.md:15` | **Security (NIS2)** | PAM, an identity programme (Entra External ID), supplier assessments | Zero-trust network segmentation | Continuous compliance |

## Landscape (1): where it runs today

- `landscape/application-landscape.md:22` | Azure AD B2C | Customer login (web/app) | SaaS | Platform | **M** | Moving to Entra External ID |

## Proposals (2): initiatives that plan to use it

- `proposals/genai-customer-assistant.md:24` - Customer login is handled by the existing customer portal (Azure AD B2C); a session token is passed to the assistant
- `proposals/checkpoints/genai-customer-assistant-2027-01-21.md:17` | A1 | No direct access to SAP or Salesforce; customer-scoped APIs through API Management | Met | `getOrderStatus` and `getInvoice` designed contract-first (Op…

## ArchiMate model (6): elements and relations in the model

- `archimate/model.py:97` ("app-b2c", "Azure AD B2C", "Migrate", "SaaS", "Platform", "Moves to Entra External ID"),
- `archimate/model.py:125` el("app-entra-ext", "ApplicationComponent", "Entra External ID", Hosting="SaaS", State="target")
- `archimate/model.py:167` "app-b2c": ["Identity & access"], "app-dwh": ["BI & reporting"],
- `archimate/model.py:192` rel("Serving", "app-b2c", "app-sfcc", "customer login", "current")
- `archimate/model.py:250` "Data governance + lakehouse foundation", "CDP decision", "SAP RISE decision", "PAM + Entra External ID"],
- `archimate/model.py:292` ("#Store, Product, Data, Platform", ["app-pos", "app-wfm", "app-pim", "app-dwh", "app-b2c",

## Open ARB conditions (2): work already owed

| Review | Id | Condition | Owner | Due |
|---|---|---|---|---|
| 2027-01-21-genai-customer-assistant-checkpoint | B18 | B2C dispensation exit design | Integration lead + Identity programme lead | 2027-04-12 |
| 2027-01-21-genai-customer-assistant-checkpoint | C7 | B2C dispensation closed | Integration lead + Identity programme lead | 2027-12-31 |

*31 mentions in records and 2 open conditions.*

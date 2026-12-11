# Architecture decisions

Significant choices become an *Architecture Decision Record* (ADR). Together they set one line: reach core systems only through managed interfaces, use one standard platform per capability, and give core data one owner for the whole company.

| ADR | Decision |
|---|---|
| [ADR-0001](ADR-0001-ai-access-to-core-systems-via-managed-apis.md) | AI assistants reach core systems only through managed, customer-scoped APIs |
| [ADR-0002](ADR-0002-one-wms-standard-for-distribution-centres.md) | One WMS standard for all distribution centres, integrated through Azure Integration Services |
| [ADR-0003](ADR-0003-enterprise-customer-master-and-consent.md) | Customer master, identity resolution and consent are enterprise capabilities; any CDP is only an activation layer |
| [ADR-0004](ADR-0004-azure-ai-foundry-for-customer-facing-genai-assistants.md) | Customer-facing GenAI assistants run on Azure AI Foundry in Kestrel's tenant; Copilot Studio stays for internal low-code use |

Each record gives the decision, the options that were considered and the [principles](../principles/architecture-principles.md) behind it. Its status says whether it is *Proposed* or *Accepted*.

# Target: GenAI assistant through managed APIs (ADR-0001)

> Generated from [`archimate/model.py`](../model.py) by `generate.py`. Edit the model, not this file. Fictional demo (Kestrel Home & Living).

ADR-0001: every AI assistant reaches core systems only through API Management, with customer-scoped, least-privilege APIs. Model, index and logs stay in Kestrel's Azure tenant; the vendor layer is stateless and replaceable.

```mermaid
flowchart TB
  ba_service["Customer service agents"]
  ba_customer["Customer"]
  as_self_service(["Customer self-service chat (orders, invoices)"])
  app_m365["SharePoint / M365"]
  app_llm["LLM + RAG index (Kestrel Azure tenant)"]
  app_genai["Kestrel customer assistant (Azure AI Foundry orchestration)"]
  app_entra_ext["Entra External ID"]
  subgraph app_apim["API Management"]
    direction TB
    as_customer_apis(["Customer-scoped APIs"])
  end
  app_sf_service["Salesforce Service Cloud"]
  app_sap["SAP S/4HANA"]
  app_genai -.->|"realises"| as_self_service
  as_self_service --> ba_customer
  app_entra_ext -->|"customer identity"| app_genai
  app_llm -->|"model + knowledge"| app_genai
  as_customer_apis -->|"only route in"| app_genai
  app_apim -.->|"orders, invoices (read)"| app_sap
  app_apim -.->|"cases"| app_sf_service
  app_genai -.->|"handover to agent"| app_sf_service
  app_sf_service --> ba_service
  app_m365 -.->|"knowledge articles"| app_llm
  ba_customer ~~~ as_self_service
  as_self_service ~~~ app_entra_ext
  app_entra_ext ~~~ app_apim
  app_apim ~~~ app_sap
  style ba_service fill:#FFFFB5,stroke:#555,color:#000
  style ba_customer fill:#FFFFB5,stroke:#555,color:#000
  style as_self_service fill:#B5FFFF,stroke:#555,color:#000
  style app_m365 fill:#B5FFFF,stroke:#555,color:#000
  style app_llm fill:#B5FFFF,stroke:#555,color:#000
  style app_genai fill:#B5FFFF,stroke:#555,color:#000
  style app_entra_ext fill:#B5FFFF,stroke:#555,color:#000
  style as_customer_apis fill:#B5FFFF,stroke:#555,color:#000
  style app_apim fill:#B5FFFF,stroke:#888,color:#000
  style app_sf_service fill:#B5FFFF,stroke:#555,color:#000
  style app_sap fill:#B5FFFF,stroke:#555,color:#000
```

**Legend.** Colours follow the ArchiMate layers: strategy (beige), business (yellow), application (blue), technology (green), implementation (pink and light green). Rectangles are components or actors, rounded boxes are services, cylinders are data, double-edged boxes are nodes or facilities. Solid arrow = serves, dashed arrow = flow or realises, thick arrow = triggers, plain line = association.

*11 elements, 10 relationships in this view. Open [kestrel.archimate.xml](../kestrel.archimate.xml) in Archi for the full model.*

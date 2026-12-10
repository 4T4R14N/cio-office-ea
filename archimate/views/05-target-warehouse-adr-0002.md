# Target: one WMS standard through AIS (ADR-0002)

> Generated from [`archimate/model.py`](../model.py) by `generate.py`. Edit the model, not this file. Fictional demo (Kestrel Home & Living).

ADR-0002: the Duisburg SaaS WMS is the default for all DCs. Every WMS integration runs through AIS on intraday, contract-first messages: no direct RFC, no nightly file. KestrelOMS sits behind an adapter that is re-pointed to the new OMS in 2028.

```mermaid
flowchart TB
  ba_supply["Supply Chain"]
  fac_duisburg[["Duisburg DC"]]
  fac_tilburg[["Tilburg DC"]]
  as_wms_contracts(["Canonical order #amp; shipment messages"])
  app_wms_saas["SaaS WMS (Duisburg)"]
  app_wms_v9["WMS v9 (Tilburg)"]
  app_carrier_apis["Carrier platforms"]
  subgraph app_ais["Azure Integration Services"]
    direction TB
    app_apim["API Management"]
    app_servicebus["Service Bus"]
  end
  app_sap["SAP S/4HANA"]
  app_new_oms["New OMS (2028)"]
  app_oms["KestrelOMS"]
  fac_duisburg ---|"uses (live 2025)"| app_wms_saas
  fac_tilburg ---|"uses (by Dec 2027)"| app_wms_saas
  fac_tilburg ---|"retire Dec 2027"| app_wms_v9
  app_servicebus -.->|"realises"| as_wms_contracts
  as_wms_contracts -->|"intraday"| app_wms_saas
  app_oms -.->|"orders (adapter)"| app_servicebus
  app_new_oms -.->|"orders (2028)"| app_servicebus
  app_servicebus -.->|"goods movements (RISE-ready)"| app_sap
  app_carrier_apis -.->|"carrier status"| app_apim
  app_wms_saas --> ba_supply
  fac_tilburg ~~~ app_wms_v9
  fac_duisburg ~~~ app_wms_saas
  ba_supply ~~~ as_wms_contracts
  app_wms_v9 ~~~ app_ais
  app_wms_saas ~~~ app_carrier_apis
  app_ais ~~~ app_oms
  app_carrier_apis ~~~ app_new_oms
  style ba_supply fill:#FFFFB5,stroke:#555,color:#000
  style fac_duisburg fill:#C9E7B7,stroke:#555,color:#000
  style fac_tilburg fill:#C9E7B7,stroke:#555,color:#000
  style as_wms_contracts fill:#B5FFFF,stroke:#555,color:#000
  style app_wms_saas fill:#B5FFFF,stroke:#555,color:#000
  style app_wms_v9 fill:#B5FFFF,stroke:#555,color:#000
  style app_carrier_apis fill:#B5FFFF,stroke:#555,color:#000
  style app_apim fill:#B5FFFF,stroke:#555,color:#000
  style app_servicebus fill:#B5FFFF,stroke:#555,color:#000
  style app_ais fill:#B5FFFF,stroke:#888,color:#000
  style app_sap fill:#B5FFFF,stroke:#555,color:#000
  style app_new_oms fill:#B5FFFF,stroke:#555,color:#000
  style app_oms fill:#B5FFFF,stroke:#555,color:#000
```

**Legend.** Colours follow the ArchiMate layers: strategy (beige), business (yellow), application (blue), technology (green), implementation (pink and light green). Rectangles are components or actors, rounded boxes are services, cylinders are data, double-edged boxes are nodes or facilities. Solid arrow = serves, dashed arrow = flow or realises, thick arrow = triggers, plain line = association.

*13 elements, 10 relationships in this view. Open [kestrel.archimate.xml](../kestrel.archimate.xml) in Archi for the full model.*

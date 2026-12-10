# Technology and hosting (current)

> Generated from [`archimate/model.py`](../model.py) by `generate.py`. Edit the model, not this file. Fictional demo (Kestrel Home & Living).

Where the applications run. The on-prem datacentre contract ends December 2028 (hard deadline); SAP, KestrelOMS, WMS v9 and the data warehouse must move first. Other SaaS applications are hosted in the vendors' clouds (not all drawn).

```mermaid
flowchart TB
  app_pos["Retail POS suite"]
  app_ais["Azure Integration Services"]
  app_dwh["Data warehouse"]
  app_wms_v9["WMS v9 (Tilburg)"]
  app_oms["KestrelOMS"]
  app_sap["SAP S/4HANA"]
  node_saas[["SaaS vendors' clouds"]]
  node_stores[["Store servers (68 stores)"]]
  node_azure[["Azure landing zone (EU regions)"]]
  node_onprem[["On-prem datacentre (hosted, ends Dec 2028)"]]
  ts_security(["Defender / Sentinel + managed SOC"])
  ts_m365(["Workplace: M365 E5, Intune, Entra ID"])
  node_onprem -->|"hosts"| app_sap
  node_onprem -->|"hosts"| app_oms
  node_onprem -->|"hosts"| app_wms_v9
  node_stores -->|"hosts"| app_pos
  node_onprem -->|"hosts"| app_dwh
  node_azure -->|"hosts"| app_ais
  node_azure -.->|"realises"| ts_security
  node_saas -.->|"realises"| ts_m365
  app_sap ~~~ node_onprem
  app_oms ~~~ node_azure
  app_wms_v9 ~~~ node_stores
  app_dwh ~~~ node_saas
  node_onprem ~~~ ts_m365
  node_azure ~~~ ts_security
  style app_pos fill:#B5FFFF,stroke:#555,color:#000
  style app_ais fill:#B5FFFF,stroke:#555,color:#000
  style app_dwh fill:#B5FFFF,stroke:#555,color:#000
  style app_wms_v9 fill:#B5FFFF,stroke:#555,color:#000
  style app_oms fill:#B5FFFF,stroke:#555,color:#000
  style app_sap fill:#B5FFFF,stroke:#555,color:#000
  style node_saas fill:#C9E7B7,stroke:#555,color:#000
  style node_stores fill:#C9E7B7,stroke:#555,color:#000
  style node_azure fill:#C9E7B7,stroke:#555,color:#000
  style node_onprem fill:#C9E7B7,stroke:#555,color:#000
  style ts_security fill:#C9E7B7,stroke:#555,color:#000
  style ts_m365 fill:#C9E7B7,stroke:#555,color:#000
```

**Legend.** Colours follow the ArchiMate layers: strategy (beige), business (yellow), application (blue), technology (green), implementation (pink and light green). Rectangles are components or actors, rounded boxes are services, cylinders are data, double-edged boxes are nodes or facilities. Solid arrow = serves, dashed arrow = flow or realises, thick arrow = triggers, plain line = association.

*12 elements, 8 relationships in this view. Open [kestrel.archimate.xml](../kestrel.archimate.xml) in Archi for the full model.*

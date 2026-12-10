# Roadmap 2027-2029 (plateaus and work packages)

> Generated from [`archimate/model.py`](../model.py) by `generate.py`. Edit the model, not this file. Fictional demo (Kestrel Home & Living).

Implementation and migration view of the strategic IT roadmap. Hard deadlines: WMS Tilburg (December 2027) and the DC exit (December 2028).

```mermaid
flowchart LR
  subgraph pl_2029["2029: One Kestrel"]
    direction TB
    wp_2029_1("AI-assisted store staff")
    wp_2029_2("OMS live in BE/DE; KestrelOMS eliminated")
    wp_2029_3("2-day delivery in 3 countries")
    wp_2029_4("Self-service analytics")
    wp_2029_5("FinOps optimisation")
  end
  subgraph pl_2028["2028: DC exit and real-time"]
    direction TB
    wp_2028_1("Assistant phase 2 (returns)")
    wp_2028_2("New OMS live in NL")
    wp_2028_3("Demand forecasting (AI)")
    wp_2028_4("Data products: customer, product, stock, CO2")
    wp_2028_5("Auditable CSRD reporting")
    wp_2028_6("SAP migrated; DC exit (Dec)")
    wp_2028_7("Zero-trust segmentation")
  end
  subgraph pl_2027["2027: foundations"]
    direction TB
    wp_2027_1("GenAI assistant phase 1")
    wp_2027_2("Event backbone")
    wp_2027_3("WMS Tilburg replaced (Dec)")
    wp_2027_4("Data governance + lakehouse foundation")
    wp_2027_5("CDP decision")
    wp_2027_6("SAP RISE decision")
    wp_2027_7("PAM + Entra External ID")
  end
  pl_2026["Baseline 2026"]
  pl_2026 ==> pl_2027
  pl_2027 ==> pl_2028
  pl_2028 ==> pl_2029
  wp_2029_1 ~~~ wp_2029_2
  wp_2029_2 ~~~ wp_2029_3
  wp_2029_3 ~~~ wp_2029_4
  wp_2029_4 ~~~ wp_2029_5
  wp_2028_1 ~~~ wp_2028_2
  wp_2028_2 ~~~ wp_2028_3
  wp_2028_3 ~~~ wp_2028_4
  wp_2028_4 ~~~ wp_2028_5
  wp_2028_5 ~~~ wp_2028_6
  wp_2028_6 ~~~ wp_2028_7
  wp_2027_1 ~~~ wp_2027_2
  wp_2027_2 ~~~ wp_2027_3
  wp_2027_3 ~~~ wp_2027_4
  wp_2027_4 ~~~ wp_2027_5
  wp_2027_5 ~~~ wp_2027_6
  wp_2027_6 ~~~ wp_2027_7
  style wp_2029_1 fill:#FFE0E0,stroke:#555,color:#000
  style wp_2029_2 fill:#FFE0E0,stroke:#555,color:#000
  style wp_2029_3 fill:#FFE0E0,stroke:#555,color:#000
  style wp_2029_4 fill:#FFE0E0,stroke:#555,color:#000
  style wp_2029_5 fill:#FFE0E0,stroke:#555,color:#000
  style pl_2029 fill:#E0FFE0,stroke:#888,color:#000
  style wp_2028_1 fill:#FFE0E0,stroke:#555,color:#000
  style wp_2028_2 fill:#FFE0E0,stroke:#555,color:#000
  style wp_2028_3 fill:#FFE0E0,stroke:#555,color:#000
  style wp_2028_4 fill:#FFE0E0,stroke:#555,color:#000
  style wp_2028_5 fill:#FFE0E0,stroke:#555,color:#000
  style wp_2028_6 fill:#FFE0E0,stroke:#555,color:#000
  style wp_2028_7 fill:#FFE0E0,stroke:#555,color:#000
  style pl_2028 fill:#E0FFE0,stroke:#888,color:#000
  style wp_2027_1 fill:#FFE0E0,stroke:#555,color:#000
  style wp_2027_2 fill:#FFE0E0,stroke:#555,color:#000
  style wp_2027_3 fill:#FFE0E0,stroke:#555,color:#000
  style wp_2027_4 fill:#FFE0E0,stroke:#555,color:#000
  style wp_2027_5 fill:#FFE0E0,stroke:#555,color:#000
  style wp_2027_6 fill:#FFE0E0,stroke:#555,color:#000
  style wp_2027_7 fill:#FFE0E0,stroke:#555,color:#000
  style pl_2027 fill:#E0FFE0,stroke:#888,color:#000
  style pl_2026 fill:#E0FFE0,stroke:#555,color:#000
```

**Legend.** Colours follow the ArchiMate layers: strategy (beige), business (yellow), application (blue), technology (green), implementation (pink and light green). Rectangles are components or actors, rounded boxes are services, cylinders are data, double-edged boxes are nodes or facilities. Solid arrow = serves, dashed arrow = flow or realises, thick arrow = triggers, plain line = association.

*23 elements, 3 relationships in this view. Open [kestrel.archimate.xml](../kestrel.archimate.xml) in Archi for the full model.*

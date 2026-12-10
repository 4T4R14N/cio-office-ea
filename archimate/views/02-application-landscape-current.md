# Application landscape and key flows (current)

> Generated from [`archimate/model.py`](../model.py) by `generate.py`. Edit the model, not this file. Fictional demo (Kestrel Home & Living).

Application cooperation view. Label suffix is the TIME rating (Tolerate, Invest, Migrate, Eliminate). Key flows only: about 140 interfaces exist, 60% file-based, 15% on AIS.

```mermaid
flowchart TB
  subgraph g_Finance___HR["Finance #amp; HR"]
    direction TB
    app_sap["SAP S/4HANA<br/><i>Migrate</i>"]
    app_successfactors["SAP SuccessFactors<br/><i>Tolerate</i>"]
    app_csrd_excel["CSRD in Excel<br/><i>Eliminate</i>"]
  end
  subgraph g_Customer___Commerce["Customer #amp; Commerce"]
    direction TB
    app_sfcc["Salesforce Commerce Cloud<br/><i>Invest</i>"]
    app_sf_service["Salesforce Service Cloud<br/><i>Invest</i>"]
    app_ccaas["Contact-centre platform<br/><i>Tolerate</i>"]
    app_oms["KestrelOMS<br/><i>Eliminate</i>"]
    app_loyalty["Loyalty platform<br/><i>Tolerate</i>"]
    app_marketing["Marketing automation<br/><i>Tolerate</i>"]
  end
  do_customer[("Customer profile (4 separate copies)")]
  subgraph app_ais["Azure Integration Services<br/><i>Invest</i>"]
    direction TB
    app_apim["API Management"]
    app_servicebus["Service Bus"]
    app_logicapps["Logic Apps"]
  end
  subgraph g_Store__Product__Data__Platform["Store, Product, Data, Platform"]
    direction TB
    app_pos["Retail POS suite<br/><i>Tolerate</i>"]
    app_wfm["Workforce management<br/><i>Tolerate</i>"]
    app_pim["PIM<br/><i>Invest</i>"]
    app_dwh["Data warehouse<br/><i>Migrate</i>"]
    app_b2c["Azure AD B2C<br/><i>Migrate</i>"]
    app_m365["SharePoint / M365<br/><i>Invest</i>"]
  end
  subgraph g_Supply_Chain["Supply Chain"]
    direction TB
    app_wms_v9["WMS v9 (Tilburg)<br/><i>Eliminate</i>"]
    app_wms_saas["SaaS WMS (Duisburg)<br/><i>Invest</i>"]
  end
  app_sfcc -.->|"web orders"| app_oms
  app_oms -.->|"orders, nightly file"| app_sap
  app_sap -.->|"stock, nightly file"| app_oms
  app_oms -.->|"pick orders, file"| app_wms_v9
  app_wms_v9 -.->|"goods movements, RFC"| app_sap
  app_pos -.->|"store sales, nightly"| app_sap
  app_pim -.->|"product data"| app_sfcc
  app_sap -.->|"nightly extract"| app_dwh
  app_sfcc -.->|"nightly extract"| app_dwh
  app_ccaas -.->|"case routing"| app_sf_service
  app_oms -.->|"orders"| app_ais
  app_ais -.->|"pick orders"| app_wms_saas
  app_b2c -->|"customer login"| app_sfcc
  app_sfcc -.-|"own copy"| do_customer
  app_sf_service -.-|"own copy"| do_customer
  app_loyalty -.-|"own copy"| do_customer
  app_marketing -.-|"own copy"| do_customer
  app_sap ~~~ app_successfactors
  app_successfactors ~~~ app_csrd_excel
  app_sfcc ~~~ app_ccaas
  app_sf_service ~~~ app_oms
  app_ccaas ~~~ app_loyalty
  app_oms ~~~ app_marketing
  app_apim ~~~ app_servicebus
  app_servicebus ~~~ app_logicapps
  app_pos ~~~ app_pim
  app_wfm ~~~ app_dwh
  app_pim ~~~ app_b2c
  app_dwh ~~~ app_m365
  app_wms_v9 ~~~ app_wms_saas
  g_Customer___Commerce ~~~ g_Supply_Chain
  g_Finance___HR ~~~ g_Store__Product__Data__Platform
  style app_sap fill:#B5FFFF,stroke:#555,color:#000
  style app_successfactors fill:#B5FFFF,stroke:#555,color:#000
  style app_csrd_excel fill:#B5FFFF,stroke:#555,color:#000
  style g_Finance___HR fill:#F7F7F7,stroke:#888,color:#000
  style app_sfcc fill:#B5FFFF,stroke:#555,color:#000
  style app_sf_service fill:#B5FFFF,stroke:#555,color:#000
  style app_ccaas fill:#B5FFFF,stroke:#555,color:#000
  style app_oms fill:#B5FFFF,stroke:#555,color:#000
  style app_loyalty fill:#B5FFFF,stroke:#555,color:#000
  style app_marketing fill:#B5FFFF,stroke:#555,color:#000
  style g_Customer___Commerce fill:#F7F7F7,stroke:#888,color:#000
  style do_customer fill:#B5FFFF,stroke:#555,color:#000
  style app_apim fill:#B5FFFF,stroke:#555,color:#000
  style app_servicebus fill:#B5FFFF,stroke:#555,color:#000
  style app_logicapps fill:#B5FFFF,stroke:#555,color:#000
  style app_ais fill:#B5FFFF,stroke:#888,color:#000
  style app_pos fill:#B5FFFF,stroke:#555,color:#000
  style app_wfm fill:#B5FFFF,stroke:#555,color:#000
  style app_pim fill:#B5FFFF,stroke:#555,color:#000
  style app_dwh fill:#B5FFFF,stroke:#555,color:#000
  style app_b2c fill:#B5FFFF,stroke:#555,color:#000
  style app_m365 fill:#B5FFFF,stroke:#555,color:#000
  style g_Store__Product__Data__Platform fill:#F7F7F7,stroke:#888,color:#000
  style app_wms_v9 fill:#B5FFFF,stroke:#555,color:#000
  style app_wms_saas fill:#B5FFFF,stroke:#555,color:#000
  style g_Supply_Chain fill:#F7F7F7,stroke:#888,color:#000
```

**Legend.** Colours follow the ArchiMate layers: strategy (beige), business (yellow), application (blue), technology (green), implementation (pink and light green). Rectangles are components or actors, rounded boxes are services, cylinders are data, double-edged boxes are nodes or facilities. Solid arrow = serves, dashed arrow = flow or realises, thick arrow = triggers, plain line = association.

**TIME.** Tolerate, Invest, Migrate, Eliminate (see the [application landscape](../../landscape/application-landscape.md)).

*22 elements, 17 relationships in this view. Open [kestrel.archimate.xml](../kestrel.archimate.xml) in Archi for the full model.*

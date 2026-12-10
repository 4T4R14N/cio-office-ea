# Target: customer master and consent, CDP as activation layer (ADR-0003)

> Generated from [`archimate/model.py`](../model.py) by `generate.py`. Edit the model, not this file. Fictional demo (Kestrel Home & Living).

ADR-0003: the customer master, identity resolution and consent are enterprise capabilities with one business owner. Any CDP only consumes them. All feeds go through AIS. Inference of special-category data (GDPR Art. 9) is not permitted.

```mermaid
flowchart TB
  ba_service["Customer service agents"]
  ba_marketing["Marketing"]
  br_customer_owner["Customer data owner (Customer #amp; Commerce)"]
  ba_customer["Customer"]
  bo_customer[("Customer")]
  as_personalisation(["Segments and personalisation"])
  app_apim["API Management"]
  app_pos["Retail POS suite"]
  app_loyalty["Loyalty platform"]
  app_sfcc["Salesforce Commerce Cloud"]
  as_consent_check(["Consent check (per purpose)"])
  as_golden_id(["Golden customer ID"])
  app_consent["Consent #amp; preference service"]
  app_cust_master["Customer master #amp; identity resolution"]
  app_sf_service["Salesforce Service Cloud"]
  app_marketing["Marketing automation"]
  app_activation["CDP / activation layer (product TBD)"]
  do_customer_product[("Customer data product (2028)")]
  app_lakehouse["Data platform (lakehouse)"]
  app_sf_service --> ba_service
  br_customer_owner ---|"owns"| app_cust_master
  br_customer_owner ---|"owns"| app_consent
  app_cust_master -.->|"realises"| as_golden_id
  app_consent -.->|"realises"| as_consent_check
  as_golden_id --> app_activation
  as_consent_check --> app_activation
  as_golden_id --> app_sf_service
  as_consent_check --> app_sf_service
  as_golden_id --> app_marketing
  as_consent_check --> app_marketing
  app_sfcc -.->|"web profiles"| app_apim
  app_loyalty -.->|"club members"| app_apim
  app_pos -.->|"store receipts"| app_apim
  app_apim -.->|"via AIS"| app_cust_master
  app_cust_master -.->|"converges 2028"| app_lakehouse
  app_lakehouse -.- do_customer_product
  app_activation -.->|"segments"| app_marketing
  app_activation -.->|"realises"| as_personalisation
  as_personalisation --> ba_marketing
  app_marketing -->|"campaigns"| ba_customer
  do_customer_product -.->|"realises"| bo_customer
  ba_customer ~~~ as_personalisation
  br_customer_owner ~~~ bo_customer
  as_personalisation ~~~ app_sfcc
  bo_customer ~~~ app_loyalty
  app_sfcc ~~~ app_cust_master
  app_loyalty ~~~ app_consent
  app_pos ~~~ as_golden_id
  app_apim ~~~ as_consent_check
  app_cust_master ~~~ app_activation
  app_consent ~~~ app_marketing
  as_golden_id ~~~ app_sf_service
  app_activation ~~~ app_lakehouse
  app_marketing ~~~ do_customer_product
  style ba_service fill:#FFFFB5,stroke:#555,color:#000
  style ba_marketing fill:#FFFFB5,stroke:#555,color:#000
  style br_customer_owner fill:#FFFFB5,stroke:#555,color:#000
  style ba_customer fill:#FFFFB5,stroke:#555,color:#000
  style bo_customer fill:#FFFFB5,stroke:#555,color:#000
  style as_personalisation fill:#B5FFFF,stroke:#555,color:#000
  style app_apim fill:#B5FFFF,stroke:#555,color:#000
  style app_pos fill:#B5FFFF,stroke:#555,color:#000
  style app_loyalty fill:#B5FFFF,stroke:#555,color:#000
  style app_sfcc fill:#B5FFFF,stroke:#555,color:#000
  style as_consent_check fill:#B5FFFF,stroke:#555,color:#000
  style as_golden_id fill:#B5FFFF,stroke:#555,color:#000
  style app_consent fill:#B5FFFF,stroke:#555,color:#000
  style app_cust_master fill:#B5FFFF,stroke:#555,color:#000
  style app_sf_service fill:#B5FFFF,stroke:#555,color:#000
  style app_marketing fill:#B5FFFF,stroke:#555,color:#000
  style app_activation fill:#B5FFFF,stroke:#555,color:#000
  style do_customer_product fill:#B5FFFF,stroke:#555,color:#000
  style app_lakehouse fill:#B5FFFF,stroke:#555,color:#000
```

**Legend.** Colours follow the ArchiMate layers: strategy (beige), business (yellow), application (blue), technology (green), implementation (pink and light green). Rectangles are components or actors, rounded boxes are services, cylinders are data, double-edged boxes are nodes or facilities. Solid arrow = serves, dashed arrow = flow or realises, thick arrow = triggers, plain line = association.

*19 elements, 22 relationships in this view. Open [kestrel.archimate.xml](../kestrel.archimate.xml) in Archi for the full model.*

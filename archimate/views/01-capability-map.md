# Capability map with heat (One Kestrel)

> Generated from [`archimate/model.py`](../model.py) by `generate.py`. Edit the model, not this file. Fictional demo (Kestrel Home & Living).

Strategy view. Fill colour is the gap against the One Kestrel strategy: red = critical gap, orange = needs improvement, green = adequate.

```mermaid
flowchart TB
  subgraph cap_product__assortment["Product #amp; Assortment"]
    direction TB
    cap_range_planning("Range planning")
    cap_product_information_management("Product information management")
    cap_sourcing__supplier_management("Sourcing #amp; supplier management")
    cap_circular_range("Circular range")
  end
  subgraph cap_commerce__sales["Commerce #amp; Sales"]
    direction TB
    cap_webshop__app("Webshop #amp; app")
    cap_store_sales__pos("Store sales / POS")
    cap_order_management("Order management")
    cap_pricing__promotions("Pricing #amp; promotions")
    cap_payments("Payments")
  end
  subgraph cap_customer_engagement["Customer Engagement"]
    direction TB
    cap_marketing__campaigns("Marketing #amp; campaigns")
    cap_personalisation("Personalisation")
    cap_loyalty_management("Loyalty management")
    cap_customer_service("Customer service")
    cap_customer_data_management("Customer data management")
  end
  subgraph cap_finance["Finance"]
    direction TB
    cap_financial_accounting("Financial accounting")
    cap_controlling__reporting("Controlling #amp; reporting")
    cap_sustainability_csrd_reporting("Sustainability (CSRD) reporting")
  end
  subgraph cap_store_operations["Store Operations"]
    direction TB
    cap_store_staffing__scheduling("Store staffing #amp; scheduling")
    cap_store_stock__tasks("Store stock #amp; tasks")
    cap_click__collect("Click #amp; collect")
  end
  subgraph cap_supply_chain["Supply Chain"]
    direction TB
    cap_demand_forecasting("Demand forecasting")
    cap_replenishment("Replenishment")
    cap_warehouse_management("Warehouse management")
    cap_transport__delivery("Transport #amp; delivery")
    cap_returns_handling("Returns handling")
  end
  subgraph cap_it__security["IT #amp; Security"]
    direction TB
    cap_identity__access("Identity #amp; access")
    cap_security_monitoring("Security monitoring")
    cap_it_service_management("IT service management")
  end
  subgraph cap_data__insight["Data #amp; Insight"]
    direction TB
    cap_bi__reporting("BI #amp; reporting")
    cap_advanced_analytics__ai("Advanced analytics #amp; AI")
    cap_data_governance("Data governance")
  end
  subgraph cap_people_hr["People (HR)"]
    direction TB
    cap_recruitment("Recruitment")
    cap_payroll("Payroll")
    cap_learning("Learning")
    cap_workforce_planning("Workforce planning")
  end
  cap_range_planning ~~~ cap_sourcing__supplier_management
  cap_product_information_management ~~~ cap_circular_range
  cap_webshop__app ~~~ cap_order_management
  cap_store_sales__pos ~~~ cap_pricing__promotions
  cap_order_management ~~~ cap_payments
  cap_marketing__campaigns ~~~ cap_loyalty_management
  cap_personalisation ~~~ cap_customer_service
  cap_loyalty_management ~~~ cap_customer_data_management
  cap_financial_accounting ~~~ cap_sustainability_csrd_reporting
  cap_store_staffing__scheduling ~~~ cap_click__collect
  cap_demand_forecasting ~~~ cap_warehouse_management
  cap_replenishment ~~~ cap_transport__delivery
  cap_warehouse_management ~~~ cap_returns_handling
  cap_identity__access ~~~ cap_it_service_management
  cap_bi__reporting ~~~ cap_data_governance
  cap_recruitment ~~~ cap_learning
  cap_payroll ~~~ cap_workforce_planning
  cap_customer_engagement ~~~ cap_supply_chain
  cap_commerce__sales ~~~ cap_store_operations
  cap_product__assortment ~~~ cap_finance
  cap_supply_chain ~~~ cap_people_hr
  cap_store_operations ~~~ cap_data__insight
  cap_finance ~~~ cap_it__security
  style cap_range_planning fill:#B9E4B0,stroke:#555,color:#000
  style cap_product_information_management fill:#FFD28A,stroke:#555,color:#000
  style cap_sourcing__supplier_management fill:#B9E4B0,stroke:#555,color:#000
  style cap_circular_range fill:#F4A6A6,stroke:#555,color:#000
  style cap_product__assortment fill:#F5DEAA,stroke:#888,color:#000
  style cap_webshop__app fill:#B9E4B0,stroke:#555,color:#000
  style cap_store_sales__pos fill:#FFD28A,stroke:#555,color:#000
  style cap_order_management fill:#F4A6A6,stroke:#555,color:#000
  style cap_pricing__promotions fill:#FFD28A,stroke:#555,color:#000
  style cap_payments fill:#B9E4B0,stroke:#555,color:#000
  style cap_commerce__sales fill:#F5DEAA,stroke:#888,color:#000
  style cap_marketing__campaigns fill:#FFD28A,stroke:#555,color:#000
  style cap_personalisation fill:#F4A6A6,stroke:#555,color:#000
  style cap_loyalty_management fill:#FFD28A,stroke:#555,color:#000
  style cap_customer_service fill:#F4A6A6,stroke:#555,color:#000
  style cap_customer_data_management fill:#F4A6A6,stroke:#555,color:#000
  style cap_customer_engagement fill:#F5DEAA,stroke:#888,color:#000
  style cap_financial_accounting fill:#B9E4B0,stroke:#555,color:#000
  style cap_controlling__reporting fill:#B9E4B0,stroke:#555,color:#000
  style cap_sustainability_csrd_reporting fill:#F4A6A6,stroke:#555,color:#000
  style cap_finance fill:#F5DEAA,stroke:#888,color:#000
  style cap_store_staffing__scheduling fill:#B9E4B0,stroke:#555,color:#000
  style cap_store_stock__tasks fill:#FFD28A,stroke:#555,color:#000
  style cap_click__collect fill:#FFD28A,stroke:#555,color:#000
  style cap_store_operations fill:#F5DEAA,stroke:#888,color:#000
  style cap_demand_forecasting fill:#F4A6A6,stroke:#555,color:#000
  style cap_replenishment fill:#FFD28A,stroke:#555,color:#000
  style cap_warehouse_management fill:#F4A6A6,stroke:#555,color:#000
  style cap_transport__delivery fill:#FFD28A,stroke:#555,color:#000
  style cap_returns_handling fill:#FFD28A,stroke:#555,color:#000
  style cap_supply_chain fill:#F5DEAA,stroke:#888,color:#000
  style cap_identity__access fill:#FFD28A,stroke:#555,color:#000
  style cap_security_monitoring fill:#FFD28A,stroke:#555,color:#000
  style cap_it_service_management fill:#B9E4B0,stroke:#555,color:#000
  style cap_it__security fill:#F5DEAA,stroke:#888,color:#000
  style cap_bi__reporting fill:#FFD28A,stroke:#555,color:#000
  style cap_advanced_analytics__ai fill:#F4A6A6,stroke:#555,color:#000
  style cap_data_governance fill:#F4A6A6,stroke:#555,color:#000
  style cap_data__insight fill:#F5DEAA,stroke:#888,color:#000
  style cap_recruitment fill:#B9E4B0,stroke:#555,color:#000
  style cap_payroll fill:#B9E4B0,stroke:#555,color:#000
  style cap_learning fill:#FFD28A,stroke:#555,color:#000
  style cap_workforce_planning fill:#FFD28A,stroke:#555,color:#000
  style cap_people_hr fill:#F5DEAA,stroke:#888,color:#000
```

**Legend.** Colours follow the ArchiMate layers: strategy (beige), business (yellow), application (blue), technology (green), implementation (pink and light green). Rectangles are components or actors, rounded boxes are services, cylinders are data, double-edged boxes are nodes or facilities. Solid arrow = serves, dashed arrow = flow or realises, thick arrow = triggers, plain line = association.

**Heat.** Red = critical gap, orange = needs improvement, green = adequate.

*44 elements, 0 relationships in this view. Open [kestrel.archimate.xml](../kestrel.archimate.xml) in Archi for the full model.*

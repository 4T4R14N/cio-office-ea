"""Kestrel Home & Living: the ArchiMate model as code (fictional demo).

This file is the single source. `generate.py` turns it into:
  - views/*.md               Mermaid diagrams that GitHub renders
  - kestrel.archimate.xml    Open Exchange Format, to import into Archi

Edit the model here, then run:  python archimate/generate.py

Sources: landscape/, roadmaps/, decisions/ADR-0001..0003 and the ARB reviews.
Interfaces in the current-state view are the key flows only (assumption): the
landscape has about 140 interfaces, most of them point-to-point nightly batch.
"""

# ---------------------------------------------------------------- elements
# id: (ArchiMate type, name, properties)
# Properties used: Heat (capabilities), TIME, Hosting, Owner, State, Note.
E = {}
R = []  # (type, source, target, label, scope)
# scope: where the relationship is drawn: current | target | both | a view id


def el(id_, type_, name, **props):
    E[id_] = (type_, name, props)


def rel(type_, source, target, label="", scope="both"):
    R.append((type_, source, target, label, scope))


# --- Strategy: capability map (L1 > L2, heat = gap against One Kestrel) ----
CAPS = {
    "Customer Engagement": [("Marketing & campaigns", "orange"), ("Personalisation", "red"),
                            ("Loyalty management", "orange"), ("Customer service", "red"),
                            ("Customer data management", "red")],
    "Commerce & Sales": [("Webshop & app", "green"), ("Store sales / POS", "orange"),
                         ("Order management", "red"), ("Pricing & promotions", "orange"),
                         ("Payments", "green")],
    "Product & Assortment": [("Range planning", "green"), ("Product information management", "orange"),
                             ("Sourcing & supplier management", "green"), ("Circular range", "red")],
    "Supply Chain": [("Demand forecasting", "red"), ("Replenishment", "orange"),
                     ("Warehouse management", "red"), ("Transport & delivery", "orange"),
                     ("Returns handling", "orange")],
    "Store Operations": [("Store staffing & scheduling", "green"), ("Store stock & tasks", "orange"),
                         ("Click & collect", "orange")],
    "Finance": [("Financial accounting", "green"), ("Controlling & reporting", "green"),
                ("Sustainability (CSRD) reporting", "red")],
    "People (HR)": [("Recruitment", "green"), ("Payroll", "green"), ("Learning", "orange"),
                    ("Workforce planning", "orange")],
    "Data & Insight": [("BI & reporting", "orange"), ("Advanced analytics & AI", "red"),
                       ("Data governance", "red")],
    "IT & Security": [("Identity & access", "orange"), ("Security monitoring", "orange"),
                      ("IT service management", "green")],
}


def cap_id(name):
    return "cap-" + "".join(c if c.isalnum() else "-" for c in name.lower()).strip("-").replace("--", "-")


for l1, l2s in CAPS.items():
    el(cap_id(l1), "Capability", l1, Level="L1")
    for name, heat in l2s:
        el(cap_id(name), "Capability", name, Level="L2", Heat=heat)
        rel("Composition", cap_id(l1), cap_id(name))

# --- Business ---------------------------------------------------------------
el("ba-customer", "BusinessActor", "Customer")
el("ba-marketing", "BusinessActor", "Marketing")
el("ba-service", "BusinessActor", "Customer service agents")
el("ba-supply", "BusinessActor", "Supply Chain")
el("br-customer-owner", "BusinessRole", "Customer data owner (Customer & Commerce)", State="target",
   Note="ADR-0003: named business owner, due 15 Jan 2027")
el("bo-customer", "BusinessObject", "Customer")
el("as-self-service", "ApplicationService", "Customer self-service chat (orders, invoices)", State="target")
el("as-personalisation", "ApplicationService", "Segments and personalisation", State="target")
el("fac-tilburg", "Facility", "Tilburg DC")
el("fac-duisburg", "Facility", "Duisburg DC")
el("ext-carriers", "BusinessActor", "Carriers")

# --- Applications (current) -------------------------------------------------
APPS = [
    # id, name, TIME, hosting, owner, note
    ("app-sap", "SAP S/4HANA", "Migrate", "On-prem DC", "Finance & HR", "To RISE/cloud before DC exit (Dec 2028)"),
    ("app-sf-service", "Salesforce Service Cloud", "Invest", "SaaS", "Customer & Commerce", "Service and B2B sales"),
    ("app-sfcc", "Salesforce Commerce Cloud", "Invest", "SaaS", "Customer & Commerce", "Webshop and app back end"),
    ("app-oms", "KestrelOMS", "Eliminate", "On-prem DC", "Customer & Commerce", "Custom .NET, nightly stock sync"),
    ("app-wms-v9", "WMS v9 (Tilburg)", "Eliminate", "On-prem DC", "Supply Chain", "Vendor support ends Dec 2027"),
    ("app-wms-saas", "SaaS WMS (Duisburg)", "Invest", "SaaS", "Supply Chain", "ADR-0002: standard for all DCs"),
    ("app-pos", "Retail POS suite", "Tolerate", "Store servers + cloud", "Store", "Contract to 2029"),
    ("app-loyalty", "Loyalty platform", "Tolerate", "SaaS", "Customer & Commerce", "Weak APIs, own customer DB"),
    ("app-marketing", "Marketing automation", "Tolerate", "SaaS", "Customer & Commerce", "Own customer DB"),
    ("app-pim", "PIM", "Invest", "SaaS", "Product & Assortment", ""),
    ("app-wfm", "Workforce management", "Tolerate", "SaaS", "Store", ""),
    ("app-successfactors", "SAP SuccessFactors", "Tolerate", "SaaS", "Finance & HR", ""),
    ("app-m365", "SharePoint / M365", "Invest", "SaaS", "Platform", "Copilot Studio licensed"),
    ("app-ccaas", "Contact-centre platform", "Tolerate", "SaaS", "Customer & Commerce", "Renewal Q3 2027"),
    ("app-b2c", "Azure AD B2C", "Migrate", "SaaS", "Platform", "Moves to Entra External ID"),
    ("app-dwh", "Data warehouse", "Migrate", "On-prem DC", "Data & AI", "SQL Server + Power BI"),
    ("app-csrd-excel", "CSRD in Excel", "Eliminate", "SaaS", "Finance", "Cannot be audited"),
]
for id_, name, time, hosting, owner, note in APPS:
    props = dict(TIME=time, Hosting=hosting, Owner=owner, State="current")
    if note:
        props["Note"] = note
    el(id_, "ApplicationComponent", name, **props)

el("app-ais", "ApplicationComponent", "Azure Integration Services", TIME="Invest", Hosting="Azure",
   Owner="Platform", State="current", Note="Since 2025; about 15% of interfaces so far")
el("app-apim", "ApplicationComponent", "API Management", Hosting="Azure", State="current")
el("app-servicebus", "ApplicationComponent", "Service Bus", Hosting="Azure", State="current")
el("app-logicapps", "ApplicationComponent", "Logic Apps", Hosting="Azure", State="current")
for part in ("app-apim", "app-servicebus", "app-logicapps"):
    rel("Composition", "app-ais", part)

el("do-customer", "DataObject", "Customer profile (4 separate copies)", State="current")
rel("Realization", "do-customer", "bo-customer")

# --- Applications (target, from the ADRs) -----------------------------------
el("app-genai", "ApplicationComponent", "Kestrel customer assistant (Azure AI Foundry orchestration)",
   State="target", Note="ADR-0001 (Accepted), ADR-0004 (Proposed): own front end, stateless orchestration")
el("app-llm", "ApplicationComponent", "LLM + RAG index (Kestrel Azure tenant)", Hosting="Azure",
   State="target", Note="Azure OpenAI and AI Search, EU Data Zone")
el("as-customer-apis", "ApplicationService", "Customer-scoped APIs", State="target",
   Note="ADR-0001: contract-first, authorised per end user, least privilege")
el("app-entra-ext", "ApplicationComponent", "Entra External ID", Hosting="SaaS", State="target")
el("app-cust-master", "ApplicationComponent", "Customer master & identity resolution", State="target",
   Note="ADR-0003: enterprise capability; converges on the lakehouse")
el("app-consent", "ApplicationComponent", "Consent & preference service", State="target",
   Note="ADR-0003: single source of truth for consent")
el("as-golden-id", "ApplicationService", "Golden customer ID", State="target")
el("as-consent-check", "ApplicationService", "Consent check (per purpose)", State="target")
el("app-activation", "ApplicationComponent", "CDP / activation layer (product TBD)", State="target",
   Note="ADR-0003: consumer only, never the system of record")
el("app-lakehouse", "ApplicationComponent", "Data platform (lakehouse)", Hosting="Azure", State="target")
el("do-customer-product", "DataObject", "Customer data product (2028)", State="target")
el("app-new-oms", "ApplicationComponent", "New OMS (2028)", State="target")
el("app-carrier-apis", "ApplicationComponent", "Carrier platforms", State="both")
el("as-wms-contracts", "ApplicationService", "Canonical order & shipment messages", State="target",
   Note="ADR-0002: intraday, contract-first, re-pointable to the new OMS")

# --- Technology ---------------------------------------------------------------
el("node-onprem", "Node", "On-prem datacentre (hosted, ends Dec 2028)")
el("node-azure", "Node", "Azure landing zone (EU regions)")
el("node-saas", "Node", "SaaS vendors' clouds")
el("node-stores", "Node", "Store servers (68 stores)")
el("ts-m365", "TechnologyService", "Workplace: M365 E5, Intune, Entra ID")
el("ts-security", "TechnologyService", "Defender / Sentinel + managed SOC")

for id_, _n, _t, hosting, _o, _note in APPS:
    node = {"On-prem DC": "node-onprem", "SaaS": "node-saas", "Store servers + cloud": "node-stores"}[hosting]
    rel("Serving", node, id_, "hosts", "current")
rel("Serving", "node-azure", "app-ais", "hosts")
for t in ("app-llm", "app-lakehouse"):
    rel("Serving", "node-azure", t, "hosts", "target")
rel("Realization", "node-azure", "ts-security")
rel("Realization", "node-saas", "ts-m365")

# --- Capability realisation (in the model; not drawn in every view) ---------
for app, caps in {
    "app-sap": ["Financial accounting", "Controlling & reporting", "Sourcing & supplier management"],
    "app-sf-service": ["Customer service"], "app-ccaas": ["Customer service"],
    "app-sfcc": ["Webshop & app"], "app-oms": ["Order management"],
    "app-wms-v9": ["Warehouse management"], "app-wms-saas": ["Warehouse management"],
    "app-pos": ["Store sales / POS"], "app-loyalty": ["Loyalty management"],
    "app-marketing": ["Marketing & campaigns"], "app-pim": ["Product information management"],
    "app-wfm": ["Store staffing & scheduling"], "app-successfactors": ["Recruitment", "Payroll"],
    "app-b2c": ["Identity & access"], "app-dwh": ["BI & reporting"],
    "app-csrd-excel": ["Sustainability (CSRD) reporting"],
    "app-cust-master": ["Customer data management"], "app-activation": ["Personalisation"],
    "app-genai": ["Customer service"], "app-new-oms": ["Order management"],
    "app-lakehouse": ["Advanced analytics & AI"],
}.items():
    for c in caps:
        rel("Realization", app, cap_id(c), "", "both")

# --- Current-state flows (key interfaces only) -----------------------------
for s, t, label in [
    ("app-sfcc", "app-oms", "web orders"),
    ("app-oms", "app-sap", "orders, nightly file"),
    ("app-sap", "app-oms", "stock, nightly file"),
    ("app-oms", "app-wms-v9", "pick orders, file"),
    ("app-wms-v9", "app-sap", "goods movements, RFC"),
    ("app-pos", "app-sap", "store sales, nightly"),
    ("app-pim", "app-sfcc", "product data"),
    ("app-sap", "app-dwh", "nightly extract"),
    ("app-sfcc", "app-dwh", "nightly extract"),
    ("app-ccaas", "app-sf-service", "case routing"),
    ("app-oms", "app-ais", "orders"),
    ("app-ais", "app-wms-saas", "pick orders"),
]:
    rel("Flow", s, t, label, "current")
rel("Serving", "app-b2c", "app-sfcc", "customer login", "current")
for a in ("app-sfcc", "app-sf-service", "app-loyalty", "app-marketing"):
    rel("Access", a, "do-customer", "own copy", "current")

# --- ADR-0001: GenAI assistant through managed APIs ------------------------
rel("Realization", "app-genai", "as-self-service", "", "v-genai")
rel("Serving", "as-self-service", "ba-customer", "", "v-genai")
rel("Serving", "app-entra-ext", "app-genai", "customer identity", "v-genai")
rel("Serving", "app-llm", "app-genai", "model + knowledge", "v-genai")
rel("Realization", "app-apim", "as-customer-apis", "", "v-genai")
rel("Serving", "as-customer-apis", "app-genai", "only route in", "v-genai")
rel("Flow", "app-apim", "app-sap", "orders, invoices (read)", "v-genai")
rel("Flow", "app-apim", "app-sf-service", "cases", "v-genai")
rel("Flow", "app-genai", "app-sf-service", "handover to agent", "v-genai")
rel("Serving", "app-sf-service", "ba-service", "", "target")
rel("Flow", "app-m365", "app-llm", "knowledge articles", "v-genai")

# --- ADR-0002: one WMS standard, integrated through AIS --------------------
rel("Association", "fac-duisburg", "app-wms-saas", "uses (live 2025)", "v-wms")
rel("Association", "fac-tilburg", "app-wms-saas", "uses (by Dec 2027)", "v-wms")
rel("Association", "fac-tilburg", "app-wms-v9", "retire Dec 2027", "v-wms")
rel("Realization", "app-servicebus", "as-wms-contracts", "", "v-wms")
rel("Serving", "as-wms-contracts", "app-wms-saas", "intraday", "v-wms")
rel("Flow", "app-oms", "app-servicebus", "orders (adapter)", "v-wms")
rel("Flow", "app-new-oms", "app-servicebus", "orders (2028)", "v-wms")
rel("Flow", "app-servicebus", "app-sap", "goods movements (RISE-ready)", "v-wms")
rel("Flow", "app-carrier-apis", "app-apim", "carrier status", "v-wms")
rel("Serving", "app-wms-saas", "ba-supply", "", "v-wms")

# --- ADR-0003: customer master and consent; CDP as activation layer --------
rel("Association", "br-customer-owner", "app-cust-master", "owns", "v-customer")
rel("Association", "br-customer-owner", "app-consent", "owns", "v-customer")
rel("Realization", "app-cust-master", "as-golden-id", "", "v-customer")
rel("Realization", "app-consent", "as-consent-check", "", "v-customer")
for consumer in ("app-activation", "app-sf-service", "app-marketing"):
    rel("Serving", "as-golden-id", consumer, "", "v-customer")
    rel("Serving", "as-consent-check", consumer, "", "v-customer")
for feeder, label in [("app-sfcc", "web profiles"), ("app-loyalty", "club members"), ("app-pos", "store receipts")]:
    rel("Flow", feeder, "app-apim", label, "v-customer")
rel("Flow", "app-apim", "app-cust-master", "via AIS", "v-customer")
rel("Flow", "app-cust-master", "app-lakehouse", "converges 2028", "v-customer")
rel("Access", "app-lakehouse", "do-customer-product", "", "v-customer")
rel("Flow", "app-activation", "app-marketing", "segments", "v-customer")
rel("Realization", "app-activation", "as-personalisation", "", "v-customer")
rel("Serving", "as-personalisation", "ba-marketing", "", "v-customer")
rel("Serving", "app-marketing", "ba-customer", "campaigns", "v-customer")
rel("Realization", "do-customer-product", "bo-customer", "", "v-customer")

# --- Implementation & migration: roadmap 2027-2029 -------------------------
el("pl-2026", "Plateau", "Baseline 2026")
el("pl-2027", "Plateau", "2027: foundations")
el("pl-2028", "Plateau", "2028: DC exit and real-time")
el("pl-2029", "Plateau", "2029: One Kestrel")
rel("Triggering", "pl-2026", "pl-2027")
rel("Triggering", "pl-2027", "pl-2028")
rel("Triggering", "pl-2028", "pl-2029")
ROADMAP = {
    "pl-2027": ["GenAI assistant phase 1", "Event backbone", "WMS Tilburg replaced (Dec)",
                "Data governance + lakehouse foundation", "CDP decision", "SAP RISE decision", "PAM + Entra External ID"],
    "pl-2028": ["Assistant phase 2 (returns)", "New OMS live in NL", "Demand forecasting (AI)",
                "Data products: customer, product, stock, CO2", "Auditable CSRD reporting",
                "SAP migrated; DC exit (Dec)", "Zero-trust segmentation"],
    "pl-2029": ["AI-assisted store staff", "OMS live in BE/DE; KestrelOMS eliminated",
                "2-day delivery in 3 countries", "Self-service analytics", "FinOps optimisation"],
}
for plateau, wps in ROADMAP.items():
    for i, wp in enumerate(wps):
        wid = f"wp-{plateau[3:]}-{i + 1}"
        el(wid, "WorkPackage", wp)
        rel("Association", wid, plateau, "delivers")

# ------------------------------------------------------------------- views
# A view is a list of rows. A row is a list of boxes. A box is an element id,
# or a container: ("element-id" or "#Group label", [boxes...], columns).
# Relationships between elements in the view are drawn automatically, filtered
# by the view's state; nesting (composition) is shown by putting a box inside.


def caps_view():
    rows, row = [], []
    for l1, l2s in CAPS.items():
        row.append((cap_id(l1), [cap_id(n) for n, _h in l2s], 2))
        if len(row) == 3:
            rows.append(row)
            row = []
    return rows


VIEWS = [
    dict(id="v-capabilities", file="01-capability-map", name="Capability map with heat (One Kestrel)",
         direction="TB", state="both", heat=True, layout=caps_view(),
         doc="Strategy view. Fill colour is the gap against the One Kestrel strategy: "
             "red = critical gap, orange = needs improvement, green = adequate."),
    dict(id="v-apps-current", file="02-application-landscape-current",
         name="Application landscape and key flows (current)", direction="TB", state="current", time=True,
         layout=[
             [("#Customer & Commerce", ["app-sfcc", "app-sf-service", "app-ccaas", "app-oms", "app-loyalty",
                                        "app-marketing"], 2),
              ("#Finance & HR", ["app-sap", "app-successfactors", "app-csrd-excel"], 1)],
             [("#Supply Chain", ["app-wms-v9", "app-wms-saas"], 1),
              ("#Store, Product, Data, Platform", ["app-pos", "app-wfm", "app-pim", "app-dwh", "app-b2c",
                                                   "app-m365"], 2),
              ("app-ais", ["app-apim", "app-servicebus", "app-logicapps"], 1),
              "do-customer"],
         ],
         doc="Application cooperation view. Label suffix is the TIME rating (Tolerate, Invest, Migrate, "
             "Eliminate). Key flows only: about 140 interfaces exist, 60% file-based, 15% on AIS."),
    dict(id="v-tech-current", file="03-technology-and-hosting", name="Technology and hosting (current)",
         direction="TB", state="current", rel_types={"Serving", "Realization"},
         layout=[
             ["app-sap", "app-oms", "app-wms-v9", "app-dwh", "app-ais", "app-pos"],
             ["node-onprem", "node-azure", "node-stores", "node-saas"],
             ["ts-m365", "ts-security"],
         ],
         doc="Where the applications run. The on-prem datacentre contract ends December 2028 (hard "
             "deadline); SAP, KestrelOMS, WMS v9 and the data warehouse must move first. Other SaaS "
             "applications are hosted in the vendors' clouds (not all drawn)."),
    dict(id="v-genai", file="04-target-genai-assistant-adr-0001",
         name="Target: GenAI assistant through managed APIs (ADR-0001)", direction="TB", state="target",
         layout=[
             ["ba-customer", "ba-service"],
             ["as-self-service"],
             ["app-entra-ext", "app-genai", "app-llm", "app-m365"],
             [("app-apim", ["as-customer-apis"], 1)],
             ["app-sap", "app-sf-service"],
         ],
         doc="ADR-0001: every AI assistant reaches core systems only through API Management, with "
             "customer-scoped, least-privilege APIs. Model, index and logs stay in Kestrel's Azure "
             "tenant; the vendor layer is stateless and replaceable."),
    dict(id="v-wms", file="05-target-warehouse-adr-0002",
         name="Target: one WMS standard through AIS (ADR-0002)", direction="TB", state="target",
         layout=[
             ["fac-tilburg", "fac-duisburg", "ba-supply"],
             ["app-wms-v9", "app-wms-saas", "as-wms-contracts"],
             [("app-ais", ["app-apim", "app-servicebus"], 2), "app-carrier-apis"],
             ["app-oms", "app-new-oms", "app-sap"],
         ],
         doc="ADR-0002: the Duisburg SaaS WMS is the default for all DCs. Every WMS integration runs "
             "through AIS on intraday, contract-first messages: no direct RFC, no nightly file. "
             "KestrelOMS sits behind an adapter that is re-pointed to the new OMS in 2028."),
    dict(id="v-customer", file="06-target-customer-data-adr-0003",
         name="Target: customer master and consent, CDP as activation layer (ADR-0003)", direction="TB",
         state="target",
         layout=[
             ["ba-customer", "br-customer-owner", "ba-marketing", "ba-service"],
             ["as-personalisation", "bo-customer"],
             ["app-sfcc", "app-loyalty", "app-pos", "app-apim"],
             ["app-cust-master", "app-consent", "as-golden-id", "as-consent-check"],
             ["app-activation", "app-marketing", "app-sf-service"],
             ["app-lakehouse", "do-customer-product"],
         ],
         doc="ADR-0003: the customer master, identity resolution and consent are enterprise capabilities "
             "with one business owner. Any CDP only consumes them. All feeds go through AIS. Inference "
             "of special-category data (GDPR Art. 9) is not permitted."),
    dict(id="v-roadmap", file="07-roadmap-plateaus", name="Roadmap 2027-2029 (plateaus and work packages)",
         direction="LR", state="both",
         layout=[[("pl-2026", [], 1)] + [(p, [f"wp-{p[3:]}-{i + 1}" for i in range(len(w))], 1)
                                         for p, w in ROADMAP.items()]],
         doc="Implementation and migration view of the strategic IT roadmap. Hard deadlines: WMS Tilburg "
             "(December 2027) and the DC exit (December 2028)."),
]

# ArchiMate model of Kestrel (as code)

The Kestrel architecture is one ArchiMate model, written in Python in [`model.py`](model.py). A generator turns it into two outputs, so they always match:

| Output | For | How to open |
|---|---|---|
| [`views/`](views/) | Reading on GitHub | Mermaid diagrams that GitHub renders on the page |
| [`kestrel.archimate.xml`](kestrel.archimate.xml) (named after the `slug` in [`organisation.json`](../organisation.json)) | Editing in Archi or another ArchiMate tool | In [Archi](https://www.archimatetool.com/): *File → Import → Open Exchange XML Model* |

> Fictional demo. Kestrel Home & Living is a made-up company.

## Views

| # | View | Layer | Shows |
|---|---|---|---|
| 1 | [Capability map with heat](views/01-capability-map.md) | Strategy | L1/L2 capabilities, coloured by gap against *One Kestrel* |
| 2 | [Application landscape (current)](views/02-application-landscape-current.md) | Application | Applications per domain with TIME rating, key flows, the four customer data copies |
| 3 | [Technology and hosting (current)](views/03-technology-and-hosting.md) | Technology | What runs where; the on-prem DC that closes in December 2028 |
| 4 | [GenAI assistant (ADR-0001)](views/04-target-genai-assistant-adr-0001.md) | Business → technology | Target: the assistant reaches SAP and Salesforce only through customer-scoped APIs |
| 5 | [One WMS standard (ADR-0002)](views/05-target-warehouse-adr-0002.md) | Physical → application | Target: both DCs on the SaaS WMS, intraday messages through AIS |
| 6 | [Customer master and consent (ADR-0003)](views/06-target-customer-data-adr-0003.md) | Business → application | Target: one customer master and consent service; the CDP only consumes them |
| 7 | [Roadmap 2027–2029](views/07-roadmap-plateaus.md) | Implementation & migration | Plateaus per year and the work packages that deliver them |

The current views (1–3) come from the [landscape](../landscape/) files. The target views (4–6) come from the ADRs and ARB reviews. The model has more relationships than the views draw, such as which application realises which capability; open it in Archi to build your own views.

## Changing the model

1. Edit [`model.py`](model.py): elements with `el(...)`, relationships with `rel(...)`, views in `VIEWS`.
2. Run the generator (standard Python 3.9+, no packages):

   ```powershell
   python archimate/generate.py
   ```

3. Commit `model.py` together with the regenerated `views/` and `kestrel.archimate.xml`.

Never edit the files in `views/` or the XML by hand; the next run overwrites them. The generator stops with an error when a relationship is not valid ArchiMate 3.1 for its source and target types, when a view refers to an unknown element, or when an element appears twice in one view.

**How a view is defined.** A view is a list of rows; each row is a list of boxes. A box is an element id, or a container `(element-id or "#Group label", [children], columns)`. Relationships between elements in the view are drawn automatically. Each relationship has a scope (`current`, `target`, `both` or one view id), so a target view doesn't show today's nightly files.

**Changes made in Archi** don't flow back into `model.py`. Use Archi to explore and lay out the model; make lasting changes in the code.

## Notation in the Mermaid views

Mermaid has no ArchiMate shapes, so the views use the ArchiMate layer colours and a few simple shapes:

| Shape / colour | Means |
|---|---|
| Beige | Strategy (capabilities) |
| Yellow | Business (actors, roles, objects) |
| Blue | Application (components, services, data) |
| Green | Technology and physical (nodes, facilities) |
| Pink / light green | Work packages / plateaus |
| Rectangle, rounded box, cylinder | Component or actor, service, data |
| Solid arrow, dashed arrow, thick arrow, line | Serves, flow or realises, triggers, association |

In Archi the same model shows in the official ArchiMate notation.

"""Generate the Mermaid views and the Archi exchange file from model.py.

Usage:  python archimate/generate.py
Writes: archimate/views/NN-*.md and archimate/<slug>.archimate.xml (slug from organisation.json)
Uses only the Python standard library.
"""
import json
import os
import sys
from xml.etree import ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from model import E, R, VIEWS  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(os.path.dirname(HERE), "organisation.json"), encoding="utf-8") as _fh:
    ORG = json.load(_fh)
XML_FILE = f"{ORG['slug']}.archimate.xml"
NS = "http://www.opengroup.org/xsd/archimate/3.0/"
XSI = "http://www.w3.org/2001/XMLSchema-instance"

# ArchiMate's usual layer colours; heat colours for the capability map.
LAYER_FILL = {
    "Capability": "#F5DEAA",
    "BusinessActor": "#FFFFB5", "BusinessRole": "#FFFFB5", "BusinessObject": "#FFFFB5",
    "BusinessService": "#FFFFB5",
    "ApplicationComponent": "#B5FFFF", "ApplicationService": "#B5FFFF", "DataObject": "#B5FFFF",
    "Node": "#C9E7B7", "TechnologyService": "#C9E7B7", "Facility": "#C9E7B7",
    "WorkPackage": "#FFE0E0", "Plateau": "#E0FFE0",
}
HEAT_FILL = {"red": "#F4A6A6", "orange": "#FFD28A", "green": "#B9E4B0"}
GROUP_FILL = "#F7F7F7"

# Valid ArchiMate 3.1 source/target types for the relationships this model uses.
ACTIVE_APP = {"ApplicationComponent"}
VALID = {
    "Composition": lambda s, t: s == t,
    "Realization": lambda s, t: (s, t) in {
        ("ApplicationComponent", "Capability"), ("ApplicationComponent", "ApplicationService"),
        ("DataObject", "BusinessObject"), ("Node", "TechnologyService")},
    "Serving": lambda s, t: (s, t) in {
        ("Node", "ApplicationComponent"), ("ApplicationComponent", "ApplicationComponent"),
        ("ApplicationService", "ApplicationComponent"), ("ApplicationService", "BusinessActor"),
        ("ApplicationComponent", "BusinessActor")},
    "Flow": lambda s, t: s in ACTIVE_APP and t in ACTIVE_APP,
    "Access": lambda s, t: s in ACTIVE_APP and t == "DataObject",
    "Triggering": lambda s, t: s == t == "Plateau",
    "Association": lambda s, t: True,
}

LEAF_W, LEAF_H, PAD, HEAD, GAP_X, GAP_Y = 150, 55, 12, 28, 30, 40


def check_model():
    errors = []
    for i, (typ, s, t, _l, scope) in enumerate(R):
        if s not in E or t not in E:
            errors.append(f"relationship {i}: unknown element {s if s not in E else t}")
            continue
        if not VALID[typ](E[s][0], E[t][0]):
            errors.append(f"relationship {i}: {typ} {E[s][0]} -> {E[t][0]} is not valid ({s} -> {t})")
    view_ids = {v["id"] for v in VIEWS}
    for _t, _s, _tt, _l, scope in R:
        if scope.startswith("v-") and scope not in view_ids:
            errors.append(f"unknown view scope {scope}")
    if errors:
        sys.exit("Model errors:\n  " + "\n  ".join(errors))


# ------------------------------------------------------------------ layout
def norm(box):
    """Return (key, children, cols); key is an element id or '#Group label'."""
    if isinstance(box, str):
        return box, [], 1
    key, children, cols = box
    return key, children, cols


def size(box):
    key, children, cols = norm(box)
    if not children:
        return LEAF_W, LEAF_H
    rows = [children[i:i + cols] for i in range(0, len(children), cols)]
    sizes = [[size(c) for c in row] for row in rows]
    w = max(sum(s[0] for s in row) + GAP_X * (len(row) - 1) for row in sizes)
    h = sum(max(s[1] for s in row) for row in sizes) + 20 * (len(rows) - 1)
    return w + 2 * PAD, h + HEAD + PAD


def place(box, x, y, out, parent=None):
    """Append (key, x, y, w, h, parent, children) in draw order."""
    key, children, cols = norm(box)
    w, h = size(box)
    out.append((key, x, y, w, h, parent))
    cy = y + HEAD
    for i in range(0, len(children), cols):
        row = children[i:i + cols]
        cx = x + PAD
        rh = 0
        for c in row:
            cw, ch = size(c)
            place(c, cx, cy, out, key)
            cx += cw + 20
            rh = max(rh, ch)
        cy += rh + 20
    return out


def layout(view):
    placed, y = [], 20
    for row in view["layout"]:
        x, rh = 20, 0
        for box in row:
            place(box, x, y, placed)
            w, h = size(box)
            x += w + GAP_X
            rh = max(rh, h)
        y += rh + GAP_Y
    keys = [p[0] for p in placed]
    dupes = {k for k in keys if keys.count(k) > 1}
    if dupes:
        sys.exit(f"View {view['id']}: elements placed twice: {dupes}")
    for k in keys:
        if not k.startswith("#") and k not in E:
            sys.exit(f"View {view['id']}: unknown element {k}")
    return placed


def view_relationships(view, placed):
    present = {p[0] for p in placed if not p[0].startswith("#")}
    parent = {p[0]: p[5] for p in placed}
    rels = []
    for i, (typ, s, t, label, scope) in enumerate(R):
        if s not in present or t not in present:
            continue
        if scope not in ("both", view["state"], view["id"]):
            continue
        if "rel_types" in view and typ not in view["rel_types"]:
            continue
        if parent.get(t) == s or parent.get(s) == t:  # shown by nesting
            continue
        rels.append((i, typ, s, t, label))
    return rels


def fill(view, eid):
    typ, _n, props = E[eid]
    if view.get("heat") and "Heat" in props:
        return HEAT_FILL[props["Heat"]]
    return LAYER_FILL.get(typ, "#FFFFFF")


# ----------------------------------------------------------------- mermaid
def mid(key):
    return "g_" + "".join(c if c.isalnum() else "_" for c in key[1:]) if key.startswith("#") else \
        "".join(c if c.isalnum() else "_" for c in key)


def mtext(text):
    return text.replace('"', "'").replace("&", "#amp;")


def mlabel(view, eid):
    _t, name, props = E[eid]
    label = mtext(name)
    if view.get("time") and "TIME" in props:
        label += f"<br/><i>{props['TIME']}</i>"
    return label


SHAPE = {"ApplicationService": ('(["', '"])'), "DataObject": ('[("', '")]'), "Node": ('[["', '"]]'),
         "Capability": ('("', '")'), "WorkPackage": ('("', '")'), "BusinessObject": ('[("', '")]'),
         "Facility": ('[["', '"]]'), "TechnologyService": ('(["', '"])')}

EDGE = {"Serving": "-->", "Flow": "-.->", "Realization": "-.->", "Triggering": "==>",
        "Association": "---", "Access": "-.-", "Composition": "--o"}
DEFAULT_LABEL = {"Realization": "realises", "Composition": "part of"}


def mermaid(view, placed):
    lines = [f"flowchart {view['direction']}"]
    styles, chains = [], []

    def emit(box, indent):
        key, children, cols = norm(box)
        pad = "  " * indent
        if children:
            title = mtext(key[1:]) if key.startswith("#") else mlabel(view, key)
            lines.append(f'{pad}subgraph {mid(key)}["{title}"]')
            lines.append(f"{pad}  direction TB")
            for c in children:
                emit(c, indent + 1)
            lines.append(f"{pad}end")
            f = GROUP_FILL if key.startswith("#") else fill(view, key)
            styles.append(f"style {mid(key)} fill:{f},stroke:#888,color:#000")
            ids = [mid(norm(c)[0]) for c in children]
            chains.extend(f"{ids[i]} ~~~ {ids[i + cols]}" for i in range(len(ids) - cols))
        else:
            typ = E[key][0]
            o, c = SHAPE.get(typ, ('["', '"]'))
            lines.append(f"{pad}{mid(key)}{o}{mlabel(view, key)}{c}")
            styles.append(f"style {mid(key)} fill:{fill(view, key)},stroke:#555,color:#000")

    # Mermaid lays out boxes of one rank right to left, so emit each row reversed.
    for row in view["layout"]:
        for box in reversed(row):
            emit(box, 1)
    # Keep rows in order: an invisible link from each box to the box below it.
    if view["direction"] == "TB":
        rows = view["layout"]
        for a, b in zip(rows, rows[1:]):
            for i in range(min(len(a), len(b))):
                chains.append(f"{mid(norm(a[i])[0])} ~~~ {mid(norm(b[i])[0])}")
    for _i, typ, s, t, label in view_relationships(view, placed):
        label = label or DEFAULT_LABEL.get(typ, "")
        arrow = EDGE[typ]
        lines.append(f'  {mid(s)} {arrow}|"{mtext(label)}"| {mid(t)}' if label else f"  {mid(s)} {arrow} {mid(t)}")
    lines += ["  " + c for c in chains] + ["  " + s for s in styles]
    return "\n".join(lines)


LEGEND = (
    "**Legend.** Colours follow the ArchiMate layers: strategy (beige), business (yellow), "
    "application (blue), technology (green), implementation (pink and light green). "
    "Rectangles are components or actors, rounded boxes are services, cylinders are data, "
    "double-edged boxes are nodes or facilities. Solid arrow = serves, dashed arrow = flow or "
    "realises, thick arrow = triggers, plain line = association."
)


def write_markdown(view, placed):
    rels = view_relationships(view, placed)
    body = [
        f"# {view['name']}",
        "",
        "> Generated from [`archimate/model.py`](../model.py) by `generate.py`. Edit the model, not this file. "
        f"Fictional demo ({ORG['name']}).",
        "",
        view["doc"],
        "",
        "```mermaid",
        mermaid(view, placed),
        "```",
        "",
        LEGEND,
    ]
    if view.get("heat"):
        body += ["", "**Heat.** Red = critical gap, orange = needs improvement, green = adequate."]
    if view.get("time"):
        body += ["", "**TIME.** Tolerate, Invest, Migrate, Eliminate (see the "
                     "[application landscape](../../landscape/application-landscape.md))."]
    body += ["", f"*{len([p for p in placed if not p[0].startswith('#')])} elements, {len(rels)} relationships "
                 f"in this view. Open [{XML_FILE}](../{XML_FILE}) in Archi for the "
                 f"full model.*", ""]
    with open(os.path.join(HERE, "views", view["file"] + ".md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(body))


# ------------------------------------------------------------ exchange XML
def q(tag):
    return f"{{{NS}}}{tag}"


def lang_text(parent, tag, text):
    e = ET.SubElement(parent, q(tag))
    e.set("{http://www.w3.org/XML/1998/namespace}lang", "en")
    e.text = text
    return e


def rgb(parent, tag, hexcol):
    c = ET.SubElement(parent, q(tag))
    c.set("r", str(int(hexcol[1:3], 16)))
    c.set("g", str(int(hexcol[3:5], 16)))
    c.set("b", str(int(hexcol[5:7], 16)))


def xid(key):
    return "id-" + "".join(c if c.isalnum() else "-" for c in key)


def write_xml(layouts):
    ET.register_namespace("", NS)
    ET.register_namespace("xsi", XSI)
    model = ET.Element(q("model"), {
        "identifier": f"id-{ORG['slug']}-model",
        f"{{{XSI}}}schemaLocation": f"{NS} http://www.opengroup.org/xsd/archimate/3.1/archimate3_Diagram.xsd",
    })
    lang_text(model, "name", f"{ORG['name']} (fictional demo)")
    lang_text(model, "documentation", "Generated from archimate/model.py. Fictional organisation; "
                                      "any resemblance with a real company is incidental.")
    prop_names = sorted({k for _t, _n, p in E.values() for k in p})
    prop_ids = {k: f"pd-{k.lower()}" for k in prop_names}

    elements = ET.SubElement(model, q("elements"))
    for eid, (typ, name, props) in E.items():
        e = ET.SubElement(elements, q("element"), {"identifier": xid(eid), f"{{{XSI}}}type": typ})
        lang_text(e, "name", name)
        if props:
            ps = ET.SubElement(e, q("properties"))
            for k, v in props.items():
                p = ET.SubElement(ps, q("property"), {"propertyDefinitionRef": prop_ids[k]})
                lang_text(p, "value", str(v))

    rels = ET.SubElement(model, q("relationships"))
    for i, (typ, s, t, label, _scope) in enumerate(R):
        r = ET.SubElement(rels, q("relationship"), {
            "identifier": f"id-rel-{i}", "source": xid(s), "target": xid(t), f"{{{XSI}}}type": typ})
        if label:
            lang_text(r, "name", label)

    pdefs = ET.SubElement(model, q("propertyDefinitions"))
    for k in prop_names:
        pd = ET.SubElement(pdefs, q("propertyDefinition"), {"identifier": prop_ids[k], "type": "string"})
        lang_text(pd, "name", k)

    diagrams = ET.SubElement(ET.SubElement(model, q("views")), q("diagrams"))
    for view, placed in layouts:
        v = ET.SubElement(diagrams, q("view"), {"identifier": xid(view["id"]), f"{{{XSI}}}type": "Diagram"})
        lang_text(v, "name", view["name"])
        lang_text(v, "documentation", view["doc"])
        xml_nodes = {}
        for key, x, y, w, h, parent in placed:
            host = xml_nodes[parent] if parent else v
            nid = f"{xid(view['id'])}-n-{len(xml_nodes)}"
            attrs = {"identifier": nid, "x": str(x), "y": str(y), "w": str(w), "h": str(h)}
            if key.startswith("#"):
                attrs[f"{{{XSI}}}type"] = "Container"
                n = ET.SubElement(host, q("node"), attrs)
                lang_text(n, "label", key[1:])
                col = GROUP_FILL
            else:
                attrs[f"{{{XSI}}}type"] = "Element"
                attrs["elementRef"] = xid(key)
                n = ET.SubElement(host, q("node"), attrs)
                col = fill(view, key)
            style = ET.SubElement(n, q("style"))
            rgb(style, "fillColor", col)
            rgb(style, "lineColor", "#5C5C5C")
            xml_nodes[key] = n
        for i, typ, s, t, _label in view_relationships(view, placed):
            ET.SubElement(v, q("connection"), {
                "identifier": f"{xid(view['id'])}-c-{i}", f"{{{XSI}}}type": "Relationship",
                "relationshipRef": f"id-rel-{i}",
                "source": xml_nodes[s].get("identifier"), "target": xml_nodes[t].get("identifier")})

    ET.indent(model)
    ET.ElementTree(model).write(os.path.join(HERE, XML_FILE), encoding="UTF-8",
                                xml_declaration=True)


def main():
    check_model()
    os.makedirs(os.path.join(HERE, "views"), exist_ok=True)
    layouts = []
    for view in VIEWS:
        placed = layout(view)
        write_markdown(view, placed)
        layouts.append((view, placed))
    write_xml(layouts)
    print(f"{len(E)} elements, {len(R)} relationships, {len(VIEWS)} views written.")


if __name__ == "__main__":
    main()

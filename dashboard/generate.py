"""Generate the one-page CIO dashboard from the repository.

    python dashboard/generate.py                   # as of the latest board date in reviews/
    python dashboard/generate.py --date 2027-02-15 # as of another date (not committed)
    python dashboard/generate.py --today           # as of today, never before the latest board date

Reads reviews/, governance/condition-register.csv, contracts/, decisions/, standards/ and
landscape/application-landscape.md, and writes dashboard/cio-dashboard.html: one self-contained
page. Never edit the HTML by hand. Standard library only.
"""
import argparse
import csv
import datetime as dt
import glob
import html
import json
import os
import re
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "dashboard", "cio-dashboard.html")
TEMPLATE = os.path.join(ROOT, "dashboard", "template.html")
SOON_DAYS = 30
# Name, web addresses and fixed timeline dates come from organisation.json, so a copy of this
# repository for another (fictional) organisation changes one file, not the code.
with open(os.path.join(ROOT, "organisation.json"), encoding="utf-8") as _fh:
    ORG = json.load(_fh)
HOME = ORG["repository"].rstrip("/")  # links open the source files on GitHub, wherever the page is opened
REPO = HOME + "/blob/main/"
PAGES = ORG["pages"]  # where the pages are published (see .github/workflows/pages.yml)
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# Fixed events drawn on the timeline. Each is checked against the file it comes from,
# so the dashboard fails to generate if that source no longer says so.
EVENTS = ORG.get("timeline_events", [])


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def esc(s):
    return html.escape(str(s), quote=True)


def field(text, name):
    m = re.search(rf"^- \*\*{re.escape(name)}:\*\* (.+)$", text, re.M)
    return m.group(1).strip() if m else ""


def plain(md):
    """Markdown inline to plain text."""
    md = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", md)
    return re.sub(r"[*`_]", "", md).strip()


def day(d):
    return f"{d.day} {MONTHS[d.month - 1]} {d.year}"


def slug_of(review):
    return re.sub(r"-(checkpoint|written-procedure)$", "", review[11:])


def load_reviews():
    out = []
    for path in sorted(glob.glob(os.path.join(ROOT, "reviews", "*.md"))):
        name = os.path.basename(path)[:-3]
        text = read(f"reviews/{name}.md")
        if (field(text, "Decided by") or "pending").lower().startswith("pending"):
            continue  # a draft: no person has decided yet, so it is not a board decision
        title = re.search(r"^# (.+)$", text, re.M).group(1)
        verdict = plain(field(text, "Verdict"))
        back = field(text, "Back at the ARB")
        m = re.match(r"(\d{4}-\d{2}-\d{2})\s*(?:\((.+)\))?", back)
        out.append({
            "name": name, "slug": slug_of(name), "date": dt.date.fromisoformat(field(text, "Date")),
            "title": re.sub(r"\s*\((DEMO|TEST)\)$", "", title.replace("ARB review: ", "")).split(",")[0],
            "verdict": verdict.split(".")[0],
            "back": dt.date.fromisoformat(m.group(1)) if m else None,
            "back_why": (m.group(2) or "").split(" before ")[0] if m else "",
            "phase": field(text, "ADM phase").split(",")[0],
            "level": field(text, "Compliance level").split(" as submitted")[0],
        })
    return out


def load_contracts():
    out = {}
    for path in glob.glob(os.path.join(ROOT, "contracts", "*.md")):
        text = read(os.path.relpath(path, ROOT))
        m = re.search(r"\(\.\./proposals/([\w-]+)\.md\)", text)
        if m:
            signed = re.search(r"^- \*\*Agreed on:\*\* (\d{4}-\d{2}-\d{2})", text, re.M)
            out[m.group(1)] = {"signed": dt.date.fromisoformat(signed.group(1)) if signed else None,
                               "file": os.path.relpath(path, ROOT).replace(os.sep, "/")}
    return out


def load_adrs():
    out = []
    for path in sorted(glob.glob(os.path.join(ROOT, "decisions", "ADR-*.md"))):
        text = read(os.path.relpath(path, ROOT))
        title = re.search(r"^# (ADR-\d{4}): (.+)$", text, re.M)
        out.append({"id": title.group(1), "title": title.group(2), "status": field(text, "Status"),
                    "date": field(text, "Date")})
    return out


def load_dispensations():
    """Rows of the SIB that carry a dispensation, e.g. 'dispensation D1'."""
    out = []
    for line in read("standards/standards-information-base.md").splitlines():
        m = re.search(r"dispensation (D\d+)", line, re.I)
        if m and line.startswith("|"):
            cells = [plain(c) for c in line.strip("|").split("|")]
            # The cell with the dispensation holds the status; the cell before it names the standard.
            k = next(i for i, c in enumerate(cells) if m.group(0).lower() in c.lower())
            status = cells[k]
            terms = status[status.lower().index("dispensation"):]
            out.append({"id": m.group(1), "what": cells[k - 1] if k else "",
                        "note": re.sub(r"^dispensation D\d+\s*", "", terms, flags=re.I),
                        "status": status.split(";")[0]})
    return out


def load_time():
    counts, names = Counter(), {}
    for line in read("landscape/application-landscape.md").split("## Integration")[0].splitlines():
        m = re.search(r"\| \*\*([TIME])\*\* \|", line)
        if m:
            counts[m.group(1)] += 1
            names.setdefault(m.group(1), []).append(plain(line.strip("|").split("|")[0]).strip('"'))
    return counts, names


def build(as_of=None, today=False):
    """Collect everything both pages show. as_of defaults to the latest board date in reviews/;
    with today=True it is today's date, but never earlier than that latest board date."""
    reviews = load_reviews()
    # A new organisation has no reviews yet: the as-of date is then its start date.
    latest = max((r["date"] for r in reviews), default=dt.date.fromisoformat(ORG["start_date"]))
    if today:
        as_of = max(dt.date.today(), latest)
        note = "The as-of date is today, or the latest board date if that is later."
    elif as_of:
        note = "The as-of date was chosen when the page was generated."
    else:
        as_of, note = latest, "The as-of date is the latest board date in the repository."
    if reviews and as_of < min(r["date"] for r in reviews):
        raise SystemExit(f"no board review on or before {as_of}")
    if as_of < latest:
        note += (" Reviews and condition statuses are shown as they stood on that date; ADRs, contracts' text,"
                 " dispensations and the landscape as they stand in the repository now.")
    reviews = [r for r in reviews if r["date"] <= as_of]
    with open(os.path.join(ROOT, "governance", "condition-register.csv"), encoding="utf-8", newline="") as fh:
        register = [r for r in csv.DictReader(fh) if r["review"] in {x["name"] for x in reviews}]
    for r in register:
        r["slug"] = slug_of(r["review"])
        r["due"] = dt.date.fromisoformat(r["due_date"]) if r["due_date"] else None
        if r["status"] != "Open" and r["status_date"] and dt.date.fromisoformat(r["status_date"]) > as_of:
            r["status"] = "Open"  # closed after the as-of date
    contracts = load_contracts()

    initiatives = []
    for slug in sorted({r["slug"] for r in reviews}):
        rs = sorted((r for r in reviews if r["slug"] == slug), key=lambda r: r["date"])
        last, conds = rs[-1], [c for c in register if c["slug"] == slug]
        open_ = [c for c in conds if c["status"] == "Open"]
        con = contracts.get(slug, {})
        signed = con.get("signed") if con.get("signed") and con["signed"] <= as_of else None
        rejected = last["verdict"].startswith("Do not endorse")
        initiatives.append({
            "slug": slug, "title": rs[0]["title"], "reviews": len(rs), "last": last,
            "open": len(open_), "met": sum(c["status"] == "Met" for c in conds),
            "closed": sum(c["status"] in ("Not applicable", "Superseded") for c in conds),
            "a_open": sum(c["group"] == "A" for c in open_),
            "overdue": sum(1 for c in open_ if c["due"] and c["due"] < as_of),
            "contract": "Signed " + day(signed) if signed else ("Draft" if con else
                        "None: not endorsed" if rejected else "Not yet drafted"),
            "contract_file": con.get("file"), "signed": bool(signed), "rejected": rejected,
        })

    open_all = [c for c in register if c["status"] == "Open"]
    overdue = sorted((c for c in open_all if c["due"] and c["due"] < as_of), key=lambda c: c["due"])
    soon = sorted((c for c in open_all if c["due"] and as_of <= c["due"] <= as_of + dt.timedelta(SOON_DAYS)),
                  key=lambda c: (c["due"], c["slug"], c["id"]))
    adrs = load_adrs()
    for e in EVENTS:
        if e["text"] not in read(e["source"]):
            raise SystemExit(f"dashboard event '{e['label']}': '{e['text']}' not found in {e['source']}")
    nxt = min((i["last"]["back"] for i in initiatives if i["last"]["back"] and i["last"]["back"] >= as_of), default=None)
    nxt_i = next((i for i in initiatives if i["last"]["back"] == nxt), None)
    return {
        "as_of": as_of, "initiatives": initiatives, "register": register, "open": open_all,
        "overdue": overdue, "soon": soon, "adrs": adrs, "disp": load_dispensations(), "time": load_time()[0], "time_names": load_time()[1],
        "next": nxt, "next_i": nxt_i, "note": note,
    }


def chart_data(d):
    lanes = [{"slug": i["slug"], "title": i["title"],
              "board": i["last"]["back"].isoformat() if i["last"]["back"] else None,
              "boardWhy": i["last"]["back_why"]} for i in d["initiatives"]]
    dots = [{"lane": c["slug"], "id": c["id"], "g": c["group"], "t": c["title"], "o": c["owner"],
             "due": c["due"].isoformat(), "late": c["due"] < d["as_of"]}
            for c in d["open"] if c["due"]]
    events = [{k: v for k, v in e.items() if k not in ("source", "text")} for e in EVENTS]
    return {"asOf": d["as_of"].isoformat(), "lanes": lanes, "dots": dots, "events": events}


def render(d):
    ini = d["initiatives"]
    n = sum(not i["rejected"] for i in ini)  # a rejected initiative gets no contract
    rej = len(ini) - n
    signed = sum(i["signed"] for i in ini)
    nodate = sum(1 for c in d["open"] if not c["due"])
    acc = sum(a["status"] == "Accepted" for a in d["adrs"])
    met = sum(c["status"] == "Met" for c in d["register"])
    late = len(d["overdue"])
    finding = (f"{signed} of {n} endorsed initiatives under an Architecture Contract, "
               + (f"{late} condition{'s' if late != 1 else ''} overdue" if late else "no condition overdue"))
    if not ini:
        finding = "No initiative has been to the Architecture Review Board yet"
    sub = ""
    if d["next"]:
        sub = (f"Next board moment: {d['next_i']['title']}, {day(d['next'])}"
               f" ({(d['next'] - d['as_of']).days} days).")

    kpis = [
        (f"{signed}/{n}", "contracts signed", "of endorsed initiatives" + (f"; {rej} not endorsed" if rej else "")),
        (str(len(d["open"])), "conditions open", f"{met} met; {nodate} tied to a milestone, not a date"),
        (str(late), "overdue", "open and past their due date", "bad" if late else ""),
        (str(len(d["soon"])), f"due in {SOON_DAYS} days", f"to {day(d['as_of'] + dt.timedelta(SOON_DAYS))}"),
        (f"{acc}/{len(d['adrs'])}", "ADRs accepted", "the rest are Proposed"),
        (str(len(d["disp"])), "dispensation" + ("s" if len(d["disp"]) != 1 else ""), "in force, from the SIB"),
    ]
    kpi_html = "".join(
        f'<div class="kpi {k[3] if len(k) > 3 else ""}"><b>{esc(k[0])}</b><span>{esc(k[1])}</span><small>{esc(k[2])}</small></div>'
        for k in kpis)

    rows = []
    for i in ini:
        l = i["last"]
        contract = esc(i["contract"])
        if i["contract_file"]:
            contract = f'<a href="{REPO}{esc(i["contract_file"])}">{contract}</a>'
        bar_total = max(i["open"] + i["met"] + i["closed"], 1)
        rows.append(
            f'<tr><td><a href="{REPO}proposals/{esc(i["slug"])}.md">{esc(i["title"])}</a>'
            f'<small>{i["reviews"]} board review{"s" if i["reviews"] > 1 else ""}, latest {esc(day(l["date"]))}</small></td>'
            f'<td>{esc(l["phase"])}<small>{esc(l["verdict"])}</small></td>'
            f'<td><span class="lvl {esc(l["level"].lower().replace(" ", "-"))}">{esc(l["level"])}</span></td>'
            f'<td>{contract}</td>'
            f'<td class="num">{i["a_open"]}</td>'
            f'<td><div class="prog" title="{i["met"]} met, {i["closed"]} superseded or n/a, {i["open"]} open">'
            f'<i style="width:{100 * i["met"] / bar_total:.1f}%"></i><i class="x" style="width:{100 * i["closed"] / bar_total:.1f}%"></i></div>'
            f'<small>{i["open"]} open · {i["met"]} met{" · " + str(i["overdue"]) + " overdue" if i["overdue"] else ""}</small></td>'
            f'<td class="nw">{esc(day(l["back"])) if l["back"] else "—"}<small>{esc(l["back_why"])}</small></td></tr>')

    def cond_rows(cs, show=6):
        if not cs:
            return '<li class="empty">None.</li>'
        if len(cs) > show + 1:
            return (cond_rows(cs[:show], show) + f'<li class="more"><details><summary>{len(cs) - show} more</summary><ul>'
                    + cond_rows(cs[show:], len(cs)) + '</ul></details></li>')
        return "".join(
            f'<li><span class="due{" late" if c["due"] < d["as_of"] else ""}">{esc(day(c["due"])[:-5])}</span>'
            f'<span><b>{esc(c["id"])}</b> {esc(c["title"])}<small>{esc(next(i["title"] for i in ini if i["slug"] == c["slug"]))} · {esc(c["owner"])}</small></span></li>'
            for c in cs)

    adr_html = "".join(
        f'<li><span class="st {esc(a["status"].split()[0].lower())}">{esc(a["status"])}</span>'
        f'<span><a href="../decisions/{esc(a["id"])}-">{esc(a["id"])}</a> {esc(a["title"])}</span></li>' for a in d["adrs"])
    adr_html = re.sub(r'href="\.\./decisions/(ADR-\d{4})-"', lambda m: 'href="' + REPO + os.path.relpath(
        glob.glob(os.path.join(ROOT, "decisions", m.group(1) + "-*.md"))[0], ROOT).replace(os.sep, "/") + '"', adr_html)
    disp_html = "".join(f'<li><span class="st disp">{esc(x["id"])}</span><span>{esc(x["what"])}: {esc(x["note"])}<small>Standard status: {esc(x["status"])}</small></span></li>'
                        for x in d["disp"])

    names = {"T": "Tolerate", "I": "Invest", "M": "Migrate", "E": "Eliminate"}
    tot = max(sum(d["time"].values()), 1)
    time_html = "".join(
        f'<div class="trow"><span>{names[k]}</span><div class="tbar"><i class="t{k}" style="width:{100 * d["time"][k] / max(d["time"].values()):.0f}%"></i></div>'
        f'<b>{d["time"][k]}</b></div>' for k in "IMTE")

    page = read("dashboard/template.html")
    data = json.dumps(chart_data(d), ensure_ascii=False).replace("</", "<\\/")
    for key, val in {
        "AS_OF": esc(day(d["as_of"])), "FINDING": "<span>" + esc(finding).replace(", ", ",</span> <span>") + "</span>", "SUB": esc(sub), "KPIS": kpi_html,
        "ROWS": "".join(rows), "SOON": cond_rows(d["soon"]), "OVERDUE": cond_rows(d["overdue"]),
        "OVERDUE_N": str(late), "SOON_N": str(len(d["soon"])), "SOON_DAYS": str(SOON_DAYS),
        "NOTE": esc(d["note"]), "ORG": esc(ORG["name"]), "PAGES": esc(PAGES), "HOME": esc(HOME), "REPO": esc(REPO), "ADRS": adr_html, "DISP": disp_html, "TIME": time_html, "APPS": str(tot), "ELIM": esc(", ".join(d["time_names"].get("E", [])) or "none"), "DATA": data,
    }.items():
        page = page.replace("{{" + key + "}}", val)
    left = re.findall(r"\{\{[A-Z_]+\}\}", page)
    if left:
        raise SystemExit(f"template placeholders not filled: {left}")
    return page


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--date", help="as-of date, YYYY-MM-DD (default: the latest review date)")
    p.add_argument("--today", action="store_true", help="as of today, never before the latest board date")
    p.add_argument("--out", default=OUT, help="output file")
    a = p.parse_args()
    d = build(dt.date.fromisoformat(a.date) if a.date else None, a.today)
    with open(a.out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(render(d))
    print(f"Dashboard as of {d['as_of']}: {len(d['initiatives'])} initiatives, {len(d['open'])} open conditions "
          f"-> {os.path.relpath(a.out, ROOT)}")


if __name__ == "__main__":
    main()

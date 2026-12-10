"""Generate the CIO board pack: a short slide deck built from the same data as the dashboard.

    python dashboard/board_pack.py                   # as of the latest board date in reviews/
    python dashboard/board_pack.py --date 2027-02-15 # as of another date (not committed)
    python dashboard/board_pack.py --today           # as of today, never before the latest board date

Writes dashboard/board-pack.html: one self-contained page of 16:9 slides that also prints one
slide per page. Never edit the HTML by hand; edit board-pack-template.html or this file.
Standard library only.
"""
import argparse
import datetime as dt
import os
import re
from collections import Counter

from generate import EVENTS, HOME, ORG, PAGES, REPO, ROOT, SOON_DAYS, build, day, esc, read

OUT = os.path.join(ROOT, "dashboard", "board-pack.html")


def plural(n, word, many=None):
    return f"{n} {word if n == 1 else (many or word + 's')}"


def owner_role(owner):
    """The first role named in an owner field: 'DPO, with the AI architect' -> 'DPO'."""
    first = re.split(r"\s*(?:\+|,|;|\(| with | and )\s*", owner.strip())[0].strip()
    return first[:1].upper() + first[1:] if first else "Not named"


def short(i):
    return {"customer-data-platform": "CDP", "genai-customer-assistant": "GenAI assistant",
            "wms-tilburg-replacement": "WMS Tilburg", "ai-email-drafting-tool": "AI e-mail drafting"}.get(i["slug"], i["title"])


def slide(n, total, as_of, title, body, sources, cls=""):
    return (f'<section class="slide {cls}" id="s{n}" aria-label="Slide {n} of {total}">'
            f'<header><span>{esc(ORG["short_name"])} · Architecture board pack</span><span>As of {esc(day(as_of))}</span></header>'
            f'<h2>{esc(title)}</h2><div class="body">{body}</div>'
            f'<footer><span>Source: {esc(sources)}</span><span>{n} / {total}</span></footer></section>')


def build_slides(d):
    as_of, ini = d["as_of"], d["initiatives"]
    signed = [i for i in ini if i["signed"]]
    rejected = [i for i in ini if i["rejected"]]
    unsigned = [i for i in ini if not i["signed"] and not i["rejected"]]
    endorsed = len(ini) - len(rejected)
    late, soon = d["overdue"], d["soon"]
    total, out = 6, []

    # 1. Cover with the finding
    finding = (f"{len(signed)} of {plural(endorsed, 'endorsed initiative')} under an Architecture Contract; "
               + (f"{plural(len(late), 'condition')} overdue" if late else "no condition overdue"))
    if not ini:
        finding = "No initiative has been to the Architecture Review Board yet"
    figs = [(f"{len(signed)}/{endorsed}", "contracts signed"), (str(len(d["open"])), "conditions open"),
            (str(len(late)), "overdue"), (str(len(soon)), f"due in {SOON_DAYS} days")]
    nxt = f"Next board moment: {d['next_i']['title']}, {day(d['next'])}." if d["next"] else ""
    body = ('<p class="lead">' + esc(nxt) + '</p><div class="figs">'
            + "".join(f'<div class="{"bad" if lab == "overdue" and int(v) else ""}"><b>{esc(v)}</b><span>{esc(lab)}</span></div>'
                      for v, lab in figs) + "</div>")
    out.append(slide(1, total, as_of, finding, body, "condition register, contracts, reviews", "cover"))

    # 2. Where each initiative stands
    if unsigned:
        title = (", ".join(short(i) for i in signed) + " under contract; " if signed else "") + \
                " and ".join(f"{short(i)} ({i['a_open']})" for i in unsigned) + \
                (" still have" if len(unsigned) > 1 else " still has") + " A-conditions open"
    elif not ini:
        title = "No initiative has been reviewed yet: run /arb on a first proposal"
    else:
        title = "Every endorsed initiative is under an Architecture Contract"
    if rejected:
        title += "; " + " and ".join(short(i) for i in rejected) + " not endorsed"
    cards = []
    for i in ini:
        l = i["last"]
        lvl = l["level"].lower().replace(" ", "-")
        cards.append(
            f'<article class="card"><h3>{esc(i["title"])}</h3>'
            f'<p class="lvl {esc(lvl)}">{esc(l["level"])}</p>'
            f'<dl><dt>Stage</dt><dd>{esc(l["phase"])}, {esc(l["verdict"].lower())}</dd>'
            f'<dt>Contract</dt><dd>{esc(i["contract"])}</dd>'
            f'<dt>Conditions</dt><dd>{i["open"]} open, {i["met"]} met</dd>'
            f'<dt>Next board</dt><dd>{esc(day(l["back"])) if l["back"] else "—"}</dd></dl>'
            f'<div class="big"><b>{i["a_open"]}</b><span>A-conditions open</span></div></article>')
    out.append(slide(2, total, as_of, title, '<div class="cards">' + "".join(cards) + "</div>",
                     "latest review per initiative, contracts/"))

    # 3. What must close before each next board meeting
    rows, worst = [], None
    for i in sorted((i for i in ini if i["last"]["back"] and i["last"]["back"] >= as_of), key=lambda i: i["last"]["back"]):
        back = i["last"]["back"]
        due = [c for c in d["open"] if c["slug"] == i["slug"] and c["due"] and c["due"] <= back]
        a = [c for c in due if c["group"] == "A"]
        worst = worst or (i, back, due)
        items = "".join(f'<li><b>{esc(c["id"])}</b> {esc(c["title"])}</li>' for c in sorted(due, key=lambda c: (c["group"], c["due"]))[:4])
        more = f'<li class="more">and {len(due) - 4} more</li>' if len(due) > 4 else ""
        rows.append(
            f'<div class="gate"><div class="when"><b>{esc(day(back)[:-5])}</b><span>in {(back - as_of).days} days</span></div>'
            f'<div><h3>{esc(i["title"])}</h3><p class="why">{esc(i["last"]["back_why"])}: '
            f'{plural(len(due), "condition")} due by then, {len(a)} of them A</p><ul>{items}{more}</ul></div></div>')
    if worst:
        i, back, due = worst
        title = f"{short(i)} returns in {(back - as_of).days} days with {plural(len(due), 'condition')} to close first"
    else:
        title = "No board meetings are scheduled"
    out.append(slide(3, total, as_of, title, '<div class="gates">' + "".join(rows) + "</div>",
                     "'Back at the ARB' in the latest reviews, condition register"))

    # 4. The next 30 days
    end = as_of + dt.timedelta(SOON_DAYS)
    title = (f"{plural(len(soon), 'condition')} {'falls' if len(soon) == 1 else 'fall'} due by {day(end)}; "
             + (f"{len(late)} already overdue" if late else "none overdue"))
    lst = sorted(late, key=lambda c: c["due"]) + soon
    trs = "".join(
        f'<tr class="{"late" if c["due"] < as_of else ""}"><td class="nw">{esc(day(c["due"])[:-5])}</td><td><b>{esc(c["id"])}</b></td>'
        f'<td>{esc(c["title"])}</td><td>{esc(short(next(i for i in ini if i["slug"] == c["slug"])))}</td>'
        f'<td>{esc(owner_role(c["owner"]))}</td></tr>' for c in lst[:9])
    more = f'<p class="more">and {len(lst) - 9} more in the condition register</p>' if len(lst) > 9 else ""
    body = ('<table><thead><tr><th>Due</th><th>#</th><th>Condition</th><th>Initiative</th><th>Owner</th></tr></thead>'
            f'<tbody>{trs or "<tr><td colspan=5>None.</td></tr>"}</tbody></table>{more}')
    out.append(slide(4, total, as_of, title, body, "condition register"))

    # 5. Who carries the open conditions
    owners = Counter(owner_role(c["owner"]) for c in d["open"])
    top = owners.most_common(8)
    peak = top[0][1] if top else 1
    bars = "".join(f'<div class="bar"><span>{esc(o)}</span><div><i style="width:{100 * n / peak:.0f}%"></i></div><b>{n}</b></div>'
                   for o, n in top)
    rest = sum(owners.values()) - sum(n for _, n in top)
    note = f'<p class="more">{plural(rest, "other condition")} sit with {plural(len(owners) - len(top), "other owner")}.</p>' if rest else ""
    title = f"{top[0][0]} owns the most open conditions: {top[0][1]} of {len(d['open'])}" if top else "No open conditions"
    out.append(slide(5, total, as_of, title, f'<div class="bars">{bars}</div>{note}',
                     "condition register, first owner named per condition"))

    # 6. Decisions, dispensations and fixed dates
    acc = [a for a in d["adrs"] if a["status"] == "Accepted"]
    adrs = "".join(f'<li><span class="st {esc(a["status"].split()[0].lower())}">{esc(a["status"])}</span>'
                   f'<span><b>{esc(a["id"])}</b> {esc(a["title"])}</span></li>' for a in d["adrs"])
    disp = "".join(f'<li><span class="st disp">{esc(x["id"])}</span><span><b>{esc(x["what"])}</b>: {esc(x["note"])}</span></li>'
                   for x in d["disp"]) or "<li>None.</li>"
    dates = []
    for e in EVENTS:
        when = (f'{day(dt.date.fromisoformat(e["from"]))} – {day(dt.date.fromisoformat(e["to"]))}'
                if e["kind"] == "band" else day(dt.date.fromisoformat(e["at"])))
        dates.append(f'<li><span class="st">{esc(when)}</span><span>{esc(e["label"])}</span></li>')
    title = f"{len(acc)} of {len(d['adrs'])} decisions accepted, {plural(len(d['disp']), 'dispensation')} in force"
    body = (f'<div class="three"><div><h3>Decisions (ADRs)</h3><ul>{adrs}</ul></div>'
            f'<div><h3>Dispensations</h3><ul>{disp}</ul></div><div><h3>Fixed dates</h3><ul>{"".join(dates)}</ul></div></div>')
    out.append(slide(6, total, as_of, title, body, "decisions/, Standards Information Base, landscape, reviews"))
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--date", help="as-of date, YYYY-MM-DD (default: the latest review date)")
    p.add_argument("--today", action="store_true", help="as of today, never before the latest board date")
    p.add_argument("--out", default=OUT, help="output file")
    a = p.parse_args()
    d = build(dt.date.fromisoformat(a.date) if a.date else None, a.today)
    slides = build_slides(d)
    page = read("dashboard/board-pack-template.html")
    for key, val in {"AS_OF": esc(day(d["as_of"])), "SLIDES": "".join(slides), "TOTAL": str(len(slides)),
                     "NOTE": esc(d["note"]), "REPO": esc(REPO), "PAGES": esc(PAGES), "HOME": esc(HOME)}.items():
        page = page.replace("{{" + key + "}}", val)
    left = re.findall(r"\{\{[A-Z_]+\}\}", page)
    if left:
        raise SystemExit(f"template placeholders not filled: {left}")
    with open(a.out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    print(f"Board pack as of {d['as_of']}: {len(slides)} slides -> {os.path.relpath(a.out, ROOT)}")


if __name__ == "__main__":
    main()

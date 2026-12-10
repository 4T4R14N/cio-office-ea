"""Report on the ARB conditions in governance/condition-register.csv.

    python checks/condition_report.py                 # report for today
    python checks/condition_report.py --date 2027-02-01
    python checks/condition_report.py --out report.md # also write the report to a file

Lists overdue conditions (Open, due date passed), conditions due in the next 30 days,
and progress per initiative. Prints OVERDUE=<n> on the last line for the workflow.
Standard library only.
"""
import argparse
import csv
import datetime as dt
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTER = os.path.join(ROOT, "governance", "condition-register.csv")
SOON_DAYS = 30


def load():
    with open(REGISTER, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def due(r):
    return dt.date.fromisoformat(r["due_date"]) if r["due_date"] else None


def register_link():
    """Absolute link on GitHub (for the issue), relative otherwise."""
    server, repo = os.environ.get("GITHUB_SERVER_URL"), os.environ.get("GITHUB_REPOSITORY")
    if server and repo:
        return f"{server}/{repo}/blob/{os.environ.get('GITHUB_REF_NAME', 'main')}/governance/condition-register.csv"
    return "../governance/condition-register.csv"


def table(rows, today):
    lines = ["| Initiative | # | Condition | Owner | Due | Days |", "|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: (due(r), r["review"], r["id"])):
        days = (due(r) - today).days
        lines.append(f"| {r['review'][11:]} | {r['id']} | {r['title']} | {r['owner']} | {r['due_date']} | {days:+d} |")
    return "\n".join(lines)


def report(rows, today):
    open_rows = [r for r in rows if r["status"] == "Open"]
    overdue = [r for r in open_rows if due(r) and due(r) < today]
    soon = [r for r in open_rows if due(r) and today <= due(r) <= today + dt.timedelta(days=SOON_DAYS)]
    out = [f"# ARB condition report, {today}", ""]
    out += [f"**{len(overdue)} overdue**, {len(soon)} due in the next {SOON_DAYS} days, "
            f"{len(open_rows)} open of {len(rows)} conditions. "
            f"Source: [condition register]({register_link()}).", ""]
    out += ["## Overdue", "", table(overdue, today) if overdue else "None.", ""]
    out += [f"## Due in the next {SOON_DAYS} days", "", table(soon, today) if soon else "None.", ""]
    out += ["## Progress per initiative", "",
            "| Initiative | Open | Met | Not applicable / superseded | A-conditions open |", "|---|---|---|---|---|"]
    for review in sorted({r["review"] for r in rows}):
        rs = [r for r in rows if r["review"] == review]
        count = lambda *st: sum(r["status"] in st for r in rs)  # noqa: E731
        a_open = sum(r["status"] == "Open" and r["group"] == "A" for r in rs)
        out.append(f"| {review} | {count('Open')} | {count('Met')} | {count('Not applicable', 'Superseded')} "
                   f"| {a_open} |")
    no_date = sum(1 for r in open_rows if not due(r))
    out += ["", f"{no_date} open conditions have no due date yet (milestone-based, such as 'before Phase 2').", ""]
    return "\n".join(out), len(overdue)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--date", help="report date, YYYY-MM-DD (default: today)")
    parser.add_argument("--out", help="also write the report to this file")
    args = parser.parse_args()
    today = dt.date.fromisoformat(args.date) if args.date else dt.date.today()
    text, overdue = report(load(), today)
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print(text)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(f"OVERDUE={overdue}")


if __name__ == "__main__":
    main()

"""Impact finder: everything in the architecture repository that mentions a technology, standard or decision.

    python tools/impact.py "Azure AD B2C" "B2C" "Entra External ID" [--out file.md]

Lists, per kind of record, each file and line that mentions any of the terms, and the open ARB conditions
that mention them (title, owner or due text). It finds candidates; the architects judge the impact.
Working papers are left out: they are inputs, not current commitments. Standard library only.
"""
import argparse
import csv
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KINDS = [  # (heading, folder or file, what it means for an impact analysis)
    ("Standards", "standards", "the status of the technology"),
    ("Decisions (ADRs)", "decisions", "decisions that rely on it"),
    ("Architecture Contracts", "contracts", "commitments a delivery owner signed"),
    ("ARB reviews", "reviews", "conditions, dispensations and rulings"),
    ("Roadmap", "roadmaps", "planned dates"),
    ("Landscape", "landscape", "where it runs today"),
    ("Proposals", "proposals", "initiatives that plan to use it"),
    ("ArchiMate model", "archimate/model.py", "elements and relations in the model"),
]


def lines_matching(path, pattern):
    with open(path, encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            if pattern.search(line):
                yield n, line.strip()


def files_in(target):
    full = os.path.join(ROOT, target)
    if os.path.isfile(full):
        yield target
        return
    for folder, dirs, names in os.walk(full):
        dirs[:] = sorted(d for d in dirs if d != "working-papers")
        for name in sorted(names):
            if name.endswith((".md", ".py")):
                yield os.path.relpath(os.path.join(folder, name), ROOT).replace(os.sep, "/")


def short(text, width=160):
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)  # keep link text, drop targets: they are relative to the source
    text = re.sub(r"\s+", " ", text)
    return text if len(text) <= width else text[: width - 1] + "…"


def report(terms):
    pattern = re.compile("|".join(re.escape(t) for t in terms), re.I)
    out = [f"# Impact finder: {', '.join(terms)}", "",
           "Candidates only: every place in the repository that mentions the terms. The architects judge the impact.", ""]
    total = 0
    for heading, target, meaning in KINDS:
        hits = [(p, n, l) for p in files_in(target) for n, l in lines_matching(os.path.join(ROOT, p), pattern)]
        if not hits:
            continue
        total += len(hits)
        out += [f"## {heading} ({len(hits)}): {meaning}", ""]
        for p, n, l in hits:
            out.append(f"- `{p}:{n}` {short(l)}")
        out.append("")
    with open(os.path.join(ROOT, "governance", "condition-register.csv"), encoding="utf-8", newline="") as fh:
        rows = [r for r in csv.DictReader(fh)
                if r["status"] == "Open" and pattern.search(" ".join((r["title"], r["owner"], r["due_text"])))]
    if rows:
        out += [f"## Open ARB conditions ({len(rows)}): work already owed", "",
                "| Review | Id | Condition | Owner | Due |", "|---|---|---|---|---|"]
        out += [f"| {r['review']} | {r['id']} | {short(r['title'], 90)} | {r['owner']} | {r['due_date'] or r['due_text']} |"
                for r in rows]
        out.append("")
    out.append(f"*{total} mentions in records and {len(rows)} open conditions.*")
    return "\n".join(out) + "\n"


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("terms", nargs="+", help="names to look for, case-insensitive")
    ap.add_argument("--out", help="write the report to this file instead of printing it")
    a = ap.parse_args()
    text = report(a.terms)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"Impact report -> {a.out}")
    else:
        print(text)


if __name__ == "__main__":
    main()

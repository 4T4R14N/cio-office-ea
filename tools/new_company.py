"""Start the repository over for another fictional organisation. Used by the /new-company skill.

    python tools/new_company.py reset            # dry run: lists what would be removed
    python tools/new_company.py reset --yes      # removes the old organisation's decision trail
    python tools/new_company.py remaining Kestrel Tilburg ...   # files that still mention the old names

`reset` removes every record of the old organisation's decisions: proposals, ARB reviews and working
papers, ADRs, contracts, advice, and the rows of the condition register. It also empties the README's
proposals table and the dashboard's timeline events. It keeps everything that is not about one
organisation: the architects, the /arb process, principles, templates, framework, checks and tools.
The organisation's context (landscape, roadmap, standards, ArchiMate model, glossary names, README
sections) is not removed but rewritten afterwards; `remaining` lists where the old names still occur.
Run it in your own copy of the template, never in the original. Standard library only.
"""
import argparse
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRAIL = [  # (folder, file name pattern, what it is)
    ("proposals", r".*\.md$", "proposals"),
    ("proposals/checkpoints", r".*\.md$", "checkpoint submissions"),
    ("reviews", r"^\d.*\.md$", "ARB reviews"),
    ("decisions", r"^ADR-\d{4}.*\.md$", "decision records (ADRs)"),
    ("contracts", r".*\.md$", "Architecture Contracts"),
    ("advice", r"^\d.*\.md$", "advice"),
]
TRAIL_DIRS = [("reviews/working-papers", "working papers"), ("advice/inputs", "architects' input to advice")]
KEEP_FOLDERS = ["proposals", "reviews", "decisions", "contracts"]
# Generated files: they follow their sources, so they are not listed by `remaining`.
GENERATED = ("archimate/views/", ".archimate.xml", "dashboard/cio-dashboard.html", "dashboard/board-pack.html")
TEXT = (".md", ".py", ".json", ".yml", ".yaml", ".csv", ".html")
ORIGINAL = "https://github.com/4T4R14N/cio-office-ea"  # the template itself: never reset it


def rel(*parts):
    return os.path.join(ROOT, *parts)


def trail():
    """The files and folders that reset removes, as (path, kind)."""
    out = []
    for folder, pattern, kind in TRAIL:
        if os.path.isdir(rel(folder)):
            out += [(f"{folder}/{n}", kind) for n in sorted(os.listdir(rel(folder))) if re.match(pattern, n)]
    for folder, kind in TRAIL_DIRS:
        if os.path.isdir(rel(folder)):
            out += [(f"{folder}/{n}", kind) for n in sorted(os.listdir(rel(folder)))]
    return out


def strip_table(text, header_start):
    """Remove the data rows of the markdown table whose header line starts with header_start."""
    lines, out, i = text.split("\n"), [], 0
    while i < len(lines):
        out.append(lines[i])
        if lines[i].startswith(header_start) and i + 1 < len(lines) and lines[i + 1].startswith("|---"):
            out.append(lines[i + 1])
            i += 2
            while i < len(lines) and lines[i].startswith("|"):
                i += 1
            continue
        i += 1
    return "\n".join(out)


def reset(yes):
    with open(rel("organisation.json"), encoding="utf-8") as fh:
        if yes and json.load(fh)["repository"].rstrip("/").lower() == ORIGINAL.lower():
            sys.exit("Refused: organisation.json still points at the original template repository. "
                     "Set 'repository' and 'pages' to your own copy first (the /new-company skill does this).")
    items = trail()
    register = "governance/condition-register.csv"
    with open(rel(register), encoding="utf-8") as fh:
        rows = fh.read().splitlines()
    print(f"{'Removing' if yes else 'Would remove'}:")
    for kind in dict.fromkeys(k for _p, k in items):
        paths = [p for p, k in items if k == kind]
        print(f"  {len(paths):3} {kind}: {', '.join(paths[:3])}{' ...' if len(paths) > 3 else ''}")
    print(f"  {max(len(rows) - 1, 0):3} rows of {register} (the header stays)")
    print("  the data rows of the tables in README.md, advice/README.md and decisions/README.md")
    print("  the timeline events in organisation.json")
    if not yes:
        print("\nDry run: nothing changed. Run again with --yes to remove them.")
        return
    for path, _kind in items:
        full = rel(path)
        shutil.rmtree(full) if os.path.isdir(full) else os.remove(full)
    with open(rel(register), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(rows[0] + "\n")
    for folder in KEEP_FOLDERS:  # keep the folders, so links to them keep working
        os.makedirs(rel(folder), exist_ok=True)
        if not os.listdir(rel(folder)):
            open(rel(folder, ".gitkeep"), "w").close()
    for path, header in (("README.md", "| Proposal |"), ("advice/README.md", "| Date |"),
                         ("decisions/README.md", "| ADR |")):
        if os.path.exists(rel(path)):
            with open(rel(path), encoding="utf-8") as fh:
                text = fh.read()
            with open(rel(path), "w", encoding="utf-8", newline="\n") as fh:
                fh.write(strip_table(text, header))
    with open(rel("organisation.json"), encoding="utf-8") as fh:
        org = json.load(fh)
    org["timeline_events"] = []
    with open(rel("organisation.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(org, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print("\nDone. Next: rewrite the organisation's context (see the /new-company skill), then run "
          "`python tools/new_company.py remaining <old names>` until it lists nothing.")


def remaining(terms):
    pattern = re.compile("|".join(re.escape(t) for t in terms), re.I)
    found = 0
    for folder, dirs, names in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") or d in (".claude", ".github"))
        for name in sorted(names):
            path = os.path.relpath(os.path.join(folder, name), ROOT).replace(os.sep, "/")
            if not name.endswith(TEXT) or any(g in path for g in GENERATED) or path == "tools/new_company.py":
                continue
            with open(os.path.join(folder, name), encoding="utf-8", errors="replace") as fh:
                hits = [n for n, line in enumerate(fh, 1) if pattern.search(line)]
            if hits:
                found += len(hits)
                print(f"{len(hits):4}  {path}  (lines {', '.join(map(str, hits[:8]))}{' ...' if len(hits) > 8 else ''})")
    print(f"\n{found} lines still mention {', '.join(terms)}." if found else f"No file mentions {', '.join(terms)}.")


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("reset", help="remove the old organisation's decision trail")
    r.add_argument("--yes", action="store_true", help="really remove; without it, a dry run")
    m = sub.add_parser("remaining", help="list files that still mention the old organisation")
    m.add_argument("terms", nargs="+")
    a = ap.parse_args()
    reset(a.yes) if a.cmd == "reset" else remaining(a.terms)


if __name__ == "__main__":
    main()

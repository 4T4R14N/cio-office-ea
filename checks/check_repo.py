"""Architecture repository checks. Run on every push and pull request, and locally:

    python checks/check_repo.py

Exits with 1 and lists every problem when a check fails. Standard library only.
The rules are described in checks/README.md.
"""
import csv
import datetime as dt
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRINCIPLES_FILE = "principles/architecture-principles.md"
REGISTER = "governance/condition-register.csv"
REGISTER_COLUMNS = ["review", "id", "group", "title", "owner", "due_text", "due_date", "status", "status_date",
                    "evidence"]
STATUSES = ("Open", "Met", "Not applicable", "Superseded")
VERDICTS = ("Endorse with conditions", "Do not endorse", "Endorse")
ADR_SECTIONS = ("Context", "Decision", "Options considered", "Consequences", "Principles")
REVIEW_SECTIONS = ("Summary", "Conditions", "Principle compliance")
DOMAINS = {"Business", "Data", "Application", "Technology", "Security"}
# TOGAF compliance levels, longest first so "Fully conformant" is not read as "Conformant".
LEVELS = ("Fully conformant", "Non-conformant", "Irrelevant", "Consistent", "Compliant", "Conformant")
GLOSSARY = "GLOSSARY.md"
# Upper-case words that are not abbreviations: document labels and placeholders.
NOT_ABBREVIATIONS = {"CASE", "CLAUDE", "CONTRIBUTING", "DD", "DEMO", "III", "MM", "NNNN", "README", "SIGNED", "TEST", "YYYY"}
PHASE = re.compile(r"^(Preliminary phase|Requirements Management|Phase [A-H])\b")

problems = []  # (file, line, message)
notes = []  # (file, line, message): printed, but do not fail the run
# Who may decide: a person, never an agent. On main (REQUIRE_DECISIONS=1, set by the workflow), a pending
# review fails; elsewhere, such as on a pull request branch, it is reported as awaiting the human.
NOT_A_PERSON = re.compile(r"\b(Claude|agents?|AI|governance-lead|bot|automated|model)\b", re.I)


def fail(path, message, line=1):
    problems.append((path, line, message))


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def files(folder, pattern=r".*\.md$"):
    full = os.path.join(ROOT, folder)
    return sorted(f"{folder}/{n}" for n in os.listdir(full) if re.match(pattern, n)) if os.path.isdir(full) else []


def line_of(text, needle):
    i = text.find(needle)
    return text.count("\n", 0, i) + 1 if i >= 0 else 1


def field(text, name):
    """Value of a '- **Name:** value' header line, or None."""
    m = re.search(rf"^- \*\*{re.escape(name)}:\*\*\s*(.+)$", text, re.M)
    return m.group(1).strip() if m else None


def section(text, title):
    """Body of a '## Title' section (title may continue, e.g. '## Principle compliance and waivers')."""
    m = re.search(rf"^## {re.escape(title)}[^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m.group(1) if m else None


def iso_date(value):
    m = re.match(r"\**(\d{4}-\d{2}-\d{2})\b", value or "")
    if not m:
        return None
    try:
        return dt.date.fromisoformat(m.group(1))
    except ValueError:
        return None


# ------------------------------------------------------------------ checks
def principle_count():
    return len(re.findall(r"^### P\d+\. ", read(PRINCIPLES_FILE), re.M))


def check_principles():
    """TOGAF principle format: every principle has a name, statement, rationale and implications."""
    text = read(PRINCIPLES_FILE)
    blocks = re.split(r"^(?=### P\d+\. )", text, flags=re.M)[1:]
    if not blocks:
        fail(PRINCIPLES_FILE, "no principles found; use '### P1. Name' headings")
    for i, block in enumerate(blocks, 1):
        head = block.splitlines()[0]
        line = line_of(text, head)
        if not head.startswith(f"### P{i}. "):
            fail(PRINCIPLES_FILE, f"principles must be numbered in order; expected P{i}", line)
        for part in ("Statement", "Rationale", "Implications"):
            if f"**{part}:**" not in block:
                fail(PRINCIPLES_FILE, f"{head[4:]} has no {part} (TOGAF format: name, statement, rationale, implications)",
                     line)


def check_adrs():
    n_principles = principle_count()
    numbers = {}
    for path in files("decisions", r"^ADR-.*\.md$"):
        name = os.path.basename(path)
        text = read(path)
        m = re.match(r"^ADR-(\d{4})-[a-z0-9-]+\.md$", name)
        if not m:
            fail(path, "file name must be ADR-NNNN-lower-case-title.md")
            continue
        num = m.group(1)
        if num in numbers:
            fail(path, f"ADR number {num} is also used by {numbers[num]}")
        numbers[num] = path
        if not re.match(rf"^# ADR-{num}: \S", text):
            fail(path, f"first line must be '# ADR-{num}: <title>'")

        status = field(text, "Status")
        if not status:
            fail(path, "missing '- **Status:**' line")
        else:
            sup = re.fullmatch(r"Superseded by ADR-(\d{4})", status)
            if sup:
                if not any(os.path.basename(p).startswith(f"ADR-{sup.group(1)}-") for p in files("decisions")):
                    fail(path, f"superseded by ADR-{sup.group(1)}, which does not exist", line_of(text, "**Status:**"))
            elif status not in ("Proposed", "Accepted", "Deprecated"):
                fail(path, f"status '{status}' must be Proposed, Accepted, Deprecated or Superseded by ADR-NNNN",
                     line_of(text, "**Status:**"))
        if not iso_date(field(text, "Date")):
            fail(path, "'- **Date:**' must be a date as YYYY-MM-DD", line_of(text, "**Date:**"))
        domains = field(text, "Architecture domain")
        if not domains:
            fail(path, "missing '- **Architecture domain:**' (Business, Data, Application, Technology, Security)")
        elif not set(d.strip() for d in domains.split(",")) <= DOMAINS:
            fail(path, f"architecture domain '{domains}' must be from {', '.join(sorted(DOMAINS))}",
                 line_of(text, "**Architecture domain:**"))

        for s in ADR_SECTIONS:
            if section(text, s) is None:
                fail(path, f"missing section '## {s}'")
        body = section(text, "Principles")
        if body is not None:
            line = line_of(text, "## Principles")
            cited = {int(n) for n in re.findall(r"\bP(\d+)\b", body)}
            if not cited:
                fail(path, "the Principles section must cite at least one principle (P1, P2, ...)", line)
            for n in sorted(cited):
                if not 1 <= n <= n_principles:
                    fail(path, f"P{n} does not exist; there are {n_principles} principles", line)
            if "architecture-principles.md" not in body:
                fail(path, f"the Principles section must link to ../{PRINCIPLES_FILE}", line)
    if not numbers:
        return
    expected = [f"{i:04d}" for i in range(1, len(numbers) + 1)]
    if sorted(numbers) != expected:
        fail("decisions", f"ADR numbers must run 0001..{len(numbers):04d} without gaps; found {sorted(numbers)}")


def check_reviews():
    for path in files("reviews", r"^\d.*\.md$"):
        name = os.path.basename(path)
        text = read(path)
        m = re.match(r"^(\d{4}-\d{2}-\d{2})-[a-z0-9-]+\.md$", name)
        if not m:
            fail(path, "file name must be YYYY-MM-DD-lower-case-title.md")
            continue
        date = iso_date(field(text, "Date"))
        if not date:
            fail(path, "'- **Date:**' must be a date as YYYY-MM-DD")
        elif str(date) != m.group(1):
            fail(path, f"date {date} does not match the file name", line_of(text, "**Date:**"))

        verdict = field(text, "Verdict")
        if not verdict or not verdict.lstrip("*").startswith(VERDICTS):
            fail(path, "'- **Verdict:**' must start with Endorse, Endorse with conditions or Do not endorse",
                 line_of(text, "**Verdict:**"))

        back = field(text, "Back at the ARB")
        back_date = iso_date(back)
        if not back:
            fail(path, "missing '- **Back at the ARB:** YYYY-MM-DD (reason)': every review needs a return date")
        elif not back_date:
            fail(path, f"'Back at the ARB' must start with a date as YYYY-MM-DD, not '{back}'",
                 line_of(text, "**Back at the ARB:**"))
        elif date and back_date <= date:
            fail(path, f"'Back at the ARB' ({back_date}) must be after the review date ({date})",
                 line_of(text, "**Back at the ARB:**"))

        phase = field(text, "ADM phase")
        if not phase or not PHASE.match(phase):
            fail(path, "'- **ADM phase:**' must start with Preliminary phase, Requirements Management or Phase A..H",
                 line_of(text, "**ADM phase:**"))

        level = field(text, "Compliance level")
        found = re.findall("|".join(LEVELS), level or "")
        if len(found) != 2 or "as submitted" not in level or "with the conditions met" not in level:
            fail(path, "'- **Compliance level:**' must read '<level> as submitted; <level> with the conditions met', "
                       "using the TOGAF levels: " + ", ".join(LEVELS), line_of(text, "**Compliance level:**"))
        else:
            compliance = section(text, "Principle compliance") or ""
            if "\u274c" in compliance and found[0] != "Non-conformant":
                fail(path, f"a principle is marked as not met (cross mark), so the level as submitted must be Non-conformant, "
                           f"not {found[0]}", line_of(text, "**Compliance level:**"))
            if found[1] == "Non-conformant":
                fail(path, "the board cannot endorse an initiative that stays Non-conformant with its conditions met",
                     line_of(text, "**Compliance level:**"))

        requested = field(text, "Requested by") or ""
        if not re.search(r"\]\(\.\./proposals/[^)]+\.md\)", requested):
            fail(path, "'- **Requested by:**' must link to the proposal in ../proposals/",
                 line_of(text, "**Requested by:**"))
        for s in REVIEW_SECTIONS:
            if section(text, s) is None:
                fail(path, f"missing section '## {s}...'")


def check_links():
    """Every relative markdown link points to a file or folder that exists."""
    skip = {".git", ".github", "node_modules"}
    for folder, dirs, names in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in skip]
        for n in names:
            if not n.endswith(".md"):
                continue
            path = os.path.relpath(os.path.join(folder, n), ROOT).replace(os.sep, "/")
            if path.startswith("templates/"):
                continue  # placeholders such as <proposal>
            text = read(path)
            no_code = re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
            for m in re.finditer(r"\]\(([^)\s]+)\)", no_code):
                target = m.group(1).split("#")[0]
                if not target or re.match(r"^[a-z]+:", target):
                    continue
                resolved = os.path.normpath(os.path.join(folder, target))
                if not os.path.exists(resolved):
                    fail(path, f"broken link: {m.group(1)}", no_code.count("\n", 0, m.start()) + 1)


def check_readme():
    """Every proposal is listed in the README, and its return date there matches the review."""
    readme = read("README.md")
    for path in files("proposals"):
        if f"({path})" not in readme:
            fail("README.md", f"{path} is not listed in the proposals table")
    latest = {}  # proposal -> newest review; only the newest review's return date must be in the README
    for path in files("reviews", r"^\d.*\.md$"):
        m = re.search(r"\(\.\./(proposals/[^)]+\.md)\)", field(read(path), "Requested by") or "")
        if m:
            latest[m.group(1)] = max(latest.get(m.group(1), path), path)
    for path in files("reviews", r"^\d.*\.md$"):
        back_date = iso_date(field(read(path), "Back at the ARB"))
        # Only table rows count: the review may also be linked elsewhere, such as in the tour.
        row = next((r for r in readme.splitlines() if r.startswith("|") and f"({path})" in r), None)
        if row is None:
            fail("README.md", f"{path} is not linked from the proposals table")
        elif path in latest.values() and back_date and f"{back_date.day} {back_date:%b %Y}" not in row:
            fail("README.md", f"the row for {path} must show its return date {back_date.day} {back_date:%b %Y}",
                 line_of(readme, row))


def review_conditions(path):
    """Condition ids (A1, B2, ...) in the Conditions section of a review."""
    body = section(read(path), "Conditions") or ""
    return re.findall(r"^\| ([A-Z]\d+) \|", body, re.M)


def check_conditions():
    """The condition register tracks exactly the conditions in the reviews, with a valid status."""
    if not os.path.exists(os.path.join(ROOT, REGISTER)):
        fail(REGISTER, "the condition register is missing")
        return
    with open(os.path.join(ROOT, REGISTER), encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames != REGISTER_COLUMNS:
            fail(REGISTER, f"columns must be: {','.join(REGISTER_COLUMNS)}")
            return
        rows = list(reader)
    in_reviews = {}
    for path in files("reviews", r"^\d.*\.md$"):
        stem = os.path.basename(path)[:-3]
        for cid in review_conditions(path):
            if (stem, cid) in in_reviews:
                fail(path, f"condition {cid} appears twice")
            in_reviews[(stem, cid)] = path
    seen = set()
    for n, r in enumerate(rows, 2):
        key = (r["review"], r["id"])
        where = f"{r['review']} {r['id']}"
        if key in seen:
            fail(REGISTER, f"{where} is listed twice", n)
        seen.add(key)
        if key not in in_reviews:
            fail(REGISTER, f"{where} is not a condition in reviews/{r['review']}.md", n)
        if r["group"] != r["id"][:1]:
            fail(REGISTER, f"{where}: group must be {r['id'][:1]}", n)
        if not r["owner"].strip():
            fail(REGISTER, f"{where} has no owner", n)
        if r["due_date"] and not iso_date(r["due_date"]):
            fail(REGISTER, f"{where}: due_date must be YYYY-MM-DD or empty", n)
        if r["status"] not in STATUSES:
            fail(REGISTER, f"{where}: status must be one of {', '.join(STATUSES)}", n)
        elif r["status"] != "Open":
            if not iso_date(r["status_date"]):
                fail(REGISTER, f"{where}: a {r['status']} condition needs a status_date (YYYY-MM-DD)", n)
            if not r["evidence"].strip():
                fail(REGISTER, f"{where}: a {r['status']} condition needs evidence (a link or a short note)", n)
    for key, path in in_reviews.items():
        if key not in seen:
            fail(REGISTER, f"{key[0]} {key[1]} from {path} is missing from the register")


def check_archimate():
    """The generated views and Archi file match model.py."""
    gen = os.path.join(ROOT, "archimate", "generate.py")
    if not os.path.exists(gen):
        return
    outputs = files("archimate/views") + [f"archimate/{n}" for n in os.listdir(os.path.join(ROOT, "archimate")) if n.endswith(".archimate.xml")]
    before = {p: read(p) for p in outputs if os.path.exists(os.path.join(ROOT, p))}
    result = subprocess.run([sys.executable, gen], capture_output=True, text=True)
    if result.returncode:
        fail("archimate/model.py", "generate.py failed: " + (result.stderr or result.stdout).strip())
        return
    after = files("archimate/views") + [f"archimate/{n}" for n in os.listdir(os.path.join(ROOT, "archimate")) if n.endswith(".archimate.xml")]
    changed = [p for p in after if before.get(p) != read(p)]
    if changed:
        fail("archimate/model.py", "generated files were out of date and have been regenerated; commit: "
             + ", ".join(changed))


def check_dashboard():
    """The committed CIO dashboard and board pack match what the repository generates."""
    for script, output, what in (("generate.py", "cio-dashboard.html", "the dashboard"),
                                 ("board_pack.py", "board-pack.html", "the board pack")):
        gen = os.path.join(ROOT, "dashboard", script)
        if not os.path.exists(gen):
            continue
        out = f"dashboard/{output}"
        before = read(out) if os.path.exists(os.path.join(ROOT, out)) else None
        result = subprocess.run([sys.executable, gen], capture_output=True, text=True)
        if result.returncode:
            fail(f"dashboard/{script}", f"{script} failed: " + (result.stderr or result.stdout).strip())
        elif before != read(out):
            fail(out, f"{what} was out of date and has been regenerated; commit it")


def check_glossary():
    """Every abbreviation used in a markdown file is explained in GLOSSARY.md."""
    if not os.path.exists(os.path.join(ROOT, GLOSSARY)):
        return
    table = section(read(GLOSSARY), "Abbreviations") or ""
    known = {t.strip() for cell in re.findall(r"^\| \*\*([^*]+)\*\* \|", table, re.M) for t in cell.split(",")}
    first = {}  # abbreviation -> (file, line) of first use
    skip = {".git", ".github", "node_modules"}
    for folder, dirs, names in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if d not in skip)
        for n in sorted(names):
            path = os.path.relpath(os.path.join(folder, n), ROOT).replace(os.sep, "/")
            if not n.endswith(".md") or path == GLOSSARY:
                continue
            text = read(path)
            blank = lambda m: re.sub(r"[^\n]", " ", m.group(0))  # noqa: E731  keep line numbers
            for pattern in (r"```.*?```", r"<!--.*?-->", r"`[^`\n]*`", r"\]\([^)\s]*\)", r"https?://\S+"):
                text = re.sub(pattern, blank, text, flags=re.S)
            for m in re.finditer(r"(?<![\w./-])([A-Z][A-Z0-9&]*[A-Z0-9])(s?)(?![\w-])", text):
                word = m.group(1)
                if (sum(c.isupper() for c in word) < 2 or word in NOT_ABBREVIATIONS
                        or word in known or re.sub(r"\d+$", "", word) in known):
                    continue
                first.setdefault(word, (path, text.count("\n", 0, m.start()) + 1))
    for word, (path, line) in sorted(first.items()):
        fail(path, f"abbreviation '{word}' is not explained in {GLOSSARY}; add it under Abbreviations", line)


def decision(path, text, name, record_date, pending_ok=False):
    """Check a 'Decided by' or 'Signed by' line: pending, or '<person's role>, YYYY-MM-DD'."""
    value = field(text, name)
    where = line_of(text, f"**{name}:**")
    if not value:
        fail(path, f"missing '- **{name}:**' line: pending, or the deciding person's role and date")
        return
    if value.lower().startswith("pending"):
        if pending_ok:
            return
        if os.environ.get("REQUIRE_DECISIONS") == "1":
            fail(path, f"'{name}' is still pending: a person must decide before this reaches main (gate 3)", where)
        else:
            notes.append((path, where, f"awaiting a human decision ('{name}: pending')"))
        return
    m = re.match(r"^([^,]+), (\d{4}-\d{2}-\d{2})", value)
    if not m or not iso_date(m.group(2)):
        fail(path, f"'{name}' must read 'pending' or '<role>, YYYY-MM-DD'", where)
        return
    if NOT_A_PERSON.search(m.group(1)):
        fail(path, f"'{name}' names '{m.group(1)}': agents prepare, only a person decides", where)
    if record_date and iso_date(m.group(2)) < record_date:
        fail(path, f"'{name}' date {m.group(2)} is before the record's own date {record_date}", where)


def check_decisions():
    """Agents prepare; a person decides. Reviews, accepted ADRs and signed contracts name that person."""
    for path in files("reviews", r"^\d.*\.md$"):
        text = read(path)
        if not field(text, "Prepared by"):
            fail(path, "missing '- **Prepared by:**' line naming the agents that prepared the review")
        decision(path, text, "Decided by", iso_date(field(text, "Date")))
    for path in files("decisions", r"^ADR-\d{4}.*\.md$"):
        text = read(path)
        status = field(text, "Status") or ""
        decision(path, text, "Decided by", iso_date(field(text, "Date")), pending_ok=not status.startswith("Accepted"))
    for path in files("contracts"):
        text = read(path)
        agreed = iso_date(field(text, "Agreed on") or "")
        if agreed:
            decision(path, text, "Signed by", agreed)


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    for check in (check_principles, check_adrs, check_reviews, check_links, check_readme, check_conditions, check_archimate, check_dashboard, check_glossary, check_decisions):
        check()
    in_ci = os.environ.get("GITHUB_ACTIONS") == "true"
    for path, line, message in notes:
        print(f"::notice file={path},line={line}::{message}" if in_ci else f"{path}:{line}: note: {message}")
    if not problems:
        print("All architecture checks passed.")
        return 0
    for path, line, message in problems:
        print(f"::error file={path},line={line}::{message}" if in_ci else f"{path}:{line}: {message}")
    print(f"\n{len(problems)} problem(s) found.")
    return 1


if __name__ == "__main__":
    sys.exit(main())

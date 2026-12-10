"""Architecture repository checks. Run on every push and pull request, and locally:

    python checks/check_repo.py

Exits with 1 and lists every problem when a check fails. Standard library only.
The rules are described in checks/README.md.
"""
import datetime as dt
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRINCIPLES_FILE = "principles/architecture-principles.md"
VERDICTS = ("Endorse with conditions", "Do not endorse", "Endorse")
ADR_SECTIONS = ("Context", "Decision", "Options considered", "Consequences", "Principles")
REVIEW_SECTIONS = ("Summary", "Conditions", "Principle compliance")

problems = []  # (file, line, message)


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
    text = read(PRINCIPLES_FILE)
    return len(re.findall(r"^\d+\. \*\*", text, re.M))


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
    for path in files("reviews", r"^\d.*\.md$"):
        back_date = iso_date(field(read(path), "Back at the ARB"))
        row = next((r for r in readme.splitlines() if f"({path})" in r), None)
        if row is None:
            fail("README.md", f"{path} is not linked from the proposals table")
        elif back_date and f"{back_date.day} {back_date:%b %Y}" not in row:
            fail("README.md", f"the row for {path} must show its return date {back_date.day} {back_date:%b %Y}",
                 line_of(readme, f"({path})"))


def check_archimate():
    """The generated views and Archi file match model.py."""
    gen = os.path.join(ROOT, "archimate", "generate.py")
    if not os.path.exists(gen):
        return
    outputs = files("archimate/views") + ["archimate/kestrel.archimate.xml"]
    before = {p: read(p) for p in outputs if os.path.exists(os.path.join(ROOT, p))}
    result = subprocess.run([sys.executable, gen], capture_output=True, text=True)
    if result.returncode:
        fail("archimate/model.py", "generate.py failed: " + (result.stderr or result.stdout).strip())
        return
    after = files("archimate/views") + ["archimate/kestrel.archimate.xml"]
    changed = [p for p in after if before.get(p) != read(p)]
    if changed:
        fail("archimate/model.py", "generated files were out of date and have been regenerated; commit: "
             + ", ".join(changed))


def main():
    for check in (check_adrs, check_reviews, check_links, check_readme, check_archimate):
        check()
    if not problems:
        print("All architecture checks passed.")
        return 0
    in_ci = os.environ.get("GITHUB_ACTIONS") == "true"
    for path, line, message in problems:
        print(f"::error file={path},line={line}::{message}" if in_ci else f"{path}:{line}: {message}")
    print(f"\n{len(problems)} problem(s) found.")
    return 1


if __name__ == "__main__":
    sys.exit(main())

# Architecture checks

[`check_repo.py`](check_repo.py) checks the repository on every push and pull request, through the GitHub Actions workflow [`architecture-checks.yml`](../.github/workflows/architecture-checks.yml). A failed check shows as a red cross on the commit, with each problem marked on its file and line.

Run it yourself before you commit:

```powershell
python checks/check_repo.py
```

It needs Python 3.9 or later and no extra packages.

## The rules

| Area | Rule | Why |
|---|---|---|
| **Principles** | Numbered P1, P2, ... in order; each has a Statement, Rationale and Implications | TOGAF principle format |
| **ADRs** (`decisions/`) | File name `ADR-NNNN-title.md`; numbers run from 0001 without gaps or duplicates; the first line is `# ADR-NNNN: title` | Decisions can be found and referred to by number |
| | `Status` is Proposed, Accepted, Deprecated or *Superseded by ADR-NNNN*, and the superseding ADR exists | The status of every decision is clear |
| | `Date` is YYYY-MM-DD | |
| | `Architecture domain` is one or more of Business, Data, Application, Technology, Security | Each decision belongs to a TOGAF architecture domain |
| | It has the sections Context, Decision, Options considered, Consequences and Principles | Same structure as [templates/adr.md](../templates/adr.md) |
| | **The Principles section links to the [principles](../principles/architecture-principles.md) and cites at least one principle (P1, P2, ...) that exists** | P10: every decision traces back to our principles |
| **ARB reviews** (`reviews/`) | File name `YYYY-MM-DD-title.md`, and the `Date` field matches it | |
| | `Verdict` starts with Endorse, Endorse with conditions or Do not endorse | One clear board verdict |
| | **`Back at the ARB` is a date (YYYY-MM-DD) after the review date, with the reason** | No review ends without a moment when the board checks the follow-up |
| | **`ADM phase` names a TOGAF phase** (Preliminary phase, Phase A–H, Requirements Management) | Every review is placed in the ADM |
| | **`Compliance level` gives a TOGAF level as submitted and with the conditions met**; a principle marked ❌ means *Non-conformant* as submitted; an endorsed initiative cannot stay *Non-conformant* | TOGAF Architecture Compliance Review |
| | `Requested by` links to the proposal in `proposals/` | Every review traces to what was reviewed |
| | It has the sections Summary, Conditions and Principle compliance | Same structure as [templates/arb-review.md](../templates/arb-review.md) |
| **Human decisions** | Every review has `Prepared by` (the agents) and `Decided by`; accepted ADRs have `Decided by`; signed contracts have `Signed by`. Each reads `pending` or `<role>, YYYY-MM-DD`, names a person and not an agent, and is not dated before the record. On `main` nothing may still be pending (the workflow sets `REQUIRE_DECISIONS=1`); on a pull request branch a pending decision is a notice | Agents prepare, a person decides ([gates](../framework/tailored-architecture-framework.md#9-human-decision-gates)) |
| **Condition register** | Every condition in a review is in [governance/condition-register.csv](../governance/condition-register.csv) and the other way round; every row has an owner, a valid status (Open, Met, Not applicable, Superseded) and, when closed, a status date and evidence | Conditions are tracked, not forgotten |
| **Links** | Every relative link in a markdown file points to a file that exists (templates excepted) | No dead links after a rename |
| **README** | Every proposal is in the proposals table, every review is linked there, and the table shows the return date of the newest review per proposal | The overview matches the records |
| **ArchiMate** | The views and the Archi file match [`archimate/model.py`](../archimate/model.py) | The generated diagrams are never out of date |
| **Glossary** | Every abbreviation (two or more capitals, such as ADR or NIS2) used in a markdown file is listed under Abbreviations in [`GLOSSARY.md`](../GLOSSARY.md). Code, links and a few document labels such as DEMO are skipped | Readers new to EA or to Kestrel can look up every term |
| **Dashboard** | [`dashboard/cio-dashboard.html`](../dashboard/cio-dashboard.html) and [`dashboard/board-pack.html`](../dashboard/board-pack.html) match what [`generate.py`](../dashboard/generate.py) and [`board_pack.py`](../dashboard/board_pack.py) build from the repository | The CIO never sees an outdated board status |

The weekly [condition report](../governance/README.md#weekly-report) is separate: it never blocks a commit.

When the ArchiMate check fails, it has already regenerated the files: commit them.

## Adding a rule

Add a function to `check_repo.py` that calls `fail(path, message, line)` for each problem, and add it to the list in `main()`. Then add a line to the table above.

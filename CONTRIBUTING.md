# Changing or extending this repository

The [README](README.md) explains what this is. This page is for whoever maintains it or builds on it. Keep everything fictional.

## How to

- **New request:** fill in the [Request for Architecture Work form](https://github.com/4T4R14N/cio-office-ea/issues/new?template=request-for-architecture-work.yml) (needs a free GitHub account; keep it fictional). An architect saves the issue as `proposals/<short-title>.md` and runs `/arb` on it. Without GitHub, copy [templates/request-for-architecture-work.md](templates/request-for-architecture-work.md) instead.
- **New proposal:** copy [templates/request-for-architecture-work.md](templates/request-for-architecture-work.md) to [`proposals/`](proposals/), fill it in, then run `/arb` on it.
- **New decision:** copy [templates/adr.md](templates/adr.md) to `decisions/ADR-NNNN-title.md` with the next number.
- **Track conditions:** the [condition register](governance/condition-register.csv) holds the status of every ARB condition. A weekly workflow reports what is overdue and keeps a GitHub issue up to date ([how it works](governance/README.md)).
- **Change the architecture model:** edit [archimate/model.py](archimate/model.py) and run `python archimate/generate.py` (see [archimate/README.md](archimate/README.md)).
- **Change the dashboard or board pack:** edit the templates or scripts in [`dashboard/`](dashboard/README.md) and run both scripts.
- **See what a change touches:** `python tools/impact.py "<term>"` lists every record that mentions a term ([example](advice/README.md#impact-analysis)).
- **Before you commit:** run `python checks/check_repo.py`. GitHub runs the same [checks](checks/README.md) on every push and pull request: every ADR must cite and link the principles, every review needs a date when the proposal comes back to the board, and links, the README, the ArchiMate views, the CIO dashboard and the board pack must be up to date, and every abbreviation must be in the [glossary](GLOSSARY.md).

## Start over with another organisation

Make your own copy (**Use this template** on GitHub, then clone it), open it in Claude Code and type `/new-company`. The [skill](.claude/skills/new-company/SKILL.md) asks about your invented organisation (sector, size, strategy, pain points, name), removes Kestrel's decision trail with [`tools/new_company.py`](tools/new_company.py), rewrites the landscape, roadmap, standards, ArchiMate model and README, writes two first proposals and opens a pull request for you to merge. Then run `/arb` on the first proposal. The architects, the gates and the checks stay as they are. Fictional organisations only: the skill refuses real company data, and the reset refuses to run in the original template.

**Publishing your dashboard:** in a new copy, the *Publish dashboard* workflow skips itself until you enable GitHub Pages, and the dashboard links do not work until then. In your repository, go to **Settings → Pages** and set **Source** to **GitHub Actions**. Then go to **Actions → Publish dashboard** and click **Run workflow**. In a private repository, Pages may need a paid GitHub plan, and the published pages can be visible to anyone. Without Pages, open `dashboard/cio-dashboard.html` from your own copy on your computer.

## Repository layout

```text
README.md                 What this is, for readers
CONTRIBUTING.md           This page
CLAUDE.md                 Team charter: roles, routing, way of working
GLOSSARY.md               Abbreviations and professional terms, checked on every push
.claude/agents/           The nine architect subagents
.claude/skills/arb/       The /arb review skill
.claude/skills/new-company/  The /new-company skill: start over for another fictional organisation
organisation.json         The organisation's name, web addresses and fixed timeline dates
framework/                Tailored TOGAF framework and alignment review
principles/               Architecture principles (TOGAF format)
standards/                Standards Information Base
landscape/                Kestrel: organisation, capabilities, applications
roadmaps/                 Strategic IT roadmap
archimate/                ArchiMate model as code: model.py, generated views and Archi file
dashboard/                CIO dashboard and board pack, generated from the repository
proposals/                Proposals waiting for the ARB
advice/                   Advice and impact analyses for the CIO, with the architects' input
reviews/                  ARB outcomes (YYYY-MM-DD-title.md)
  working-papers/         each architect's own review, before the chair combined them
decisions/                Architecture Decision Records (ADR-NNNN-title.md)
templates/                ADR, ARB review and architecture brief templates
tools/                    Impact finder, and the reset used by /new-company
checks/                   Repository checks and the condition report, run by GitHub Actions
governance/               Condition register: status of every ARB condition
```

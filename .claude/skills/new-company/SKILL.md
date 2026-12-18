---
name: new-company
description: Start this EA workspace over for another invented organisation, in a copy of the template. Interviews the user about the fictional organisation, removes the old organisation's decision trail, and rewrites the landscape, roadmap, standards, ArchiMate model, glossary names and README for the new one, ending with green checks and a first proposal ready for /arb. Use when the user types /new-company or asks to use the template for their own (fictional) company, sector or organisation.
---

# New company

Turns the workspace into the EA team of **another invented organisation**. The architects, the `/arb`
process with its human gates, the principles, the framework, the templates, the checks and the tools stay;
everything about the old organisation is removed or rewritten.

## Ground rules

- **Fictional only.** Never ask for, accept or use real company data: no employer, no real customers,
  systems, figures or people. If the user describes their real employer, say so, and offer to invent a
  similar organisation in the same sector instead. The organisation's name must be invented: if a
  proposed name is a well-known real company, pick another.
- **Only in a copy.** Run `git remote get-url origin`. If it is the original template
  (`github.com/4T4R14N/cio-office-ea`), stop: the user must first make their own copy (**Use this template**
  on GitHub, then clone it). `tools/new_company.py reset --yes` refuses to run there as well.
- **Ask, do not assume.** The user decides the organisation; you fill in the detail. Label invented
  details as fictional, and keep figures plausible for the size and sector.

## Steps

Before step 1, tell the user in two or three sentences what will happen: you ask some questions, rewrite the
workspace on a branch, and open a pull request at the end. Say plainly that **the copy keeps showing the old
organisation, on its GitHub front page too, until they merge that pull request themselves**.

1. **Check the copy.** As above. Also check the working tree is clean (`git status`); if not, ask the
   user to commit or discard first. Then check the Git author (`git config user.name` and `git config
   user.email`). If either is missing, or the e-mail is not a GitHub no-reply address, set both for this copy
   only (`git config --local`): the name is their GitHub account, the e-mail is
   `<id>+<account>@users.noreply.github.com` (from `gh api user --jq '"\(.id)+\(.login)@users.noreply.github.com"'`).
   Say in one sentence that you did. Never ask for their real e-mail address: commits show it to everyone
   who can see the repository.
2. **Interview.** Use `AskUserQuestion` (up to four questions per call; your suggestion first). Ask:
   - the **sector and what the organisation does** (for example a regional hospital group, a water
     utility, a mid-sized insurer, a municipality, a logistics company);
   - **where and how big**: countries or region, employees, revenue or budget;
   - the **strategy** in one line, with a name, and two or three measurable targets;
   - the **pain points** the EA team should start with (two or three);
   - an **invented name**: offer three, plus a short name.
   Then write a one-paragraph summary and ask the user to confirm it before changing anything.
3. **Point the copy at itself.** In `organisation.json` set `name`, `short_name`, `slug` (lower case,
   hyphens), `repository` (from the git remote, as `https://github.com/<owner>/<repo>`), `pages`
   (`https://<owner>.github.io/<repo>/`) and `start_date` (the first date of the demo timeline).
4. **Remove the old decision trail.** Run `python tools/new_company.py reset` (dry run), show the user
   the summary, and on their yes run it with `--yes`. Remove the old `archimate/*.archimate.xml`.
5. **Rewrite the context**, one file at a time, keeping each file's headings and table columns: the
   dashboard and the checks parse some of them.
   - `landscape/organisation-profile.md`: At a glance, Strategy (with its name), Targets and KPIs,
     IT organisation, Constraints and context (regulation that fits the sector and country).
   - `landscape/capability-map.md`: L1/L2 capabilities for the sector, each with a heat colour
     (🔴 critical gap, 🟠 needs improvement, 🟢 adequate), and "The gaps that matter most".
   - `landscape/application-landscape.md`: about 15–25 applications, each row with a TIME value written
     as `| **T** |`, `| **I** |`, `| **M** |` or `| **E** |` (the dashboard counts these), then the
     sections `## Integration` and `## Technology`.
   - `landscape/stakeholder-map.md`: stakeholders, their concerns, influence, how to engage, and the
     views that answer them.
   - `roadmaps/strategic-it-roadmap-<years>.md`: a three-year roadmap with hard deadlines and critical
     dependencies. If the file name changes, update every link to it.
   - `standards/standards-information-base.md`: keep the status legend (Standard, Trial, Contain,
     Retire, Not permitted) and sections; fill in technologies that fit the landscape. No dispensations yet.
   - `principles/architecture-principles.md`: keep P1–P10 and their format; rewrite the rationales that
     mention the old organisation. Change a principle only if the user asks.
   - `framework/tailored-architecture-framework.md`: replace the organisation's name and anything
     sector-specific (for example the change freeze); keep the gates and roles.
   - `archimate/model.py`: rebuild the elements, relationships, roadmap and views for the new
     landscape, with the same structure and helper functions; drop views of old ADRs. Run
     `python archimate/generate.py`, delete views it no longer writes, and update `archimate/README.md`.
   - `organisation.json` `timeline_events`: one or two fixed dates the dashboard should draw (a peak
     season, a contract or support end). Each `text` must appear word for word in its `source` file.
   - `GLOSSARY.md`: replace the section of the old organisation's names with the new one's, and add any
     new abbreviation.
   - `CLAUDE.md`: the organisation section and the context list.
   - `README.md`: the introduction, the demo note, the "fictional company" section, the links
     under "See the results", the warehouse highlight at the top and the example questions.
     Replace the steps of the 10-minute tour with a short walk through the organisation profile,
     the capability map and the first proposal, until the new organisation has its own decision trail.
     Keep the team, the gates and the licence sections. Also rewrite `CONTRIBUTING.md` (links and layout; keep the GitHub Pages note)
     and the introduction of `decisions/README.md`.
   - `.github/ISSUE_TEMPLATE/request-for-architecture-work.yml` and the old organisation's name anywhere
     else.
   - **Licences: keep the original credit.** The copy is based on the template, and both licences
     require keeping its notice. Never edit `LICENSE` or `CITATION.cff`. In `LICENSE-docs`, keep the
     existing copyright line and add one below it: `Changes and additions (c) <year> <the user's GitHub
     account, unless they name another>, based on cio-office-ea by Bas Bartelink (4T4R14N)
     (https://github.com/4T4R14N/cio-office-ea)`. Change only the sentence that names the fictional
     organisation. In the README's Licence section, keep the credit to the original template.
6. **First proposals.** Write two proposals in `proposals/` from `templates/request-for-architecture-work.md`,
   based on the pain points: one the board can probably endorse with conditions, and one with a real
   problem in it. List both in the README proposals table with "Not yet reviewed" and a dash for the
   return date.
7. **Clean up and check.** Run `python tools/new_company.py remaining <old name> <old short name> <old
   place and system names>` until it lists nothing (or only text that rightly keeps a name, such as the
   licence history). The checks will also report broken links to the removed records, in the README,
   the framework and the standards list: rewrite or remove each one. Regenerate `dashboard/` (`generate.py` and `board_pack.py`), run
   `python checks/check_repo.py` and fix what it reports.
8. **Hand over.** Commit on a branch, push, and open a pull request for the user to review and merge
   (the same sign-off rule as gate 3). In chat: the organisation in three lines, what was removed and
   rewritten, and the next steps, in this order: (1) merge the pull request (give the link and the clicks:
   **Merge pull request**, then **Confirm merge**), because `main` shows the old organisation until then;
   (2) `/arb proposals/<first proposal>.md`. Also say that the dashboard is not on the web until
   GitHub Pages is enabled, and point to `CONTRIBUTING.md` for how; never enable it yourself.

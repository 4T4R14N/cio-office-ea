---
name: arb
description: Convene the Architecture Review Board on a proposal, project design, or file. Each relevant architect reviews it in parallel and the governance lead gives one verdict. Use when the user types /arb or asks for an architecture review board, ARB review, or a review by the whole EA team.
---

# Architecture Review Board

Input: `$ARGUMENTS` — a proposal in text, or a path to a file describing it.
If the input is a GitHub issue (a number or link) filed with the Request for Architecture Work form, read it
with `gh issue view`, save it as `proposals/<short-title>.md` in the layout of
`templates/request-for-architecture-work.md`, and review that file. Link the review in a comment on the issue.

1. **Intake.** Read the proposal (and the file, if a path is given). Read `principles/`, `standards/`, the stakeholder map and
   any relevant ADRs in `decisions/`. If the proposal is too thin to review, ask the user up to 3 sharp questions first.
2. **Select reviewers.** Choose the architects the proposal actually touches (usually 3–6). Security
   architect is always included when data, access or external exposure is involved.
3. **Review in parallel.** Launch the selected architect subagents at once, each with the full proposal,
   the relevant principles, and the instruction to return Assessment, Recommendation, Risks & trade-offs,
   Open questions, and a verdict (Endorse / Endorse with conditions / Do not endorse).
4. **Chair.** Give all reviews to the `governance-lead` agent to resolve conflicts and produce the
   board verdict.
5. **Record.** Write the outcome to `reviews/YYYY-MM-DD-<short-title>.md` using `templates/arb-review.md`.
   Every review states its TOGAF `ADM phase` and `Compliance level` (as submitted; with conditions met),
   and lists dispensations, if any (see `framework/tailored-architecture-framework.md`).
   Every review needs a `Back at the ARB` date (YYYY-MM-DD, after the review date) with the reason.
   If the board made a significant architecture decision, also draft an ADR in `decisions/`; its
   Principles section links to the principles and cites them as P1, P2, ...
   Keep each architect's review unedited as a working paper in
   `reviews/working-papers/YYYY-MM-DD-<short-title>/<discipline>.md`, with a `README.md` there that lists
   each architect's bottom line and maps where they disagreed and how the chair ruled. Remove local file
   paths; link the files they read relatively. Link the folder from the review's Dissent section.
   Add every new condition to `governance/condition-register.csv` (status Open).
   Add any new abbreviation to `GLOSSARY.md`.
   Add the proposal to the README table with the same return date, then run
   `python checks/check_repo.py` and fix anything it reports before committing.
6. **Report.** In chat: the verdict in one line, the key conditions, notable dissent, and the file link.

## Return checkpoint (Phase G)

When the input is a checkpoint submission (`proposals/checkpoints/...`) for a reviewed initiative:

1. Read the submission, the earlier review(s) and the initiative's rows in `governance/condition-register.csv`.
2. Select the architects who own the open A-conditions (and any condition the submission changes).
   Each assesses every condition in their area as Met, Not met, Not applicable or Superseded, with evidence.
3. The `governance-lead` chairs: one verdict per condition, the compliance level now and with the
   remaining conditions met, any restated or new conditions, and whether the Architecture Contract can
   be signed (only when every A-condition is Met, Not applicable or Superseded).
4. Record:
   - a new review `reviews/YYYY-MM-DD-<title>-checkpoint.md` (ADM phase: Phase G), with only the new or
     restated conditions in its Conditions section, and the next `Back at the ARB` date;
   - the status, date and evidence of each assessed condition in the register, plus the new conditions;
   - if signed, the contract in `contracts/YYYY-MM-DD-<title>.md` from `templates/architecture-contract.md`;
   - any ADR the checkpoint decides, and status changes of existing ADRs;
   - the architects' reviews as working papers, as in step 5 above;
   - the README row: link the checkpoint review and show the next return date.
5. Run `python checks/check_repo.py`, fix what it reports, and report in chat as above.

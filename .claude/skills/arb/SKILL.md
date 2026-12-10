---
name: arb
description: Convene the Architecture Review Board on a proposal, project design, or file. Each relevant architect reviews it in parallel and the governance lead gives one verdict. Use when the user types /arb or asks for an architecture review board, ARB review, or a review by the whole EA team.
---

# Architecture Review Board

Input: `$ARGUMENTS` — a proposal in text, or a path to a file describing it.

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
   Add the proposal to the README table with the same return date, then run
   `python checks/check_repo.py` and fix anything it reports before committing.
6. **Report.** In chat: the verdict in one line, the key conditions, notable dissent, and the file link.

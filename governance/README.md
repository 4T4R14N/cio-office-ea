# Governance: tracking ARB conditions

Every condition the board sets in a review is tracked in the [condition register](condition-register.csv). In TOGAF terms these are the architecture requirements of each initiative (Requirements Management), and their status is the input for each return checkpoint (Phase G).

## The register

One row per condition, for every review in [`reviews/`](../reviews/).

| Column | Meaning |
|---|---|
| `review` | The review the condition comes from (file name without `.md`) |
| `id`, `group` | The condition number (A1, B3, ...) and its group: A = before contract or build, B = before go-live, C = later |
| `title`, `owner` | Short title and the owner from the review |
| `due_text`, `due_date` | The due wording from the review, and the date tracking uses (YYYY-MM-DD). A-conditions without their own date are due at the return checkpoint; B-conditions at the planned pilot or go-live. Empty when the due moment has no date yet (for example "before Phase 2") |
| `status` | **Open**, **Met**, **Not applicable** or **Superseded** |
| `status_date`, `evidence` | When the board set the status, and the evidence (a link or a short note). Required for every status except Open |

**Who changes it.** Only the board changes a status, at a checkpoint or review, in the same change as the review that records the decision. Owners report progress in their checkpoint submission (see [`proposals/checkpoints/`](../proposals/checkpoints/)).

The register is checked on every change: every condition in a review is in the register and the other way round, every row has an owner and a valid status, and closed conditions have a date and evidence ([checks](../checks/README.md)).

## Weekly report

Every Monday at 06:00 UTC the workflow [`condition-tracking.yml`](../.github/workflows/condition-tracking.yml):

1. builds a report: overdue conditions (still Open after their due date), conditions due in the next 30 days, and progress per initiative;
2. shows it as the summary of the workflow run;
3. keeps one GitHub issue, **Overdue ARB conditions**, open and up to date while anything is overdue, and closes it when nothing is.

You can run it by hand under *Actions → ARB condition tracking → Run workflow*, or locally:

```powershell
python checks/condition_report.py
```

```powershell
python checks/condition_report.py --date 2027-03-01
```

The second form shows the situation on a future date, which is useful to prepare a board session.

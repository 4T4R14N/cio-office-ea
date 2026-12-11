# CIO dashboard and board pack

Both pages are generated. Edit the templates or scripts, never the two HTML pages, then run:

```text
python dashboard/generate.py
python dashboard/board_pack.py
```

[`generate.py`](generate.py) builds a one-page CIO dashboard, [`cio-dashboard.html`](cio-dashboard.html), from the repository itself: the reviews, the condition register, contracts, ADRs, the Standards Information Base and the application landscape. It shows which initiatives have an Architecture Contract, every open condition on a timeline against the next board dates and the change freeze, what falls due in the next 30 days, decisions, dispensations and the application portfolio by TIME. The as-of date is the latest board date in `reviews/`; use `--date` for another day. It is published at **https://4t4r14n.github.io/cio-office-ea/** by the [Pages workflow](../.github/workflows/pages.yml) on every push that changes it.

[`board_pack.py`](board_pack.py) turns the same data into a six-slide **board pack**, [`board-pack.html`](board-pack.html): the overall status, where each initiative stands, what must close before each next board meeting, the next 30 days, who owns the open conditions, and decisions, dispensations and fixed dates. Each slide's title is its finding, worked out from the data. Open it at **https://4t4r14n.github.io/cio-office-ea/board-pack.html** and page with the arrow keys; print it from a browser for a PDF with one slide per page.

**Every Monday** the [condition-tracking workflow](../.github/workflows/condition-tracking.yml) builds both pages as of that day (never earlier than the latest board date) and attaches them to the run as the artifact `cio-pack-YYYY-MM-DD`. The copies in the repository stay as of the latest board date, so the checks do not change with the calendar.

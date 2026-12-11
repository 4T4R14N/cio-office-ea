# CIO Office: Enterprise Architecture team

A [Claude Code](https://claude.com/claude-code) workspace that works as the Enterprise Architecture (EA) team of a CIO office. Claude acts as the **Chief Enterprise Architect**. It sends each question to the specialist architects it needs (each one is a subagent) and combines their input into one answer a CIO can decide on. The architects can also sit together as an **Architecture Review Board (ARB)** to review a proposal.

I created this to see how GenAI could support me in my work as an Enterprise Architect.

```mermaid
flowchart TD
  Q["Question or proposal<br/>from the CIO or the business"] --> C["Chief Enterprise Architect<br/><i>Claude</i>"]
  C -->|"asks the architects it needs,<br/>at the same time"| T["Business · Data · Application · Integration<br/>Technology · Security · AI · Solution"]
  T -->|"a question"| ANS["One combined answer<br/>for the CIO"]
  T -->|"a proposal"| ARB["Architecture Review Board<br/><i>the governance lead drafts the verdict</i>"]
  H(["Head of Enterprise Architecture<br/><b>a person, who decides</b>"])
  H -. "gate 1: who reviews" .-> T
  H -. "gate 2: rulings" .-> ARB
  ARB --> PR["Pull request with the draft review"]
  H -. "gate 3: approve and merge" .-> PR
  PR --> REC["Review, decision record<br/>and Architecture Contract"]
  REC --> REG["Condition register<br/><i>who must do what, by when</i>"]
  REG --> DASH["CIO dashboard and board pack"]
```

*How it works: a question goes to the Chief Enterprise Architect, who asks the specialist architects it needs at the same time. A question gets one combined answer; a proposal goes to the Architecture Review Board, whose verdict, conditions and contract end up in the condition register and from there in the [CIO dashboard](https://4t4r14n.github.io/cio-office-ea/). A person, the Head of Enterprise Architecture, decides at three gates: who reviews, how each disagreement between the architects is settled, and whether the outcome is approved. Automatic checks keep it all consistent and refuse a decision that names no person.*

> **See a person in charge.** A project said it met all ten conditions and [asked the board to sign that day](proposals/checkpoints/wms-tilburg-2027-02-26.md). Seven AI architects [independently advised against it](reviews/working-papers/2027-02-26-wms-tilburg-checkpoint/README.md), and a person [made the decision](reviews/2027-02-26-wms-tilburg-replacement-checkpoint.md), then [merged it](https://github.com/4T4R14N/cio-office-ea/pull/1).

> **Demo only.** Everything in this repository is fictional and any resemblance with a real company is incidental. The team works for *Kestrel Home & Living*, a made-up retailer; its people, figures, systems and proposals are all invented. Do not add real company data to this repository.

<details>
<summary><h2>Never used GitHub before? Click here for a 10-minute tour</h2></summary>

You don't need an account. GitHub is a website where people keep files and every change to them. This page is the front page of one such collection, a *repository*. Click a link below to open a document; it opens as a formatted page you can read like any web page. Use your browser's **Back** button to return here. The list of folders and files above this text is the whole repository; you can ignore it for the tour.

Every document in this tour was written by AI agents in Claude Code, each in the role of an architect. The tour mainly follows **one of the four initiatives in this repository** from idea to signed agreement: a **GenAI assistant** that answers customers' questions about orders and invoices. The others are listed under [Proposals and ARB outcomes](#proposals-and-arb-outcomes).

1. **The idea.** Customer Service asks for an AI assistant bought from a vendor. [Read the proposal](proposals/genai-customer-assistant.md) (2 minutes).
2. **The board's first review.** Seven architects review the proposal at the same time; the chair turns their views into one verdict: *yes to the idea, not yet to the vendor*, with conditions. [Read the review of 10 December 2026](reviews/2026-12-10-genai-customer-assistant.md). Look for the *Dissent and trade-offs* section, where the architects disagree, the chair proposes a ruling and the Head of Enterprise Architecture decides.
3. **The project comes back.** Six weeks later the project returns with an options analysis. The board accepts the new direction but does not sign yet. [Read the checkpoint of 21 January 2027](reviews/2027-01-21-genai-customer-assistant-checkpoint.md), or first see [how the five architects disagreed](reviews/working-papers/2027-01-21-genai-checkpoint/README.md) before the chair ruled.
4. **The decision is recorded.** Why Kestrel builds on Microsoft's AI platform in its own cloud, and why the cheaper option lost. [Read ADR-0004](decisions/ADR-0004-azure-ai-foundry-for-customer-facing-genai-assistants.md), an *Architecture Decision Record*.
5. **The agreement is signed.** The architects check the project's evidence; the chair signs the *Architecture Contract*, the agreement on what will be built and which conditions remain. [Read the written procedure of 29 January 2027](reviews/2027-01-29-genai-customer-assistant-written-procedure.md), then [the signed contract](contracts/2027-01-21-genai-customer-assistant.md).
6. **The CIO's view.** All of this rolls up into a [one-page CIO dashboard](https://4t4r14n.github.io/cio-office-ea/) and a [six-slide board pack](https://4t4r14n.github.io/cio-office-ea/board-pack.html), generated from the files you just read. Both open as normal web pages; in the board pack, use the arrow keys or the buttons to move between slides.
7. **A person decides.** The last stop follows another initiative: a new warehouse system. It is the first review in which a person decided at every step. See [what the architects advised and what was decided](reviews/working-papers/2027-02-26-wms-tilburg-checkpoint/README.md), then [the board's outcome of 26 February 2027](reviews/2027-02-26-wms-tilburg-replacement-checkpoint.md).

**Along the way:**

- **Stuck on a term?** The [glossary](GLOSSARY.md) explains every abbreviation and professional term used here, from ADM and ARB to TIME and WMS.
- **Who are the architects?** Each one is a short instruction file in [`.claude/agents`](.claude/agents/), such as the [Security Architect](.claude/agents/security-architect.md).
- **What are they judged against?** Ten [architecture principles](principles/architecture-principles.md), [technology standards](standards/standards-information-base.md) and the [TOGAF framework, tailored](framework/tailored-architecture-framework.md).
- **How does it stay consistent?** Every change is checked automatically: decisions must cite principles, every review needs a return date, the dashboard must be current. The green tick next to the latest change, at the top of the file list, means all [checks](checks/README.md) passed.

</details>

## Quick start

1. Install [Claude Code](https://claude.com/claude-code) and clone this repository.
2. Open the folder in Claude Code. [CLAUDE.md](CLAUDE.md) loads by itself and sets up the team.
3. Ask an architecture question, or run a review:

```text
/arb proposals/customer-data-platform.md
```

Example questions:

- *"Should we move the Duisburg DC onto the same WMS as Tilburg? What does that mean for the roadmap?"*
- *"Which capabilities in the capability map are the biggest risk for the One Kestrel strategy?"*
- *"Draft an ADR for event-driven stock updates between the OMS and the stores."*
- *"Ask the security and AI architects whether we can use a public LLM for product descriptions."*

## The team

| Architect | Ask them about |
|---|---|
| [Business](.claude/agents/business-architect.md) | Capabilities, value streams, operating model, business cases |
| [Information & Data](.claude/agents/data-architect.md) | Data ownership, master data, data quality, analytics, GDPR by design |
| [Application](.claude/agents/application-architect.md) | Application landscape, rationalisation, build/buy/reuse, vendor choice |
| [Integration](.claude/agents/integration-architect.md) | APIs, events, integration patterns, partner data exchange |
| [Technology & Cloud](.claude/agents/technology-architect.md) | Hosting, cloud, platforms, resilience, run cost |
| [Security](.claude/agents/security-architect.md) | Security by design, IAM, zero trust, NIS2, DORA, ISO 27001 |
| [AI & Innovation](.claude/agents/ai-architect.md) | AI and GenAI use cases, EU AI Act, emerging technology |
| [Solution](.claude/agents/solution-architect.md) | Turning enterprise direction into a design a project can deliver |
| [Governance Lead](.claude/agents/governance-lead.md) | Principles, standards, the ARB process, roadmaps; chairs every ARB |

Every architect answers in the same shape: assessment, recommendation, risks and trade-offs, open questions, and a verdict (*Endorse*, *Endorse with conditions* or *Do not endorse*).

## How an ARB review works

The [`/arb` skill](.claude/skills/arb/SKILL.md) runs these steps. **Agents prepare, a person decides:** you, in the role of Head of Enterprise Architecture, decide at the three gates marked 🧑.

1. **Intake.** Read the proposal, the principles and the relevant Kestrel context.
2. 🧑 **Gate 1: scope.** Claude proposes which architects should review it, usually 3 to 6, and why. You confirm, add or drop architects, and may add a question they must all answer.
3. **Review in parallel.** Each architect reviews on their own and gives a verdict. Their reviews are kept unedited as [working papers](reviews/working-papers/2027-01-21-genai-checkpoint/README.md).
4. **Chair drafts.** The Governance Lead proposes one verdict and a ruling on every disagreement between the architects.
5. 🧑 **Gate 2: rulings.** You accept or overrule each proposed ruling. An overrule is recorded with your reason.
6. **Record, as a draft.** The review, conditions, any ADR and the dashboard update go to a branch and a pull request, with `Decided by: pending`.
7. 🧑 **Gate 3: sign-off.** You read the pull request and approve or send it back. Your approval fills in `Decided by`; **you merge, Claude never does.** Only then does the outcome count and show on the dashboard.

The checks refuse a review, accepted ADR or signed contract on `main` that names no person as decider, or names an agent. The [warehouse checkpoint of 26 February 2027](reviews/2027-02-26-wms-tilburg-replacement-checkpoint.md) is the first review that went through all three gates ([its pull request](https://github.com/4T4R14N/cio-office-ea/pull/1)). Decisions recorded before these gates existed say they were approved as drafted. The rules are in [section 9 of the tailored framework](framework/tailored-architecture-framework.md#9-human-decision-gates).

**How to read an outcome.** Each review starts with the verdict and the reasons for it. Then come the conditions, grouped by when they must be met:

| Group | Must be met |
|---|---|
| **A** | Before a contract is signed or the work starts |
| **B** | Before go-live |
| **C** | Later, for example before a next phase |

Each review also has a check against every principle and a date when the proposal comes back to the board.

## Architecture framework: TOGAF

The team follows the TOGAF Standard, 10th Edition, as [tailored for Kestrel](framework/tailored-architecture-framework.md): how each ADM phase maps to this repository, the ARB as the TOGAF Architecture Board, compliance levels, dispensations and Architecture Contracts. The [TOGAF alignment review](framework/togaf-alignment-review.md) lists what was checked and changed.

- [Architecture principles](principles/architecture-principles.md) in TOGAF format (name, statement, rationale, implications)
- [Standards Information Base](standards/standards-information-base.md): which technologies to use, contain or retire
- [Stakeholder map](landscape/stakeholder-map.md): concerns and the views that answer them

## Demo organisation: Kestrel Home & Living

Kestrel is a fictional omnichannel home-furnishings retailer in the Netherlands, Belgium and Germany: 68 stores, two distribution centres, €1.1bn revenue. Its strategy for 2027–2029 is called *One Kestrel*.

- [Organisation profile and strategy](landscape/organisation-profile.md): KPIs, IT organisation, constraints
- [Capability map](landscape/capability-map.md): capabilities and where the gaps are
- [Application landscape](landscape/application-landscape.md): applications, integration, technology
- [IT roadmap 2027–2029](roadmaps/strategic-it-roadmap-2027-2029.md): roadmap and hard deadlines

### ArchiMate views

The architecture is also an [ArchiMate model as code](archimate/). One Python file generates diagrams that GitHub renders and an exchange file you can open in [Archi](https://www.archimatetool.com/):

- Current state: [capability map with heat](archimate/views/01-capability-map.md), [application landscape](archimate/views/02-application-landscape-current.md), [technology and hosting](archimate/views/03-technology-and-hosting.md)
- Target state per decision: [GenAI assistant (ADR-0001)](archimate/views/04-target-genai-assistant-adr-0001.md), [one WMS standard (ADR-0002)](archimate/views/05-target-warehouse-adr-0002.md), [customer master and consent (ADR-0003)](archimate/views/06-target-customer-data-adr-0003.md)
- [Roadmap 2027–2029](archimate/views/07-roadmap-plateaus.md) as plateaus and work packages

### CIO dashboard

[`dashboard/generate.py`](dashboard/generate.py) builds a one-page CIO dashboard, [`dashboard/cio-dashboard.html`](dashboard/cio-dashboard.html), from the repository itself: the reviews, the condition register, contracts, ADRs, the Standards Information Base and the application landscape. It shows which initiatives have an Architecture Contract, every open condition on a timeline against the next board dates and the change freeze, what falls due in the next 30 days, decisions, dispensations and the application portfolio by TIME. The as-of date is the latest board date in `reviews/`; use `--date` for another day. It is published at **https://4t4r14n.github.io/cio-office-ea/** by the [Pages workflow](.github/workflows/pages.yml) on every push that changes it.

[`dashboard/board_pack.py`](dashboard/board_pack.py) turns the same data into a six-slide **board pack**, [`dashboard/board-pack.html`](dashboard/board-pack.html): the overall status, where each initiative stands, what must close before each next board meeting, the next 30 days, who owns the open conditions, and decisions, dispensations and fixed dates. Each slide's title is its finding, worked out from the data. Open it at **https://4t4r14n.github.io/cio-office-ea/board-pack.html** and page with the arrow keys; print it from a browser for a PDF with one slide per page.

**Every Monday** the [condition-tracking workflow](.github/workflows/condition-tracking.yml) builds both pages as of that day (never earlier than the latest board date) and attaches them to the run as the artifact `cio-pack-YYYY-MM-DD`. The copies in the repository stay as of the latest board date, so the checks do not change with the calendar.

## Proposals and ARB outcomes

| Proposal | Verdict | Decision | Back at the ARB |
|---|---|---|---|
| [GenAI customer assistant](proposals/genai-customer-assistant.md) | [Endorse with conditions](reviews/2026-12-10-genai-customer-assistant.md): the use case, not yet the vendor. [Checkpoint 21 Jan 2027](reviews/2027-01-21-genai-customer-assistant-checkpoint.md): own assistant on Azure AI Foundry endorsed. [Written procedure 29 Jan 2027](reviews/2027-01-29-genai-customer-assistant-written-procedure.md): all A-conditions met, [Architecture Contract](contracts/2027-01-21-genai-customer-assistant.md) **signed**; build from 1 Feb | [ADR-0001](decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md), [ADR-0004](decisions/ADR-0004-azure-ai-foundry-for-customer-facing-genai-assistants.md) (both Accepted) | 8 Apr 2027 (pilot gate) |
| [Replace the WMS at the Tilburg DC](proposals/wms-tilburg-replacement.md) | [Endorse with conditions](reviews/2026-12-10-wms-tilburg-replacement.md): the replacement, not the proposed product. [Checkpoint 26 Feb 2027](reviews/2027-02-26-wms-tilburg-replacement-checkpoint.md): Duisburg's system endorsed, contract not signed, go-live January 2028. [Working papers](reviews/working-papers/2027-02-26-wms-tilburg-checkpoint/README.md) | [ADR-0002](decisions/ADR-0002-one-wms-standard-for-distribution-centres.md) | 23 Apr 2027 |
| [Customer Data Platform](proposals/customer-data-platform.md) | [Endorse with conditions](reviews/2026-12-10-customer-data-platform.md): the capability, not a CDP as master record | [ADR-0003](decisions/ADR-0003-enterprise-customer-master-and-consent.md) | 12 Mar 2027 |
| [AI e-mail drafting tool](proposals/ai-email-drafting-tool.md) | [Do not endorse](reviews/2027-02-04-ai-email-drafting-tool.md): the tool, not the need. Free use already running is stopped; a reuse-first proposal is invited back. [Working papers](reviews/working-papers/2027-02-04-ai-email-drafting-tool/README.md) | ADR due before the return (A9) | 18 Mar 2027 |

## Advice and impact analysis

Not every question needs the board. The team also gives **advice**: the specialist architects answer at the same time and the Chief Enterprise Architect combines their input into one answer, with the decisions it needs and who takes them. All in [`advice/`](advice/README.md):

- [Can we use a public LLM for product descriptions?](advice/2027-02-08-public-llm-product-descriptions.md) Yes, but not the free chatbot. Read it next to the [DraftWise refusal](reviews/2027-02-04-ai-email-drafting-tool.md) four days earlier: the same kind of tool, the opposite answer, and why.
- [Impact: moving the Azure AD B2C exit to 30 September](advice/2027-02-08-impact-b2c-exit-30-september.md). A [script](tools/impact.py) finds every record that mentions B2C in seconds; the architects then find that the biggest risks sit in records that never mention it. They split on the date, and the analysis sets out the options for the board.

## Decisions

ADR-0001 (21 January 2027) and ADR-0004 (29 January 2027) are *Accepted*; ADR-0002 and ADR-0003 are *Proposed*. Together they set one line: reach core systems only through managed interfaces, use one standard platform per capability, and give core data one owner for the whole company.

| ADR | Decision |
|---|---|
| [ADR-0001](decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md) | AI assistants reach core systems only through managed, customer-scoped APIs |
| [ADR-0002](decisions/ADR-0002-one-wms-standard-for-distribution-centres.md) | One WMS standard for all distribution centres, integrated through Azure Integration Services |
| [ADR-0003](decisions/ADR-0003-enterprise-customer-master-and-consent.md) | Customer master, identity resolution and consent are enterprise capabilities; any CDP is only an activation layer |
| [ADR-0004](decisions/ADR-0004-azure-ai-foundry-for-customer-facing-genai-assistants.md) | Customer-facing GenAI assistants run on Azure AI Foundry in Kestrel's tenant; Copilot Studio stays for internal low-code use |

## Principles

The team's baseline is ten [architecture principles](principles/architecture-principles.md):

1. Business value first
2. Reuse before buy before build
3. Data is an owned asset
4. Secure and private by design
5. Loosely coupled via standard interfaces
6. Cloud-smart, with an exit
7. Standardise the platform
8. Responsible AI
9. Design for operations
10. Decisions are recorded

## Repository layout

```text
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

## Extending the demo

- **New proposal:** copy [templates/request-for-architecture-work.md](templates/request-for-architecture-work.md) to [`proposals/`](proposals/), fill it in, then run `/arb` on it.
- **Change the architecture model:** edit [archimate/model.py](archimate/model.py) and run `python archimate/generate.py` (see [archimate/README.md](archimate/README.md)).
- **New request:** fill in the [Request for Architecture Work form](https://github.com/4T4R14N/cio-office-ea/issues/new?template=request-for-architecture-work.yml) (needs a free GitHub account; keep it fictional). An architect saves the issue as `proposals/<short-title>.md` and runs `/arb` on it. Without GitHub, copy [templates/request-for-architecture-work.md](templates/request-for-architecture-work.md) instead.
- **New decision:** copy [templates/adr.md](templates/adr.md) to `decisions/ADR-NNNN-title.md` with the next number.
- **Track conditions:** the [condition register](governance/condition-register.csv) holds the status of every ARB condition. A weekly workflow reports what is overdue and keeps a GitHub issue up to date ([how it works](governance/README.md)).
- **Before you commit:** run `python checks/check_repo.py`. GitHub runs the same [checks](checks/README.md) on every push and pull request: every ADR must cite and link the principles, every review needs a date when the proposal comes back to the board, and links, the README, the ArchiMate views, the CIO dashboard and the board pack must be up to date, and every abbreviation must be in the [glossary](GLOSSARY.md).
- **Another organisation:** make your own copy (**Use this template** on GitHub, then clone it), open it in Claude Code and type `/new-company`. The [skill](.claude/skills/new-company/SKILL.md) asks about your invented organisation (sector, size, strategy, pain points, name), removes Kestrel's decision trail with [`tools/new_company.py`](tools/new_company.py), rewrites the landscape, roadmap, standards, ArchiMate model and README, writes two first proposals and opens a pull request for you to merge. Then run `/arb` on the first proposal. The architects, the gates and the checks stay as they are. Fictional organisations only: the skill refuses real company data, and the reset refuses to run in the original template.

## Licence

You are welcome to reuse this work; click **Use this template** at the top of the repository to start your own version.

- **Documents and content** (principles, reviews, ADRs, the architects' instructions, the glossary and the rest of the Markdown): Creative Commons Attribution 4.0, see [`LICENSE-docs`](LICENSE-docs). Share and adapt them freely, with credit.
- **Code** (the Python scripts, HTML templates and GitHub workflows): MIT, see [`LICENSE`](LICENSE).

Keep it fictional: do not add real company data to a copy either.

**Using it for your own team, course or demo?** I'd love to hear about it. A mention or a link back to [this repository](https://github.com/4T4R14N/cio-office-ea) is appreciated, and the documents' licence asks you to keep the credit anyway. GitHub's **Cite this repository** button (from [`CITATION.cff`](CITATION.cff)) gives ready-made text.

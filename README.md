# CIO Office: Enterprise Architecture team

A [Claude Code](https://claude.com/claude-code) workspace that works as the Enterprise Architecture (EA) team of a CIO office. Claude acts as the **Chief Enterprise Architect**: it sends each question to the specialist architects it needs and combines their input into one answer a CIO can decide on. Together, the architects form an **Architecture Review Board (ARB)** that reviews proposals.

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

*AI agents prepare, a person decides. The Head of Enterprise Architecture chooses who reviews, settles the disagreements and approves the outcome.*

> **See a person in charge.** A project said it met all ten conditions and [asked the board to sign that day](proposals/checkpoints/wms-tilburg-2027-02-26.md). Seven AI architects [independently advised against it](reviews/working-papers/2027-02-26-wms-tilburg-checkpoint/README.md), and a person [made the decision](reviews/2027-02-26-wms-tilburg-replacement-checkpoint.md), then [merged it](https://github.com/4T4R14N/cio-office-ea/pull/1).

> **Demo only.** *Kestrel Home & Living* is a made-up retailer. Its people, figures, systems and proposals are invented, and any resemblance with a real company is incidental. Do not add real company data to this repository.

<details>
<summary><h2>Never used GitHub before? Click here for a 10-minute tour</h2></summary>

You don't need an account. GitHub is a website where people keep files and every change to them. This page is the front page of one such collection, a *repository*. Click a link below to open a document; it opens as a formatted page you can read like any web page. Use your browser's **Back** button to return here.

Every document in this tour was written by AI agents in Claude Code, each in the role of an architect. The tour mainly follows **one of the four initiatives in this repository** from idea to signed agreement: a **GenAI assistant** that answers customers' questions about orders and invoices. The others are under [See the results](#see-the-results).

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

## See the results

- **[CIO dashboard](https://4t4r14n.github.io/cio-office-ea/):** the status of every initiative on one page.
- **[Board pack](https://4t4r14n.github.io/cio-office-ea/board-pack.html):** the same in six slides.
- **Advice to the CIO:** [can we use a public LLM for product descriptions?](advice/2027-02-08-public-llm-product-descriptions.md) and [what if customer login has to move earlier?](advice/2027-02-08-impact-b2c-exit-30-september.md)
- **[Decisions](decisions/README.md):** the choices that every project has to follow.

The proposals the board has reviewed:

| Proposal | Verdict | Decision | Back at the ARB |
|---|---|---|---|
| [GenAI customer assistant](proposals/genai-customer-assistant.md) | [Endorse with conditions](reviews/2026-12-10-genai-customer-assistant.md): the use case, not yet the vendor. [Checkpoint 21 Jan 2027](reviews/2027-01-21-genai-customer-assistant-checkpoint.md): own assistant on Azure AI Foundry endorsed. [Written procedure 29 Jan 2027](reviews/2027-01-29-genai-customer-assistant-written-procedure.md): all A-conditions met, [Architecture Contract](contracts/2027-01-21-genai-customer-assistant.md) **signed** | [ADR-0001](decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md), [ADR-0004](decisions/ADR-0004-azure-ai-foundry-for-customer-facing-genai-assistants.md) (both Accepted) | 8 Apr 2027 (pilot gate) |
| [Replace the WMS at the Tilburg DC](proposals/wms-tilburg-replacement.md) | [Endorse with conditions](reviews/2026-12-10-wms-tilburg-replacement.md): the replacement, not the proposed product. [Checkpoint 26 Feb 2027](reviews/2027-02-26-wms-tilburg-replacement-checkpoint.md): Duisburg's system endorsed, contract not signed, go-live January 2028. [Working papers](reviews/working-papers/2027-02-26-wms-tilburg-checkpoint/README.md) | [ADR-0002](decisions/ADR-0002-one-wms-standard-for-distribution-centres.md) | 23 Apr 2027 |
| [Customer Data Platform](proposals/customer-data-platform.md) | [Endorse with conditions](reviews/2026-12-10-customer-data-platform.md): the capability, not a CDP as master record | [ADR-0003](decisions/ADR-0003-enterprise-customer-master-and-consent.md) | 12 Mar 2027 |
| [AI e-mail drafting tool](proposals/ai-email-drafting-tool.md) | [Do not endorse](reviews/2027-02-04-ai-email-drafting-tool.md): the tool, not the need. [Working papers](reviews/working-papers/2027-02-04-ai-email-drafting-tool/README.md) | ADR due before the return (A9) | 18 Mar 2027 |

## How it works

### The team

| Architect | Ask them about |
|---|---|
| [Business](.claude/agents/business-architect.md) | Capabilities, operating model, business cases |
| [Information & Data](.claude/agents/data-architect.md) | Data ownership, data quality, privacy |
| [Application](.claude/agents/application-architect.md) | Application landscape, build or buy, vendor choice |
| [Integration](.claude/agents/integration-architect.md) | APIs, events, data exchange with partners |
| [Technology & Cloud](.claude/agents/technology-architect.md) | Hosting, cloud, resilience, run cost |
| [Security](.claude/agents/security-architect.md) | Security by design, access, compliance |
| [AI & Innovation](.claude/agents/ai-architect.md) | AI use cases, EU AI Act, emerging technology |
| [Solution](.claude/agents/solution-architect.md) | Designs a project can deliver |
| [Governance Lead](.claude/agents/governance-lead.md) | Principles and standards; chairs every ARB |

They judge everything against ten [architecture principles](principles/architecture-principles.md), the [technology standards](standards/standards-information-base.md) and the TOGAF Standard, [tailored for Kestrel](framework/tailored-architecture-framework.md). The [glossary](GLOSSARY.md) explains every term.

### An ARB review, step by step

You play the Head of Enterprise Architecture and decide at the three gates marked 🧑.

1. **Intake.** Claude reads the proposal and the relevant context.
2. 🧑 **Gate 1: scope.** You choose which architects review it, and may add a question they must all answer.
3. **Review.** The architects review at the same time, without seeing each other's work. Their reviews are kept unedited.
4. **Chair drafts.** The Governance Lead proposes a verdict and a ruling on every disagreement.
5. 🧑 **Gate 2: rulings.** You accept or overrule each proposed ruling.
6. **Draft outcome.** The review and its conditions go into a pull request, marked `Decided by: pending`.
7. 🧑 **Gate 3: sign-off.** You approve, and **you merge; Claude never does.** Only then does the outcome count.

Each outcome gives a verdict, the date the proposal comes back, and conditions: **A** before a contract or the work starts, **B** before go-live, **C** later. Automatic [checks](checks/README.md) refuse a decision that names no person.

## The fictional company

Kestrel is a home-furnishings retailer in the Netherlands, Belgium and Germany: 68 stores, two distribution centres, €1.1bn revenue. Its strategy for 2027–2029 is called *One Kestrel*.

- **The business:** [organisation and strategy](landscape/organisation-profile.md), [capability map](landscape/capability-map.md), [stakeholders](landscape/stakeholder-map.md)
- **The IT:** [application landscape](landscape/application-landscape.md), [roadmap 2027–2029](roadmaps/strategic-it-roadmap-2027-2029.md)
- **In diagrams:** the [ArchiMate model](archimate/README.md), with the [current landscape](archimate/views/02-application-landscape-current.md) and the [roadmap](archimate/views/07-roadmap-plateaus.md)

## Try it yourself

1. Install [Claude Code](https://claude.com/claude-code) and clone this repository.
2. Open the folder in Claude Code. [CLAUDE.md](CLAUDE.md) sets up the team by itself.
3. Ask a question, or run a review with `/arb proposals/customer-data-platform.md`.

Questions to try:

- *"Which capabilities are the biggest risk for the One Kestrel strategy?"*
- *"What does the move to January 2028 for the Tilburg warehouse mean for the roadmap?"*
- *"Draft an ADR for event-driven stock updates between the order system and the stores."*

**Want your own invented company?** Click **Use this template** at the top of this page, clone your copy, and type `/new-company` in Claude Code. It asks about your company, rewrites Kestrel's context and prepares two first proposals. It ends with a pull request: **your copy keeps showing Kestrel until you merge it** (open the pull request on GitHub, click **Merge pull request**, then **Confirm merge**). A red *Publish dashboard* mark is normal until you [enable GitHub Pages](CONTRIBUTING.md#start-over-with-another-organisation). The architects and the gates stay the same.

**Want to change or extend it?** See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

You are welcome to reuse this work: documents under Creative Commons Attribution 4.0 ([`LICENSE-docs`](LICENSE-docs)), code under MIT ([`LICENSE`](LICENSE)).

**Using it for your own team, course or demo?** I'd love to hear about it. A mention or a link back is appreciated, and the documents' licence asks you to keep the credit. The **Cite this repository** button gives you ready-made text.

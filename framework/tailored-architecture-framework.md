# Kestrel tailored architecture framework (TOGAF)

> Fictional demo. This is the output of the TOGAF **Preliminary phase** for Kestrel's EA team: how the team applies the TOGAF Standard, 10th Edition. TOGAF is meant to be tailored; this page records our tailoring so that every review, decision and roadmap uses the same terms.

## 1. Scope and approach

- **Framework:** the TOGAF Standard, 10th Edition, with the Architecture Development Method (ADM) as the core process.
- **Modelling language:** ArchiMate 3.1, kept as code in [`archimate/`](../archimate/).
- **Architecture levels:** *Strategic* (the One Kestrel strategy and the [roadmap](../roadmaps/strategic-it-roadmap-2027-2029.md)), *Segment* (domains such as customer, supply chain, data), and *Capability* (single initiatives reviewed by the board).
- **Lightweight by design:** an initiative goes through the ADM phases it needs, not all of them. Most proposals enter at Phase A or E and leave through Phase G.

## 2. How we use the ADM

| ADM phase | What we do | Where it lives |
|---|---|---|
| **Preliminary** | Set up the EA capability: team, principles, governance, this framework | [CLAUDE.md](../CLAUDE.md), [`.claude/agents/`](../.claude/agents/), [principles](../principles/architecture-principles.md), this page |
| **A. Architecture Vision** | Accept a Request for Architecture Work, identify stakeholders and their concerns, outline the vision | [`proposals/`](../proposals/) ([template](../templates/request-for-architecture-work.md)), [stakeholder map](../landscape/stakeholder-map.md), [architecture brief](../templates/architecture-brief.md) |
| **B. Business Architecture** | Capabilities, value streams, organisation | [Capability map](../landscape/capability-map.md), [organisation profile](../landscape/organisation-profile.md), [ArchiMate view 1](../archimate/views/01-capability-map.md) |
| **C. Information Systems Architectures** | Data and application architecture, baseline and target | [Application landscape](../landscape/application-landscape.md), [ArchiMate views 2, 4–6](../archimate/README.md) |
| **D. Technology Architecture** | Hosting, platforms, technology standards | [Application landscape (technology)](../landscape/application-landscape.md), [ArchiMate view 3](../archimate/views/03-technology-and-hosting.md), [Standards Information Base](../standards/standards-information-base.md) |
| **E. Opportunities and Solutions** | Options analyses, build/buy/reuse, the first cut of work packages | Options conditions in [`reviews/`](../reviews/), [ADRs](../decisions/) |
| **F. Migration Planning** | Transition Architectures and the Architecture Roadmap | [Roadmap](../roadmaps/strategic-it-roadmap-2027-2029.md), [ArchiMate view 7](../archimate/views/07-roadmap-plateaus.md) |
| **G. Implementation Governance** | Architecture Compliance Reviews, Architecture Contracts, return checkpoints | [`reviews/`](../reviews/) (`Back at the ARB`), [`contracts/`](../contracts/), [checkpoint submissions](../proposals/checkpoints/), [contract template](../templates/architecture-contract.md) |
| **H. Architecture Change Management** | Change requests to principles, standards and decisions; ADR lifecycle (Proposed → Accepted → Superseded) | [`decisions/`](../decisions/), [standards](../standards/standards-information-base.md) |
| **Requirements Management** | Every board condition is an architecture requirement with an owner, a due date and a tracked status | Condition tables (A/B/C) in [`reviews/`](../reviews/), the [condition register](../governance/condition-register.csv) and its [weekly report](../governance/README.md) |

## 3. Architecture Board: terms of reference

The **Architecture Review Board (ARB)** is Kestrel's TOGAF Architecture Board.

- **Members:** the Chief Enterprise Architect, the nine specialist architects (only those an initiative touches review it), chaired by the Architecture Governance Lead.
- **Who decides:** the architects and the chair are AI agents; they prepare, review and propose. A person, the **Head of Enterprise Architecture**, decides: at three gates in every review (scope, rulings on disagreements, sign-off) and by approving the pull request that records the outcome. A review, an accepted ADR or a signed contract without a person in its `Decided by` or `Signed by` line is a draft. See [Human decision gates](#9-human-decision-gates).
- **Responsibilities:** keep the principles and standards current; review initiatives for compliance; decide on dispensations; agree Architecture Contracts; resolve disagreements between domains; record decisions as ADRs.
- **When an initiative comes to the board:** before a contract is signed or a build starts (Phase E/G), at each return checkpoint (Phase G), and before go-live.
- **Output of every review:** a verdict, a TOGAF compliance level, conditions grouped A/B/C, a return date, and any ADR. The rules are enforced by [`checks/`](../checks/README.md).
- **Escalation:** the CIO decides when the board and the business sponsor disagree after the return checkpoint.

### Verdicts

| Verdict | Means |
|---|---|
| Endorse | Compliant as submitted; proceed |
| Endorse with conditions | Proceed once the A-conditions are met; the conditions form the Architecture Contract |
| Do not endorse | Rework and resubmit |

## 4. Architecture Compliance Review

Every review states the **compliance level** of the initiative against the enterprise architecture, using TOGAF's six levels, twice: *as submitted*, and *with the conditions met*.

| Level | Meaning |
|---|---|
| **Irrelevant** | The initiative has no features in common with the architecture specification |
| **Consistent** | It has features in common, and those features are implemented as specified, but it does not implement all relevant features |
| **Compliant** | Some features are not implemented, but everything implemented is in line with the specification |
| **Conformant** | All relevant features of the specification are implemented, and some others are too |
| **Fully conformant** | Full correspondence between the specification and the implementation |
| **Non-conformant** | Some features are implemented not in line with the specification |

The principle-by-principle table in each review is the detail behind the level.

## 5. Dispensations

A **dispensation** is TOGAF's term for a granted, time-limited exception to a principle, standard or ADR (often called a waiver elsewhere). Rules:

- Only the board grants a dispensation, recorded in the review under *Principle compliance and dispensations*, with the principle or standard, the reason, an expiry date and an exit plan.
- A dispensation expires; at expiry the initiative is compliant or comes back to the board.
- Some rules cannot be dispensed, such as the ban on inferring special-category data (GDPR Art. 9) in [ADR-0003](../decisions/ADR-0003-enterprise-customer-master-and-consent.md).

## 6. Architecture Contracts

When the board endorses with conditions, the conditions become an **Architecture Contract** between the board and the delivery owner (Phase G). The contract is agreed at the return checkpoint, using the [contract template](../templates/architecture-contract.md); A-conditions must be met before signature, B-conditions before go-live, C-conditions later.

## 7. Architecture Repository

The repository follows TOGAF's Architecture Repository structure:

| TOGAF repository part | Here |
|---|---|
| Architecture Metamodel | ArchiMate 3.1 as code: [`archimate/model.py`](../archimate/model.py) |
| Architecture Capability | [CLAUDE.md](../CLAUDE.md), [`.claude/`](../.claude/) (team and ARB process), this [`framework/`](./) |
| Architecture Landscape | [`landscape/`](../landscape/), [`archimate/`](../archimate/), [`roadmaps/`](../roadmaps/) |
| Standards Information Base | [`standards/`](../standards/), [`principles/`](../principles/) |
| Reference Library | [`templates/`](../templates/) |
| Governance Log | [`decisions/`](../decisions/) (decision log), [`reviews/`](../reviews/) (compliance assessments, dispensations), [`contracts/`](../contracts/) (Architecture Contracts), [`governance/`](../governance/) (condition status) |
| Architecture Requirements Repository | [`proposals/`](../proposals/) and the condition tables in [`reviews/`](../reviews/) |
| Solutions Landscape | Not kept here: solution building blocks belong to the delivery teams |

## 8. Roles

| TOGAF role | Kestrel |
|---|---|
| Decision-maker for the Architecture Board | Head of Enterprise Architecture (a person) |
| Architecture Board chair (drafts the verdict) | Architecture Governance Lead (`governance-lead` agent) |
| Lead / Chief Enterprise Architect (advises) | Claude, as Chief Enterprise Architect |
| Business Architect | `business-architect` (Phase B) |
| Data Architect | `data-architect` (Phase C, data) |
| Application Architect | `application-architect` (Phase C, applications) |
| Technology Architect | `technology-architect` (Phase D) |
| Integration Architect | `integration-architect` (Phases C–D, interoperability) |
| Security Architect | `security-architect` (security across all phases) |
| AI & Innovation Architect | `ai-architect` (Phases A, C and E for AI) |
| Solution Architect | `solution-architect` (Phases E–G) |
| Sponsor | The business owner who submits the Request for Architecture Work |

## 9. Human decision gates

AI agents do the legwork of every review; a person makes the decisions. The [`/arb` skill](../.claude/skills/arb/SKILL.md) stops three times for the Head of Enterprise Architecture:

| Gate | When | The human decides |
|---|---|---|
| 1. Scope | After intake, before any architect reviews | Which architects review, and any question they must answer |
| 2. Rulings | After the architects' reviews, before the verdict | Each disagreement: accept the AI chair's proposed ruling, or overrule it with a reason |
| 3. Sign-off | After the review, conditions and dashboard are drafted | Approve, or send back. The outcome lives on a branch and in a pull request until the human approves; merging the pull request is the board's decision |

Records show who did what: `Prepared by` names the agents, `Decided by` (reviews and ADRs) and `Signed by` (contracts) name the person and the date. The [checks](../checks/README.md) refuse an agent as decider and, on `main`, refuse a record that is still `pending`. The dashboard leaves out reviews that are not yet decided.

Decisions recorded before these gates existed say so: they were approved as drafted.


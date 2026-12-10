# TOGAF alignment review

- **Date:** 2026-12-10
- **Scope:** the whole repository: team and process, principles, landscape, roadmap, proposals, reviews, decisions, ArchiMate model, checks
- **Reference:** the TOGAF Standard, 10th Edition (ADM, Architecture Board and governance, compliance, Architecture Repository, Enterprise Continuum, stakeholder management)

## Conclusion

The repository is now **aligned with TOGAF**, as tailored in the [Kestrel framework](tailored-architecture-framework.md). Before this review, the substance was largely there: principles, a board with conditions, baseline and target views, a roadmap with plateaus, and a decision log. What was missing was the TOGAF structure around it: the Preliminary-phase framework, the TOGAF format for principles, a Standards Information Base, stakeholder management, the TOGAF compliance levels, dispensations and Architecture Contracts. All of these were added, and the [checks](../checks/README.md) now enforce the key rules on every change.

**A note on "TOGAF compliant".** The Open Group certifies people and tools, not an organisation's architecture content, so there is no official compliance stamp for a repository like this. TOGAF expects to be tailored; this review checks that the tailoring is explicit and that the TOGAF concepts are applied consistently. It was done from working knowledge of the standard, not checked line by line against the licensed text.

## Findings and changes

| # | TOGAF concept | Before | Change | Status |
|---|---|---|---|---|
| 1 | **Preliminary phase:** tailored framework, governance, EA capability | Implicit in CLAUDE.md ("frameworks are tools") | Added the [tailored architecture framework](tailored-architecture-framework.md): ADM mapping, levels, roles, repository structure | Aligned |
| 2 | **Architecture principles** in the format Name, Statement, Rationale, Implications | One line per principle | [Rewritten](../principles/architecture-principles.md) in the TOGAF format, numbering P1–P10 kept; checked automatically | Aligned |
| 3 | **ADM phases** | Not named in reviews or decisions | Mapped in the framework; every review states its ADM phase (checked); every agent knows its phases | Aligned |
| 4 | **Architecture Board** | ARB existed, without terms of reference | Terms of reference, verdicts and escalation in the framework | Aligned |
| 5 | **Architecture Compliance Review** with the six TOGAF levels | Principle table with ✅/⚠️/❌, no level | Every review states its level as submitted and with conditions met; checked against the principle table | Aligned |
| 6 | **Dispensations** | Called "waivers" | Renamed in reviews, templates, agents and ADR-0002; process in the framework | Aligned |
| 7 | **Architecture Contracts** (Phase G) | Conditions only | Conditions are named as the contract content; [contract template](../templates/architecture-contract.md) added | Aligned; contracts are signed at the return checkpoints |
| 8 | **Request for Architecture Work** (Phase A input) | Proposals without a standard form | [Template](../templates/request-for-architecture-work.md) added | Aligned for new proposals; the three existing proposals keep their form |
| 9 | **Stakeholder management** | Missing | [Stakeholder map](../landscape/stakeholder-map.md) with concerns, engagement and views | Aligned |
| 10 | **Standards Information Base** | Missing; P7 referred to a "technology radar" that did not exist | [Standards Information Base](../standards/standards-information-base.md) with Standard, Trial, Contain, Retire and Not permitted | Aligned |
| 11 | **Architecture Repository** structure | Folders without a TOGAF mapping | Mapping in section 7 of the framework | Aligned |
| 12 | **Baseline, Transition and Target Architectures; Architecture Roadmap** (Phases B–F) | Landscape and roadmap without TOGAF terms | Roadmap labelled: 2026 baseline, 2027–2028 transition, 2029 target, work packages | Aligned |
| 13 | **Requirements Management** | Conditions with owners and due dates | Named as the architecture requirements in every review | Aligned |
| 14 | **Architecture content and metamodel** | ArchiMate model as code | No change: ArchiMate is The Open Group's modelling language for TOGAF | Aligned |
| 15 | **Decision log** (Governance Log) | ADRs | Architecture domain added to ADRs (checked); ADRs named as the decision log | Aligned |
| 16 | **Phase H, Architecture Change Management** | ADR statuses only | Principles and standards change only through the board (Phase H) | Aligned |

## Not changed, on purpose

- **The three existing proposals** keep their original form; they were submitted before the Request for Architecture Work template existed.
- **No signed Architecture Contracts yet.** The contracts for the GenAI assistant, the WMS and the CDP are agreed at their return checkpoints (21 January, 26 February and 12 March 2027).
- **Solutions Landscape:** solution building blocks belong to the delivery teams, not to this repository.
- **No full ADM cycle per initiative.** As TOGAF allows, an initiative goes through the phases it needs.

## Follow-up

- Set up an Architecture Contract for each endorsed initiative at its return checkpoint.
- Review the Standards Information Base when the options analyses for the AI platform and the CDP are done.
- Assess EA maturity (for example with an architecture capability maturity model) once a year, as part of the Preliminary phase.

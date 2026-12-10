# CIO Office: Enterprise Architecture team

A Claude Code workspace that works as the EA team of a CIO office. I created this to see how GenAI could support me in my work as an Enterprise Architect. Everything in this repository is fictional and any resemblance with a real company is incidental.

Each architect is a subagent, and they review proposals together as an Architecture Review Board.

- **Team and way of working:** [CLAUDE.md](CLAUDE.md)
- **Architects:** [.claude/agents/](.claude/agents/), nine specialist roles
- **Architecture Review Board:** run `/arb <proposal or file>` ([skill](.claude/skills/arb/SKILL.md))
- **Principles:** [principles/](principles/)
- **Decisions (ADRs):** [decisions/](decisions/)
- **ARB outcomes:** [reviews/](reviews/)
- **Templates:** [templates/](templates/)

## Demo organisation: Kestrel Home & Living (fictional)
The team works for a fictional omnichannel retailer of home furnishings (NL/BE/DE, €1.1bn revenue). It has a strategy, a capability map, an application landscape and a roadmap:
- [Organisation profile and strategy](landscape/organisation-profile.md)
- [Capability map](landscape/capability-map.md)
- [Application landscape](landscape/application-landscape.md)
- [IT roadmap 2027–2029](roadmaps/strategic-it-roadmap-2027-2029.md)

## Proposals for the ARB
| Proposal | Status |
|---|---|
| [GenAI customer assistant](proposals/genai-customer-assistant.md) | Reviewed: [ARB outcome](reviews/2026-12-10-genai-customer-assistant.md), [ADR-0001](decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md) |
| [Replace the WMS at the Tilburg DC](proposals/wms-tilburg-replacement.md) | Reviewed: [ARB outcome](reviews/2026-12-10-wms-tilburg-replacement.md), [ADR-0002](decisions/ADR-0002-one-wms-standard-for-distribution-centres.md); back at the ARB on 26 Feb 2027 |
| [Customer Data Platform](proposals/customer-data-platform.md) | Reviewed: [ARB outcome](reviews/2026-12-10-customer-data-platform.md), [ADR-0003](decisions/ADR-0003-enterprise-customer-master-and-consent.md); back at the ARB on 12 Mar 2027 |

## Usage
Open this folder in Claude Code and ask an architecture question, or run `/arb` on a proposal.

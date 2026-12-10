# CIO Office: Enterprise Architecture team

A Claude Code workspace that works as the EA team of a CIO office. Each architect is a subagent, and they review proposals together as an Architecture Review Board.

- **Team and way of working:** [CLAUDE.md](CLAUDE.md)
- **Architects:** [.claude/agents/](.claude/agents/), nine specialist roles
- **Architecture Review Board:** run `/arb <proposal or file>` ([skill](.claude/skills/arb/SKILL.md))
- **Principles:** [principles/](principles/)
- **Decisions (ADRs):** [decisions/](decisions/)
- **ARB outcomes:** [reviews/](reviews/)
- **Templates:** [templates/](templates/)

## Example
[proposals/genai-customer-assistant.md](proposals/genai-customer-assistant.md) is a fictional test case. You can read the [ARB review](reviews/2026-12-10-genai-customer-assistant.md) and [ADR-0001](decisions/ADR-0001-ai-access-to-core-systems-via-managed-apis.md) that came out of it.

## Usage
Open this folder in Claude Code and ask an architecture question, or run `/arb` on a proposal.

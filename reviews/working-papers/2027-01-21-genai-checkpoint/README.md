# Working papers: GenAI checkpoint, 21 January 2027

These are the five architects' own reviews of the [GenAI customer assistant checkpoint](../../../proposals/checkpoints/genai-customer-assistant-2027-01-21.md), written in parallel and **before** the chair (the governance lead) combined them into the [board's outcome](../../2027-01-21-genai-customer-assistant-checkpoint.md). Each architect saw the same submission but read it through their own discipline, and none of them saw the others' reviews.

| Architect | Working paper | Their bottom line |
|---|---|---|
| Security | [security.md](security.md) | Do not sign. A4 is not met: the partner has tenant access without an assessment. **Non-conformant** as submitted. |
| AI & Innovation | [ai.md](ai.md) | Do not sign yet; A2 and A6 can close by 31 Jan. Compliant as submitted. |
| Technology & Cloud | [technology.md](technology.md) | Do not sign until the cost breakdown (A8) and exit plan (A10) are in. Compliant as submitted. |
| Application | [application.md](application.md) | Do not sign. A6 and A10 are not met; Copilot Studio was dropped without a word. Compliant as submitted. |
| Integration | [integration.md](integration.md) | **Integration does not block signing now**, if the B2C dispensation is recorded. |

## Where they disagreed, and what the chair did

| Question | What the architects said | Chair's ruling |
|---|---|---|
| **A2: is the AI Act work done?** | Security: **Met** (DPIA, threat model and classification exist). AI: **Not met**, there is no signed classification rationale and no register entry, which principle P8 requires before build. | Not met, restated. The AI architect's stricter reading won, because it is the discipline that owns P8. |
| **A6: is the options analysis complete?** | AI: the substance is good, the board can close A6 today by accepting ADR-0004. Application: **not met**, Copilot Studio (already licensed) was never assessed and the cost comparison cannot be checked. | Not met, restated with the Application architect's two gaps. ADR-0004 stays Proposed until they close. |
| **A10: is there an exit plan?** | Integration: **Met** for its part, the APIs survive any platform swap. Technology and Application: **Not met**, a paragraph is not a plan and it misses the real exits (model retirement, the partner leaving). | Not met. A one-page exit plan with steps, cost and duration. |
| **A1: are the APIs good enough?** | Both Security and Integration: **Met**, but each wanted extra evidence: Security an independent test that one customer cannot see another's orders, Integration the identity each API uses towards SAP. | Met, with both concerns turned into B-conditions (pen-test scope and least-privilege backend identities). |
| **Compliance level as submitted** | Security: **Non-conformant** (partner without assessment, P4). AI, Technology, Application: **Compliant**. Integration: Compliant *only* with a dispensation for B2C tokens. | **Non-conformant**. One unmet principle outweighs four "Compliant" readings, and the B2C use got Dispensation D1. |
| **Sign the contract today?** | Four said no. Integration said it would not block. | Not signed; signed later by written procedure on 29 January. |
| **Who owns the run after the partner leaves?** | Technology: the partner's nine months end in the November peak and freeze. Application: two internal AI engineers must be in post before the pilot. | Both kept as separate conditions. |

## Things only one architect saw

- **Security:** if the partner contract was signed before the assessment, that is already a principle breach and must be recorded.
- **AI:** abuse monitoring at Microsoft can keep prompts for up to 30 days, outside our own logs.
- **Technology:** the claimed cost per conversation only adds up at about four times the expected volume.
- **Application:** Foundry's orchestration is not in the standards list, so it needs a Phase H change or a dispensation.
- **Integration:** the roadmap and the December review disagree on when Phase 2 runs (2028 against Q3–Q4 2027).

## Why keep these

The final review reads as one voice. These papers show how it got there: five specialists who agree on the direction but differ on what "done" means, and a chair who has to pick. All five proposed a condition numbered **B12**, each meaning something different; the chair renumbered all of them in the review.

From now on the [`/arb` skill](../../../.claude/skills/arb/SKILL.md) keeps working papers for every review, in a folder next to it under `reviews/working-papers/`.

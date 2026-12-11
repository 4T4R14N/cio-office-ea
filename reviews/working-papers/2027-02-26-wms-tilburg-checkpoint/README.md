# Working papers: WMS Tilburg checkpoint, 26 February 2027

Seven architects reviewed the [project's submission](../../../proposals/checkpoints/wms-tilburg-2027-02-26.md) independently. The chair combined their reviews and proposed rulings; the Head of Enterprise Architecture decided. The result is the [board's outcome](../../2027-02-26-wms-tilburg-replacement-checkpoint.md).

This is the first review run with the [human decision gates](../../../framework/tailored-architecture-framework.md#9-human-decision-gates).

## Gate 1: who reviews?

Six architects were proposed. The Head of Enterprise Architecture **added the Information & Data architect**, because the project wants to measure picking speed per employee, and asked everyone one question: *is it safe to sign today?*

| Architect | Their bottom line |
|---|---|
| [Business](business.md) | No. The payback limit is not met once all costs count; wait for the works council. |
| [Application](application.md) | No. Right system, but the evidence, the costs and the safety net are incomplete. |
| [Integration](integration.md) | No. Allow the carrier hub temporarily, with the exit paid for now. |
| [Technology & Cloud](technology.md) | No. Weekend recovery is too slow, and both network lines share one duct. |
| [Security](security.md) | No. The fix for support from outside the EU must be in the contract. |
| [Solution](solution.md) | No. The dates do not add up; commit to January 2028. |
| [Information & Data](data.md) | No. The business case relies on employee monitoring that is not agreed. |

## Gate 2: where they disagreed, and what was decided

| Question | What the architects said | Chair's proposal | Decision |
|---|---|---|---|
| Sign today? | All seven: no | Don't sign | Accepted |
| Go-live | Project: September 2027. Business: January 2028. Solution: commit to January, September as a target | January 2028 | Accepted |
| Return date | Solution: 12 March. Application, Technology: 19 March. Business: after 15 April | 23 April | Accepted |
| Carrier hub | Integration: allow temporarily. Security: not yet | Refuse | Accepted |
| Payback | Business, Technology, Application: above 3 years | Prove 3 years by 16 April | Accepted |
| Supplier assessment (A8) | Data: met. Security: not met | Not met | Accepted |
| ADR-0002 | Project: accept now. Application: amend first | Decide on 23 April | Accepted |

## Things only one architect saw

- **Application:** the Application architect helped write the submission, and said so; someone else should check that part.
- **Integration:** 15-minute messages may be too slow for real-time waves.
- **Technology:** the pilot starts three weeks before the second network line arrives.
- **Security:** Duisburg already runs on this system, so its data may be visible outside the EU today.
- **Solution:** the planned go/no-go of 15 August is a Sunday.
- **Data:** hiding speed per employee on the screen is not enough, because the scans still record who did what.

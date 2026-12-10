# Input: Integration Architect

**Impact analysis of 8 February 2027: moving the Azure AD B2C exit to 30 September 2027.** Raw input from the [`integration-architect`](../../../.claude/agents/integration-architect.md) agent, unedited apart from this header and the list of files it read. The combined analysis is [here](../../2027-02-08-impact-b2c-exit-30-september.md).

---

**Assessment: what is affected**
| Record | Condition / owner | Impact |
|---|---|---|
| SIB row 65, dispensation D1 (checkpoint review 2027-01-21, contract D1) | D1 / Integration lead + Identity programme lead | Expiry moves from 31 Dec to 30 Sep 2027. This needs a board ruling. The historical reviews are not edited. |
| Condition register and contract, C7 "B2C dispensation closed" | C7 / Integration lead + Identity programme lead | Due date moves to 30 Sep. The contract's "D1 expiry" compliance checkpoint row moves with it. |
| Contract, B18 exit design | B18 / same owners, due 12 Apr | Date unaffected, but needs re-scoping. It must add tokens from both login providers being accepted during migration (API Management validates both issuers) and a cutover rehearsal date. |
| GenAI contract validity (go-live + 3 months = 15 Sep 2027) | Contract owner | **This gap exists today:** C7 falls after the contract lapses. With 30 Sep the gap shrinks to two weeks, but C7 still needs a contract amendment or must carry into the Phase 2 contract. |

**Impact the scan cannot see**
- **Customer Data Platform (CDP) phase 1, conditions B8 / A9** (Steering committee; IT portfolio + Chief Marketing Officer (CMO)). Go-live is due "by 30 Sep", with no cutover in the WMS (warehouse management system) cutover week. The login cutover would land in the same window and draw on the same Integration and Platform capacity. CDP identity resolution (ADR-0003) also has to map the B2C user ID to the new provider's ID, so the two cutovers are coupled.
- **WMS Tilburg (support ends December 2027)** has priority on shared capacity. September is already crowded.
- **Webshop and app login (Salesforce Commerce Cloud)** is not named anywhere in the records. It is the main consumer, with the largest regression surface.
- **Assumption:** customers migrate just in time, at their first login. That only works while B2C is still running. Ending B2C on 30 Sep with no overlap leaves customers who have not migrated facing a forced password reset just before Black Friday. **The Security architect should confirm this.**

**Not really affected**
SIB row 64 (Entra External ID is the Standard), landscape row 22, the roadmap 2027 cell (still 2027), ArchiMate `model.py` (no date in it), the proposal and the A1 checkpoint lines, the written-procedure text (historical), and ADR-0001 (it does not depend on which login provider is used). The contract's standards list is also unaffected.

**Recommendation: accept with conditions**
In practice 31 Dec was never the real deadline: the change freeze from 1 Nov meant the latest workable date was already 31 Oct. Moving to 30 Sep costs about one month.
1. Cut over login in the first half of September. It must not fall in the WMS cutover week or the CDP go-live week. Go/no-go on 31 Aug, together with CDP B8. B2C stays available as a rollback until 30 Sep.
2. B18 adds tests for tokens from both providers and for the stable customer-number claim. Rehearse in acceptance testing by 31 Jul.
3. The board moves the D1 and C7 dates to 30 Sep and fixes the contract-validity gap.
4. The portfolio's September capacity check covers the WMS, CDP and identity cutovers together.
5. Fallback if the go/no-go fails: ask the vendor for a short licence extension (**assumption:** one can be negotiated), otherwise renew. Never cut over in October or during the freeze.

**Open questions**
- Is Microsoft's renewal really fixed at 12 months, or can the licence be pro-rated?
- How many customers are still not migrated, and is a bulk migration possible?

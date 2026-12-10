# Impact analysis: moving the Azure AD B2C exit to 30 September 2027

- **Date:** 2027-02-08
- **For:** CIO and the Architecture Review Board (session of 18 March 2027)
- **Change proposed by:** identity programme
- **Prepared by:** Claude as Chief Enterprise Architect, from a [mechanical scan](inputs/2027-02-08-impact-b2c-exit-30-september/scan.md) of the repository and the [Integration](inputs/2027-02-08-impact-b2c-exit-30-september/integration.md), [Security](inputs/2027-02-08-impact-b2c-exit-30-september/security.md) and [Solution](inputs/2027-02-08-impact-b2c-exit-30-september/solution.md) architects' input
- **Type:** advice. Changing the standards list is a Phase H decision for the board; nothing has been changed yet.

## The proposed change

Customer login moves from Azure AD B2C (*Retire*) to Entra External ID (*Standard*). Today the [standards list](../standards/standards-information-base.md) and dispensation D1 say the exit happens "at the cutover, at the latest 31 December 2027". The identity programme proposes **30 September 2027**, because Kestrel's B2C licence renewal falls due on 1 October and would run for 12 months.

## Short answer

**Do not accept 30 September as a hard switch-off yet.** The architects agree on what is affected but split on the date, and the deciding facts are not known: whether the vendor offers a shorter extension, and whether the identity team is separate from the people already committed in September. Get those two answers by 12 March and let the board decide on 18 March. If no short extension exists, my advice is to move the cutover to February–March 2028 and pay the renewal.

## What the scan found, and what it missed

The [impact finder](../tools/impact.py) listed **31 mentions** in 7 kinds of records and 2 open conditions in seconds. The architects then judged them:

| | Count | What they are |
|---|---|---|
| **Really affected** | 4 | The standards list line for B2C and dispensation D1 (expiry date); condition **C7** "B2C dispensation closed" (due date); the contract's D1 checkpoint row; condition **B18** "exit design" (same date, wider scope) |
| **Mentioned, not affected** | about 27 | Entra External ID as *Standard*, earlier reviews and proposals (historical records, not to be edited), the roadmap year, the ArchiMate model (no dates in it), ADR-0001 (does not depend on which login service is used) |
| **Affected, but never mention B2C** | 5 | WMS Tilburg cutover **15 Sep** with six weeks of support afterwards; CDP go/no-go **31 Aug** (B8) and consent service live **30 Sep** (B1); GenAI exit test **30 Sep** (C4) and peak load test **1 Oct** (B8); the webshop and app login itself; the CDP's golden customer ID, which must map to the new login IDs |

The last row is the point of an impact analysis: **the biggest risks were in records that never mention the technology.** A search finds words; architects find dependencies.

## Where the architects agree

- **31 December was never the real deadline.** The change freeze starts 1 November, so the latest workable cutover was already about 31 October. The proposal pulls the date forward by one month, not three.
- **The B2C exit design (B18, 12 April) stays and grows:** the assistant's APIs must accept tokens from both login services during the move, and take the customer number from a stable claim that matches the CDP's golden customer ID (ADR-0003).
- **The penetration test (GenAI condition B2) must be rerun** on Entra tokens before any cutover, including the test that one customer cannot see another's orders. The scan could not see this.
- **A migration threat model is needed by 31 May:** 2.3 million loyalty members, forced password resets invite phishing and credential stuffing, and loyalty points are an easy target after an account takeover.

## Where they disagree

| | Integration | Security | Solution |
|---|---|---|---|
| **Recommendation** | Accept with conditions | Accept with conditions | Propose another date |
| **Cutover** | First half of September; go/no-go 31 Aug | By 7 September; go/no-go 31 Aug | February–March 2028 |
| **30 September means** | B2C available as a rollback until then | The latest full switch-off, not the cutover date | Not feasible without forcing resets |
| **If it slips** | Short licence extension, otherwise renew; never cut over in October | Move after 6 January 2028; the board extends D1 to 31 March 2028 | Already planned after the freeze |
| **Main concern** | Capacity of the Integration lead, who also owns WMS and CDP integration | Account takeover in the weeks before Black Friday | A fourth cutover in the busiest month, for the same teams |

The crux is a fact the architects all flag as an assumption: **B2C probably cannot export password hashes.** Customers are then moved at their next login, which only works while B2C still runs. Switching B2C off on 30 September would force a password reset on every customer who has not logged in during September, weeks before Black Friday. Integration and Security accept 30 September only with a September cutover and no forced resets; Solution concludes that the two cannot both be true.

## My advice

1. **Now, regardless of the date:** keep B18 on 12 April with the scope above; the CISO and the identity programme lead deliver the migration threat model by 31 May; the B2 rerun is planned two weeks before any cutover.
2. **By 12 March:** Vendor Management asks for a 6-month or pro-rata B2C extension; the identity programme confirms its team size and the password migration approach; IT portfolio management runs one capacity check over September covering WMS, CDP, GenAI and identity (CDP condition A9 already asks for one by 26 February; extend it).
3. **On 18 March, the board decides between:**

| Option | Cutover | B2C runs until | Trade-off |
|---|---|---|---|
| **A. As proposed** | ~7 Sep 2027 | 30 Sep 2027 | Saves the renewal (about €120k a year, an assumption); forced resets for customers who did not log in during September; four cutovers in one month |
| **B. Short extension** | ~7 Sep 2027 | ~31 Jan 2028 | Customers move at their own login; still four cutovers in September. Only possible if the vendor offers it |
| **C. After the freeze** | Feb–Mar 2028 | Renewed until autumn 2028 | Lowest delivery risk; costs the renewal; D1 extended to 31 Mar 2028 |

**I advise C unless B is available, and A only if the capacity check shows a separate identity team and the vendor confirms password migration works.** The argument that decides it for me: 38% of Kestrel's €1.1bn revenue is online, and an hour of login failure in the peak season costs more than the renewal.

## What changes once the board decides

The records to update are few and known: the B2C line and dispensation D1 in the standards list, the due date of C7 (and B18's scope) in the condition register, and the D1 checkpoint row in the GenAI contract (which also needs to cover C7, because the contract lapses on 15 September at go-live plus three months). Earlier reviews stay as they are: they record what was decided then.

Principles: [P4](../principles/architecture-principles.md#p4-secure-and-private-by-design), [P6](../principles/architecture-principles.md#p6-cloud-smart-with-an-exit), [P7](../principles/architecture-principles.md#p7-standardise-the-platform), [P9](../principles/architecture-principles.md#p9-design-for-operations).

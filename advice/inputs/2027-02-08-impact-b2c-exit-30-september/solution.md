# Input: Solution Architect

**Impact analysis of 8 February 2027: moving the Azure AD B2C exit to 30 September 2027.** Raw input from the [`solution-architect`](../../../.claude/agents/solution-architect.md) agent, unedited apart from this header and the list of files it read. The combined analysis is [here](../../2027-02-08-impact-b2c-exit-30-september.md).

---

**Assessment**
The old date of "31 Dec 2027 at the latest" was never real. The change freeze runs from 1 November, so the latest usable cutover was already about 31 October. In practice the proposal pulls the date forward by one month, not three. The real question is whether a safe cutover fits before 30 September.

Realistic plan, assuming the programme is mobilised by 1 March:
- **Design, Mar–mid Apr:** tenant, user flows, migration approach. The B18 exit design for the assistant's APIs is due 12 Apr.
- **Build, mid Apr–Jun:** webshop and app login, MFA and social login, token validation in API Management (the gateway in front of the APIs).
- **Test, Jul–Aug:** integration, penetration and load test at 1.5x peak. Go/no-go about 31 Aug.
- **Migration waves, Sep:** staff, then about 5% of customers, then each country.
- **Hypercare** (intensive support after cutover)**, Oct:** about 4 weeks, ending at the freeze.

That leaves no slack. And the wave approach has a catch (assumption): B2C cannot export password hashes. So customers are moved when they next log in, which needs B2C running for months after the switch. Getting rid of B2C on 1 October would mean forcing 2.3m customers to reset their passwords just before Black Friday.

**Collisions (late August to October 2027)**
- **WMS Tilburg (warehouse system):** go/no-go 15 Aug, cutover 15 Sep, at least 6 weeks of hypercare. The board gave it priority on the Integration lead and the Platform team.
- **CDP (Customer Data Platform) phase 1:** go/no-go 31 Aug, live by 30 Sep. It uses the same Customer & Commerce team and the same customer identity, and its golden customer ID gets tangled if login IDs change that same week.
- **GenAI assistant:** exit test (C4) due 30 Sep and load test (B8) due 1 Oct, both on the Platform team. The partner hand-over must stay out of peak (B17).
- **Same owners:** the Integration lead owns B18, C7, WMS integration and CDP feeds.

**Not really affected, despite the scan**
- ArchiMate model and application landscape: no date in them, the 2027 plateau still holds.
- Proposal texts and the 10 Dec and 21/29 Jan reviews: historical records, leave them as they are.
- SIB line 64 (Entra External ID is the Standard): unchanged.

The real edits are limited to: SIB line 65, the D1 expiry, the C7 due date, and the contract checkpoint dated 2027-12-31. The scan did miss things: WMS and CDP never mention B2C, yet they are the main delivery risk.

**Recommendation: propose another date**
- Plan the cutover for **February–March 2028**, after the freeze and outside the WMS and CDP windows.
- Ask Vendor Management now for a **6-month or usage-based extension** instead of a 12-month renewal.
- If only 12 months is on offer, pay it. **Assumption: about €120k a year** (B2C plus a short overlap with External ID). Treat it as insurance: 38% of €1.1bn revenue is online, so one hour of login outage in peak season can cost more than that.
- D1 and C7 need a new date (31 Mar 2028). That is a board decision; route it to the governance lead.
- Keep B18 on 12 Apr: dual-issuer token validation makes the date move safe for the assistant.

**Risks and trade-offs**
- 30 Sep saves about €120k (assumed), but adds a fourth cutover in the busiest month of 2027 for the same teams.
- The later date stretches D1 by one quarter. That is low risk if B18 is delivered.

**Open questions and assumptions**
- Licence terms: is a shorter term possible, and is pricing per active user? (Not in the repository.)
- How large is the identity programme team, and is it separate from Customer & Commerce?
- Do you accept the password-hash assumption? The Security and Integration architects should confirm the migration approach.

# Advice to the CIO

Not everything goes to the Architecture Review Board. Most questions to the EA team need **advice**: the Chief Enterprise Architect asks the specialist architects it needs, at the same time, and combines their input into one answer. Advice takes no decision; it says which decisions are needed and who takes them.

| Date | Question | Short answer | Architects |
|---|---|---|---|
| 8 Feb 2027 | [Can we use a public LLM for product descriptions?](2027-02-08-public-llm-product-descriptions.md) | Yes to AI-written descriptions, no to the free consumer chatbot. Pilot 500 products on the AI service in our own tenant, with facts only from the PIM | AI, Security, Data, Business |
| 8 Feb 2027 | [Impact: moving the Azure AD B2C exit to 30 September 2027](2027-02-08-impact-b2c-exit-30-september.md) | Not as a hard switch-off yet: the architects split on the date. Get two facts by 12 March; the board decides on 18 March | Integration, Security, Solution |

Each advice keeps the architects' own input, unedited, under [`inputs/`](inputs/).

## Impact analysis

An impact analysis answers "what does this change touch?". It starts with a mechanical scan, then the architects judge it:

```
python tools/impact.py "Azure AD B2C" "B2C" "Entra External ID"
```

[`tools/impact.py`](../tools/impact.py) lists every standard, decision, contract, review, roadmap line, landscape entry, proposal and model element that mentions the terms, plus the open ARB conditions. It finds words, not dependencies: in the B2C analysis the biggest risks sat in records that never mention B2C.

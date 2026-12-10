# Closure evidence: GenAI customer service assistant, written procedure of 29 January 2027

*Fictional project report for the Kestrel demo. It answers the six A-conditions the board restated at the [return checkpoint of 21 January 2027](../../reviews/2027-01-21-genai-customer-assistant-checkpoint.md), for the chair's written procedure on 29 January 2027. The demo moves forward in time to this date.*

- **Submitted by:** Head of Customer Service (delivery owner), on 27 January 2027
- **Confirmations from:** CISO (A4), DPO (A2, A3), Application architect (A6, A10), FinOps lead (A8)
- **Asked of the chair:** confirm A2, A3, A4, A6, A8 and A10 closed, accept ADR-0004, and sign the [Architecture Contract](../../contracts/2027-01-21-genai-customer-assistant.md) so the build starts on 1 February 2027.

## A2. AI Act record

- Classification rationale signed by the DPO and the AI architect on 25 January: **limited risk**. The assistant answers questions and looks up the customer's own orders and invoices. It takes no decisions about customers, does no profiling and is not used in any Annex III area. Transparency (Art. 50): a notice at the start of every chat, and "AI-generated" on summaries handed to agents.
- Entry **AI-001** in the AI use-case register: owner, classification, evaluation set, human oversight (agents review handed-over cases), review date 15 June 2027.

## A3. Data protection terms

1. **Logs:** conversation logs in Log Analytics keep a pseudonymous session ID; customer number and name are replaced before logging. Retention 90 days. Evidence: workspace configuration and a sample log extract reviewed by the DPO on 24 January.
2. **Partner:** sub-processor list received (one: the partner's EU-based subsidiary for testing). Contract addendum signed on 26 January: return or deletion of data, logs and index within 30 days of exit, with a deletion certificate.
3. **Abuse monitoring:** Kestrel applied to Microsoft for **modified abuse monitoring** on 22 January; the decision is pending. Until it is granted, the **DPO has signed a risk acceptance** (25 January) for Microsoft's retention of flagged prompts, limited to Phase 1, with a review on 8 April 2027.

## A4. Implementation partner assessment and access

- **The partner contract was signed on 8 January 2027, before any assessment.** The CISO records this as a **breach of P4** in the security exception log (SEC-2027-004). Remediation: the addendum of 26 January adds the NIS2 security clauses below.
- NIS2 supplier assessment completed on 26 January: ISO 27001 certificate (valid to 2028), all staff on the account EU-based and screened, incident notification within 24 hours, audit rights. Result: **acceptable, medium risk**, one finding: the partner's own laptops are not managed by Kestrel, so access is only through Kestrel's virtual desktops.
- Access controls in place since 24 January: named accounts with MFA, **Entra PIM** just-in-time roles, no standing rights on the production subscription, sessions logged to Sentinel. Until signature, the partner has worked only in non-production with synthetic data, as the board required.

## A6. Options analysis completed as ADR-0004

**Test evidence.** A two-week spike (11–22 January) ran the same 300-question golden set, the same knowledge base and the same two APIs on each option that could be built in the time. Threshold set for B1: **at least 90% grounded and correct answers**.

| Option | Grounded and correct | Tool use (order, invoice) | Notes |
|---|---|---|---|
| (b1) Azure AI Foundry in our tenant | **92%** | Works, customer-scoped | Evaluation runs as code in the pipeline |
| (b2) Copilot Studio (licensed, E5) | 85% | Works through custom connectors; customer token passing needed a workaround | Evaluation largely manual; web channel billed per message |
| (c) Contact-centre platform bot | 63% | Not tested: no support for our token pattern without the vendor's professional services | Rejected on quality |
| (a) Agentforce | Not built: not licensed | — | Assessed on paper only |
| (d) Vendor SaaS | Not built | — | Dropped at the December review |

**Auditable 5-year TCO.** Assumptions: **45,000 assistant conversations a month** (all chats, not only the 24,000 simple contacts the business case deflects), 7,000 tokens per conversation on average, list prices of January 2027, partner for 9 months, two internal AI engineers at €95k each a year.

| Option | One-off | Run per year | 5-year TCO | Previous figure (21 Jan) |
|---|---|---|---|---|
| **(b1) Azure AI Foundry** | €320k | €279k | **€1.72m** | €1.31m |
| (b2) Copilot Studio | €210k | €262k | €1.52m | not assessed |
| (c) Contact-centre bot | €150k | €170k | €1.00m | €0.74m |
| (a) Agentforce | €280k | €340k | €1.98m | €1.58m |
| (d) Vendor SaaS | €450k | €330k | €2.10m | €1.62m |

The previous figures left out most of the two internal engineers and used too low a volume. Option (b2) Copilot Studio is now **€0.20m cheaper** than (b1) over 5 years. The project still recommends (b1): (b2) does not reach the 90% quality threshold, its customer-token workaround weakens ADR-0001, and evaluation as code is needed for B1 and B9. The Application architect has added this to ADR-0004.

## A8. Cost breakdown

| Component (run per year) | Cost |
|---|---|
| Azure OpenAI tokens (540,000 conversations, pay as you go) | €46k |
| Azure AI Search, S1, 2 replicas | €18k |
| Log Analytics and Application Insights | €11k |
| API Management (share of the shared instance) | €9k |
| Foundry compute and storage | €5k |
| Two internal AI engineers | €190k |
| **Total run** | **€279k** |

- **Unit cost:** €0.15 per conversation for the platform; **€0.52 per conversation all-in**, including staff. The earlier €0.22 is withdrawn.
- **Provisioned throughput: out** for Phase 1. Pay-as-you-go with token caps is cheaper at this volume; reconsider before the Black Friday load test (B8).
- Cost tags (`initiative=genai-assistant`, `phase=1`) applied to all resources; budget alerts at 80% and 100%.

**Effect on the business case.** At 20% deflection the payback is now **3.4 years**, above the 3-year limit. At 30% deflection it is 2.4 years. The full rebuilt business case is condition B5, due before go-live.

## A10. Technical exit plan

| Exit | Steps | Cost | Duration |
|---|---|---|---|
| Model swap within the EU | Change the model in the API Management AI gateway; run the B1 regression; adjust prompts | €15k | 2 weeks |
| Foundry orchestration to a portable runtime | Move flows to an open-source orchestration library on Azure Container Apps; tools and prompts are already code | €90k | 8–10 weeks |
| Index rebuild | Rebuild from SharePoint with the pipeline; tested once in test (3h 10m) | €5k | 1 day |
| Partner to Kestrel staff | Pairing from month 1; hand-over plan with checkpoints in month 4 and 7; partner exit at month 9 | in budget | 9 months |

**Status of the internal hires:** one AI engineer has accepted an offer (starts 1 March 2027); the second role is in recruitment. If it is not filled by 1 May, the partner is extended by 3 months (about €85k).

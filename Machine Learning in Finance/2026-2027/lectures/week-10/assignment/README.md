# Weekly assignment: explain two new loan files

These are new fictional records. Use the same scoring rule as [slide 6](../slides/slide_index.md). The manual-review cutoff is **7% or higher**. Review is a routing decision; it does not by itself approve or reject a loan.

| File | Balance on existing line | Existing credit limit | Past late | Net gain if repaid | Net loss if defaulted |
|---|---:|---:|---|---:|---:|
| N01 | €750 | €1,000 | Yes | €180 | €720 |
| N02 | €670 | €1,000 | No | €90 | €2,310 |

The one-profile reference is D01: 20% utilization and no past late payment. The four-profile reference is D01, D02, D03, D04 with utilization 20%, 45%, 65%, 70% and past late flags 0, 1, 0, 1, respectively. If a target input is not revealed, leave that input at its donor value. Score and average all donors for each condition.

1. Show utilization, the model inputs, and the original predicted PD for both files. For each file explain its PD against D01 and again against the four donors. Show the four intermediate scores or means, the two ordered increments, the average terms, and the final add-up check.
2. Use the 7% rule to report the initial route of each file. Calculate weighted repayment gain, weighted default loss, expected net and break-even PD for both. In one paragraph distinguish the two risk scores, the review rule, and which loan has more modeled expected net. State whose PD and terms each result uses.
3. For N01 only, test payments of €0, €50, €100, €150 and €200 from the existing line’s balance. Assume the historical flag, credit limit and offered terms stay fixed. Identify the first allowed payment, if any, that changes the route. Explain why this calculation is a model scenario and does not guarantee lending or a lower observed default rate.

Submit an explained notebook with visible outputs and a short review note. Give percentage contributions in percentage points and financial contributions in euros. This is the only unsolved exercise; the [classroom exercises and solutions](../reference/solved_exercises.md) use other loan files.

**Deadline:** one day before the next course meeting, unless announced otherwise. Follow the [course submission rules](../../../assignments/README.md). Keep the computations and charts visible in the submitted Colab notebook. Run the notebook from a clean runtime before sharing the link.

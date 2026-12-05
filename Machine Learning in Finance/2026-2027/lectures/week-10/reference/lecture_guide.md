# From a score to a lending decision

This is the browser companion to the [Week 10 slides](../slides/README.md). The case is fictional. “PD” means predicted probability of default. Use **percentage points (pp)** for a difference between two percentage scores.

## Start with the score and the rule

R04 has €700 drawn on a €1,000 line, so utilization is 70%. It has a past late payment. The classroom rule predicts 2% for low use/no late, 4% for high use/no late, 3% for low use/late, and 8% for high use/late. At least 60% counts as high use. The lender’s separate rule sends PDs of at least 7% to a reviewer. Therefore R04 goes to **manual review**, not directly to rejection.

## Explain the 8% relative to a reference

Start with D01, which has low utilization and no late flag and scores 2%. Reveal utilization first and the score goes 2% → 4% → 8%; reveal late first and it goes 2% → 3% → 8%. Utilization contributes 2 pp when first and 5 pp when second, so it gets their average, 3.5 pp. The same calculation gives past late 2.5 pp. These numbers account for the 6-point gap; neither is a causal estimate.

![R04’s score changes from 2% to 8% after the two contributions are added](../figures/core/01_r04_waterfall.png)

The balanced four-profile reference starts at 4.25%. It explains the same 8% with 2.125 pp for utilization and 1.625 pp for past late. In the [worked KernelSHAP and TreeSHAP examples](worked_explainers.md), match the references before comparing the two methods’ contributions.

## Ask a different question across loans

Permutation importance compares the model’s held-out loss before and after a feature is shuffled. Keep the model, other inputs, and outcome labels fixed. In the four-loan audit the baseline Brier loss is 0.212325. One specific swap changes it to 0.232325, a rise of 0.020000; averaging over all swaps is a different quantity. Neither loss difference is a percentage-point attribution to R04.

An individual response curve (ICE) instead scores a sequence of values for a particular feature while holding each borrower’s other inputs fixed. Average the individual curves to obtain partial dependence. Check whether the trial inputs are consistent with observed loan profiles. ALE restricts each bin’s comparisons to the borrowers observed in that bin, then accumulates and centers the changes.

![The two borrowers’ individual response curves jump by different amounts at 60% utilization; the partial dependence curve is their broader sample average](../figures/core/03_ice_pdp.png)

## Reconnect the score to euros

For the original R04 contract, a gain of €120 when repaid and a loss of €880 on default give **0.92 × €120 − 0.08 × €880 = €40** in expected net value. With the same risk and a loss of €1,680, expected net becomes **−€24**. The manual-review route can stay unchanged while expected value moves through zero.

The July replay uses the archived Week 9 probabilities on a separate simulated portfolio. Recompute the payoff branches before you rank the applications. A rank cutoff for 600 slots is a capacity comparison, not a financial break-even rule.

## Study and apply

1. Reproduce the main case in the [core notebook](../notebooks/lecture_10_credit_decision_explanations.ipynb).
2. Read the [five worked explainers](worked_explainers.md) and rerun their [Python notebook](../notebooks/lecture_10_five_python_explainers.ipynb).
3. Use the [solved exercises](solved_exercises.md) to check units and arithmetic. Then explain two new loan files in the [weekly assignment](../assignment/README.md).

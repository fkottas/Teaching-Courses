# Lecture 8 — Credit-risk case-study results

The primary comparison is mean **log loss**, measured on the same 25 outer splits for all ten pipelines. ROC-AUC, average precision and Brier score are available in the split-level file and are descriptive here.

| Material | What it contains |
|---|---|
| [Split scores](../results/Repeated_CV_Split_Scores.csv) | 250 rows: 25 splits × 10 candidates, with test event counts and all four metrics |
| [Pairwise tests](../results/Pairwise_Model_Comparisons.csv) | 45 contrasts, with signed log-loss differences, corrected uncertainty, Holm-adjusted p-values and simultaneous intervals |
| [Executed comparison notebook](../notebooks/lecture_08_repeated_cv_model_comparison.ipynb) | How the models, inner stack, splits and tests were fitted |
| [Worked derivations](mathematics.md#5-repeated-cv-and-statistical-comparison) | How to compute the correction, Holm adjustment and interval by hand |

`B_minus_A` means mean log loss of B minus mean log loss of A. Positive values favour A. The simultaneous intervals use a Bonferroni critical value with the same corrected repeated-CV standard error. Significance and practical importance are distinct.

Histogram Gradient Boosting had the lowest mean log loss (0.43748) and a statistically supported improvement over each of the nine comparators under the test used. The stack was second (0.44006). For this pair the gain was 0.00258 (Holm-adjusted p = 0.00044, simultaneous 95% interval [0.00071, 0.00445]). This supports a difference, but not a gain exceeding the illustrative practical margin of 0.002. The comparison between KNN and approximate RBF SVM was inconclusive.

These are approximate inferences for one historical credit-card snapshot. They do not establish future performance on another cohort or justify a lending decision rule.

[Back to Week 8](../README.md)

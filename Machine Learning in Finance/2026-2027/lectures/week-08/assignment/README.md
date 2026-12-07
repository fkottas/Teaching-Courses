# Week 08 assignment: a fair model comparison

Deadline: one day before the next course meeting, unless otherwise announced. See the [lecture index](../../README.md) for the meeting dates.

1. **Specify the comparison.** State a challenger, a comparator family, a primary probability metric, a reproducible repeated cross-validation protocol and a practical effect margin. Use matched outer partitions for all candidates. For tuning, use inner training-only folds.
2. **Fit and measure.** Report matched scores by repeat and fold. Check that the scaler, calibration and any stack do not use outer test labels. State the orientation of the effect so a reader can identify which model wins.
3. **Test and interpret.** Produce paired effects, a dependence-aware standard error or well-justified alternative, family-adjusted p-values and intervals. Mark significant, inconclusive and unsupported practical-superiority claims separately. Do not equate p > 0.05 with equivalence. If you reuse the teaching snapshot and its observed results, describe your analysis as exploratory.
4. **Submit a short decision memo.** In no more than 400 words, identify the stronger model where the evidence supports it, say what remains uncertain, and explain the additional data or design needed to generalise.

Submit an executed notebook, the memo, one legible comparison figure and brief reproducibility instructions. Assessment: split integrity (30%), reported computations and code (30%), uncertainty and interpretation (25%), and clarity and reproducibility (15%).

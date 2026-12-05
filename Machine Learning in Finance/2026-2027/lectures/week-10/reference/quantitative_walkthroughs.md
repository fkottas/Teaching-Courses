# Quantitative plots and how to read their numbers

Use the slide, answer its question in your own words, and only then consult the corresponding notebook cell. “PD” is probability of default. “pp” is percentage points of PD; “Brier” and “log loss” are predictive-loss units.

| Slides | Worked explanation | Notebook section |
|---|---|---|
| 30, 33 | Differences by loan sum to the aggregate. A default with probability 0.08 changed to 0.04 adds ln(2) log-loss units. | 15 |
| 36 | Model risk is 2% or 8% when its duplicate inputs agree. Flipping one input gives 5%. Flipping both retains their dependence but removes signal across rows. Conditioning on the unshuffled copy leaves no variation in this example. | 16 |
| 38–41 | From 8/100 at the fitted tree leaf to 8.00% PD. At the root, compare reductions of 0.0006125 and 0.0003125. The late feature gains 0.000025 and 0.000400 after applying child weights. Its normalized share is 40.96%. | 17–18 |
| 42–44 | Fitting without the high-use flag increases test Brier by 0.0003125. Reassigning the flag on the frozen tree gives a different result. A histogram across shuffles describes shuffle variability, not uncertainty over test cohorts. | 19 |
| 68–71 | With D01 as a reference, constrain the two KernelSHAP shares to total 6 pp; solve the quadratic in the first share. The count-based tree instead uses a 4.25% reference and gives 2.125 and 1.625 pp. Compare the references before comparing bars. | Five Explainers 01–02 |
| 72 | Mean absolute SHAP folds positive and negative values together. The average for utilization is 1.75 pp. No observed default labels are needed. | 22 |
| 74–76 | The surrogate gives more weight to points near 60%. Compare the line with the original tree at two unused probes. Then check an anchor rule using precision and coverage separately. | Five Explainers 03; original lab 21 |
| 77–78 | Probability attributions use changes in PD, but the SAGE-style attribution allocates reductions in Brier loss. Use one numerical gain with the feature first and the other with it second. | 22 |
| 80–81 | Score both edges of each observed bin for the loans in it. Accumulate and center by the counts. Only the middle bin crosses the threshold. | Five Explainers 04 |
| 83–84 | Compute a small ReLU network score. Each partial derivative is 0 for half the path and 6 for the other half. The area is 3 pp per input unit; each input changes by one unit. | Five Explainers 05 |

“Five Explainers” refers to [this dedicated Python notebook](../notebooks/lecture_10_five_python_explainers.ipynb). The [teaching guide](worked_explainers.md) shows the intermediate calculations in full.

## Where the numbers came from

The original policy score and review threshold are separate. The 400 training loans and 2,000 test loans in the model comparison are distinct constructed records. There are exactly 100 training and 500 test records in each cell of a two-feature grid. Within the four cells ordered low/no, low/late, high/no, high/late, training default counts are 2, 3, 4 and 8. The held-out counts are 11, 17, 21 and 40. The displayed frequencies are observed labels among these constructed records. This is a classroom calculation, not a population performance or significance claim.

For teaching comparisons the trained logistic model uses an additive log-odds form and negligible regularization. The decision tree uses Gini and depth two. The frozen policy simulation in the July slides uses archived model probabilities and original loan-specific contract terms. Neither training experiment changes those archived quantities.

Additional reading:

- [Scikit-learn: weighted impurity decrease](https://scikit-learn.org/stable/modules/generated/sklearn.tree.DecisionTreeClassifier.html)
- [Lundberg and Lee: kernel weights and endpoint constraints](https://proceedings.neurips.cc/paper_files/paper/2017/file/8a20a8621978632d76c43dfd28b67767-Paper.pdf)
- [Ribeiro et al.: precision and coverage in Anchors](https://doi.org/10.1609/aaai.v32i1.11491)
- [Sundararajan et al.: Integrated Gradients](https://proceedings.mlr.press/v70/sundararajan17a.html)

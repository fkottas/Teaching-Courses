# How the lecture uses the shared AI materials

Source slide numbers on the left refer to the files originally supplied. Numbers on the right refer to the revised 90-slide PowerPoint. The main R04 case, the two newly fitted teaching models, and their calculations were constructed for the class.

| Supplied source | What is retained | Current slides |
|---|---|---|
| Lecture 10 - Explainable AI for Credit Decisions.pptx, slides 5–7 | Move a column, re-score and compare per-loan loss. Recomputed with the explicit Brier baseline and a trained-model comparison. | 24–44 |
| Shared PowerPoint, slides 10–13 | Separate individual and average responses, centering, and the support check. New figures are calculated from the R04 scorer. | 45–51, 79–81 |
| Shared PowerPoint, slide 15 | The four raw margins −2.75, −2.45, −2.55, −2.15. Transform them and calculate each explanation in the same display units. | 63–65 |
| Lecture_10_Perplexity_Research.zip, briefs V04, V23 and V24 | Two paths, reference records, and how to average the revealed scores. | 11–22, 67, 69–70 |
| Perplexity worked mathematics | The original score 10 + 3x₁ + 2x₂, whose four values are 10, 13, 12, 15. Use it as the additive contrast to the R04 interaction. | 82 |
| Perplexity briefs V02, V03, V11, V15, V16, V18 and V22 | Grouped permutations, individual and mean curves, empirical support, fidelity testing, a feasibility grid, predictive-loss attribution, and local-bin accumulation. | 9–10, 34–36, 45–50, 74–81 |
| Perplexity briefs V12, V13, V25 and V26 | Two payoff branches, separate quota and value cutoffs, and a policy decision that uses the actual score. The July replay uses the archived course estimates, not the substitute values in the shared draft. | 52–59, 85–88 |

The shared brief noted that the original July terms were not independently verified in its own narrative. This package reads the archived course CSV directly, exposes the two payoff branches, and checks the 600-slot ranks. The ALE exercise uses unequal bin sizes and subtracts a row-weighted average. The briefs supplied conceptual examples, not redistributable third-party figures. Figures and diagrams were redrawn from the worked numbers. Cover art is an illustrative image preserved from the previous revision.

## Reading the methods in their primary sources

- [Lundberg and Lee (2017), SHAP and the weighted kernel](https://proceedings.neurips.cc/paper_files/paper/2017/hash/8a20a8621978632d76c43dfd28b67767-Abstract.html)
- [Lundberg et al. (2020), TreeSHAP and population summaries](https://doi.org/10.1038/s42256-019-0138-9)
- [Scikit-learn User Guide: permutation feature importance](https://scikit-learn.org/stable/modules/permutation_importance.html)
- [Scikit-learn: weighted impurity decrease](https://scikit-learn.org/stable/modules/generated/sklearn.tree.DecisionTreeClassifier.html)
- [Goldstein et al. (2015), individual conditional expectation](https://arxiv.org/abs/1309.6392)
- [Apley and Zhu (2020), accumulated local effects](https://arxiv.org/abs/1612.08468)
- [Ribeiro et al. (2016), LIME](https://doi.org/10.1145/2939672.2939778)
- [Ribeiro et al. (2018), Anchors](https://doi.org/10.1609/aaai.v32i1.11491)
- [Covert et al. (2020), SAGE](https://proceedings.neurips.cc/paper/2020/hash/c7bf0b7c1a86d5eb3be2c722cf2cf746-Abstract.html)
- [Sundararajan et al. (2017), integrated gradients](https://proceedings.mlr.press/v70/sundararajan17a.html)
- [Wachter et al., counterfactual explanations](https://arxiv.org/abs/1711.00399). This lecture uses the model-query idea and makes no legal claims.
- [Lecture 9 course material and synthetic data](https://github.com/fkottas/Teaching-Courses/tree/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-09)

# Week 06: Decision trees, ensembles and credit-risk metrics

Machine Learning in Finance · MPhil in Economics · National and Kapodistrian University of Athens · 2026–2027

**Teaching date:** Wednesday, 2 December 2026, 15:00–18:00 Athens time (Europe/Athens).

**Materials released:** 29 November 2026.

How does a tree decide which variable to use, where to split, and whether to stop? This week follows one historical credit-card case from that question to a review policy. The tree uses real default outcomes from the UCI *Default of Credit Card Clients* dataset.

| Material | What it covers |
|---|---|
| [Editable presentation](slides/Lecture_06_Decision_Trees_and_Credit_Risk_Metrics_2026-2027.pptx) | 90 slides from candidate if/else rules and node impurity to holdout metrics and ensembles |
| [Worked mathematics](reference/mathematics.md) | All candidate cuts, rejected splits, leaf PDs, WoE/IV and the calculation and use of each metric |
| [Executed notebook](notebooks/lecture_06_trees_and_credit_risk_metrics.ipynb) | Recreate the case and compare a single tree, bagging, random forest and gradient boosting |
| [Teaching CSV](data/uci_credit_card_week06.csv) and [data guide](data/README.md) | 30,000 historical accounts, variable definitions, split design and source licence |
| [Figures and references](reference/figures_and_sources.md) | Complete tree, ROC and precision–recall, calibration and validation |
| [Ensemble comparison](reference/ensemble_results.md) | The same test accounts, model metrics and validation-selected queues |
| [Weekly assignment](assignment/README.md) | The only unsolved exercise |

## Student route

1. Read the candidate split example. Confirm which rule wins at the root and why the two children do not necessarily use the same variable.
2. Use the fit leaf rates to score new accounts. Compare the same delay bins using WoE and IV.
3. Freeze a review threshold on validation. On the test set, distinguish operating metrics, ranking metrics and probability checks.
4. Run the notebook and explain why the ensembles’ improved AUC does not necessarily change the review queue.

**Colab:** Download the notebook and CSV, choose **File → Upload notebook**, and upload the CSV in the Files sidebar. **Local Jupyter:** Keep the directory structure and install the versions in [requirements.txt](requirements.txt) before running the notebook. No API key is required.

This is a historical same-snapshot holdout. No contemporary lending recommendation or out-of-time performance claim is made.

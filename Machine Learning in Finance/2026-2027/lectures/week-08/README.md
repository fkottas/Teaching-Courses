# Week 8 — Alternative models, stacking and statistical comparison

**Status:** Planned · **Teaching date:** TBA by the official programme timetable

**Alternative supervised models.** Study logistic additive splines, k-nearest neighbours, kernel support vector machines and Naive Bayes. Explain scaling, model assumptions, probability calibration and compute constraints. Use frozen tree-ensemble predictions only as benchmarks; boosting mechanics belong to Week 7.

**Stacking.** Compare the single model selected by a predeclared development criterion, an equal-weight probability blend and a logistic stack. Train the meta-model only on out-of-fold base predictions. Fit preprocessing and, when needed, tune base settings inside each outer training fold. With forward splits, initial warm-up rows do not supply honest level-two features. Freeze the entire procedure and score the same test rows for each contender. Use a fresh evaluation sample for a confirmatory claim if the earlier results influenced model design.

**Statistical comparison.** Report ROC-AUC, average precision, log loss and Brier score. Pair predictions on the same accounts or forecast dates. Estimate effect sizes and confidence intervals using paired resampling, clustered by entity or blocked in time where dependence warrants it. Use paired DeLong for correlated ROC-AUCs on independent observations; use exact McNemar for discordant classifications under prespecified rules. For time-indexed forecasts, use a suitable Diebold–Mariano test with a dependence-aware variance estimate or a block bootstrap for the loss difference. Declare a primary comparison, adjust a family of tests (e.g. Holm), and explain why a small p-value need not imply a useful gain.

**Student output.** A reproducible out-of-fold prediction matrix, a single/blend/stack comparison and a short conclusion stating the size, uncertainty and practical relevance of the difference. Do not treat overlapping cross-validation folds as independent test observations.

[Lecture index](../README.md) · [Detailed course roadmap](../../syllabus/remaining_lecture_plan.md)

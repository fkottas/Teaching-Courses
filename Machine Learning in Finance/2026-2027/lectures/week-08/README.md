# Week 8 — Boosting techniques and alternative supervised models

**Status:** Planned · **Teaching date:** TBA by the official programme timetable

**Theory.** Compare AdaBoost's observation reweighting with stagewise gradient boosting's loss corrections. Work through an additive update, binary log loss, shrinkage, tree depth, row and column subsampling, early stopping, class weights and histogram-based splits. Compare the core boosted-tree families: scikit-learn gradient boosting and histogram gradient boosting, XGBoost, LightGBM, and CatBoost. Discuss stochastic boosting and DART as extensions. Treat distributional boosting as optional if time allows.

**Alternatives.** Compare regularised logistic regression as the interpretable baseline and cover when an additive model, support vector machine, k-nearest neighbours or Naive Bayes is an appropriate alternative. Discuss scaling, probability outputs, correlated inputs and data volume. The lab fits the baselines and principal boosters, then studies selected alternatives in more detail rather than treating every possible configuration as a new benchmark.

**Lab and application.** Train models for a credit-default or fraud-risk task on the Week 7 protocol. Tune on development folds only. Keep a common target, feature view and compute budget where feasible. Record time and memory as well as discrimination and probability accuracy; use validation curves to explain early stopping.

**Student output.** A reproducible results table with models, hyperparameters and validation results, plus out-of-fold predictions usable for Week 9 stacking.

[Lecture index](../README.md) · [Detailed course roadmap](../../syllabus/remaining_lecture_plan.md)

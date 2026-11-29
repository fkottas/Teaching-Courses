# Remaining lectures: Machine Learning in Finance, 2026–2027

The course stays focused on **supervised prediction**. Week 6 develops a credit decision tree and distinguishes fit statistics from held-out performance. Week 7 tests how tree models generalise. Weeks 8–13 expand the models, compare them under the same rules, explain their predictions, and complete the capstone. Dates remain subject to the official timetable. The topics, labs and assignments below describe planned material; only weeks marked **Published** in the [lecture index](../lectures/README.md) have a released package.

## Week 7 — Decision trees, random forests and validation

**Theory.** Build on the Week 6 tree rather than repeating its hand calculations. Cover cost-complexity pruning, bagging versus a random forest, feature subsampling, out-of-bag estimates, bias–variance and hyperparameter search. Compare random validation within a snapshot against a forward or grouped split when the data have a time or entity structure. An out-of-bag result is not evidence of performance on a later cohort.

**Lab and application.** Benchmark a pruned tree, random forest and logistic scorecard. Fit preprocessing inside validation folds, reserve a final holdout, and compare an in-sample model with the cross-validated version. Show why a future observation, a duplicate customer across folds, or a completed outcome window can invalidate a reported estimate.

**Student output.** A baseline comparison, a split diagram and a reproducible tuning record. Reuse the same validation design for Weeks 8–9 where the data allow it.

## Week 8 — Boosting techniques and alternative supervised models

**Theory.** Compare AdaBoost's observation reweighting with stagewise gradient boosting's loss corrections. Work through an additive update, binary log loss, shrinkage, tree depth, row and column subsampling, early stopping, class weights and histogram-based splits. Compare the core boosted-tree families: scikit-learn gradient boosting and histogram gradient boosting, XGBoost, LightGBM, and CatBoost. Discuss stochastic boosting and DART as extensions. Treat distributional boosting as optional if time allows.

**Alternatives.** Compare regularised logistic regression as the interpretable baseline and cover when an additive model, support vector machine, k-nearest neighbours or Naive Bayes is an appropriate alternative. Discuss scaling, probability outputs, correlated inputs and data volume. The lab fits the baselines and principal boosters, then studies selected alternatives in more detail rather than treating every possible configuration as a new benchmark.

**Lab and application.** Train models for a credit-default or fraud-risk task on the Week 7 protocol. Tune on development folds only. Keep a common target, feature view and compute budget where feasible. Record time and memory as well as discrimination and probability accuracy; use validation curves to explain early stopping.

**Student output.** A reproducible results table with models, hyperparameters and validation results, plus out-of-fold predictions usable for Week 9 stacking.

## Week 9 — PSI, financial evaluation and model stacking

**Stability.** Use a fixed reference cohort, fixed training bins and a documented treatment of empty, missing or unseen categories. Compute Population Stability Index for model scores and inputs, then diagnose which groups moved. Compare score drift with realised default rates once the outcome window has matured. Separate changes in inputs, base rates and conditional performance. A PSI alert identifies a distribution shift to investigate; it does not prove the model has failed.

**Comparisons.** Compare ROC-AUC and discrimination Gini, average precision, KS, Brier score and log loss on matched accounts or dates. Show calibration by score band, capture and precision at the operating cutoff, review or approval rate and an agreed financial loss or net-value measure. In the credit case, declare the cost, exposure, LGD and capacity assumptions. For a trading application, compare realised return and turnover net of costs, drawdown and risk-adjusted return on a common backtest window. Keep uncertainty visible, for example with paired resampling that respects cohorts or time blocks.

**Stacking.** Compare a single model, a simple blend and a stack. Generate each base model's out-of-fold predictions under the same fold structure, fit the meta-model only to those predictions, and freeze the workflow before the final holdout. Use forward folds for time-dependent data and avoid reusing test labels to select weights or thresholds.

**Lab and student output.** A monthly stability chart, a matched model scoreboard and an ablation showing whether the stack adds value over the best single model or blend. Give a decision recommendation supported by the declared finance metric.

## Week 10 — Explainable AI and model explanations

**Theory.** Distinguish global model behaviour, local prediction attribution and causal claims. Use coefficients or score points for transparent baselines; use held-out permutation importance, PDP/ICE or ALE, and SHAP for nonlinear models. Explain the effect of correlated inputs, background samples, output scale and unsupported feature combinations. An attribution explains the fitted model under the stated assumptions and does not establish why an outcome happened.

**Lab and application.** Explain a tree ensemble and a simple benchmark at portfolio and account level. Calculate contributions for two credit clients, check that the contributions reconstruct the stated model output, and compare global ranks across folds or cohorts. Investigate a disagreement between SHAP and permutation importance and one feasible counterfactual.

**Student output.** An account-level explanation sheet, a portfolio-level evidence plot and a short note on stability, limitations and the intended audience.

## Week 11 — Calibration, decision policies and model risk

**Purpose.** Distinguish a model that ranks well in Week 9 from a probability estimate that can support an actual policy. Put the explanations from Week 10 into an independent validation record.

**Theory.** Compare reliability diagrams, calibration intercept and slope, logistic (Platt-style) recalibration and isotonic calibration. Separate the model fit, the calibration sample or folds, the policy choice and final test. Discuss how review capacity, asymmetric losses and incorrect PDs change a decision threshold. Test sensitivity to prevalence, exposure and loss assumptions and account for incomplete outcomes or selective observation.

**Lab and application.** Calibrate a chosen credit model, lock a cost-sensitive review rule on development data and assess it once on a held-out sample. Document stability by vintage or subgroup, uncertainty and small sample limitations, challenger-model results, monitoring triggers, ownership and a response to an important breach. Compare unchanged thresholds with a recalibration scenario; do not present an automatic retraining rule as a governance decision.

**Student output.** A reproducible calibration and threshold analysis and a short independent-validation memo or model card stating intended use, controls and approval questions.

## Week 12 — Neural networks and architecture families

**Theory.** Develop the multilayer perceptron (MLP) through a small forward pass, loss, backpropagation and an optimisation update. Cover weight decay, dropout, batch size, early stopping and calibration. Explain when supervised CNNs or temporal convolutions, RNN/GRU/LSTM networks and attention or Transformers make sense for ordered financial histories. Compare tabular embeddings, one-dimensional sequences and their data requirements.

**Lab and application.** Fit an MLP on tabular credit or fraud features. Use a small sequence model for a separate time-ordered financial example when the available data support it. Compare on the same folds and metrics as the strongest non-neural baseline. Use only features available at prediction time, respect label availability, and report seed and training-budget sensitivity.

**Student output.** An executed notebook, learning curves and a comparison of predictive performance, calibration, financial results and training cost. Explain when the simpler model should be preferred.

## Week 13 — Capstone project presentations

**Session.** Students present and defend a supervised-learning project. The [capstone guide](../project/README.md) identifies the credit-risk, fraud-risk, stock-prediction and supervised portfolio routes. Teams may consist of one or two students.

**Evidence for a 10-minute presentation.** Define the decision, target, horizon and data source. Show the baseline and a stronger model, the held-out design, comparable ML and financial metrics, the practical implication, and one substantive risk or limitation. Explain or calibrate predictions when the application calls for it. Allow time for questions about leakage, generalisation and reproducibility.

**Deliverables.** An executable notebook or Python project, technical report, documented data source and variables, supporting code and the presentation. The existing course assessment weights and submission rules remain unchanged.

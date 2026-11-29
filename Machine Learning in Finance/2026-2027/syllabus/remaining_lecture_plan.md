# Remaining lectures: Machine Learning in Finance, 2026–2027

The course stays focused on **supervised prediction**. Week 7 covers forests and boosting. Week 8 tests whether alternative models or a stack improve predictions. Week 9 asks whether scores remain stable and whether improvements matter financially. Dates remain subject to the official timetable. Only weeks marked **Published** in the [lecture index](../lectures/README.md) have a released package.

## Week 7 — Random forests and boosting

**Theory.** Compare a pruned decision tree with bootstrap averaging and feature subsampling in a random forest. Derive out-of-bag prediction and show why it does not test a later cohort. Develop AdaBoost reweighting, stagewise gradient boosting, binary log loss, shrinkage and early stopping. Compare histogram boosting, XGBoost, LightGBM and CatBoost. Introduce stochastic boosting, DART and alternative objectives as extensions.

**Lab and application.** Use the same historical credit-card accounts for the logistic baseline, a pruned tree, random forest and the main boosted-tree families. Derive Newton leaf weights and split gains by hand, then inspect training and validation loss. Distinguish a static stratified holdout from grouped or forward validation when the required identifiers and dates exist.

**Student output.** An executed lab, an explanation of one score through successive rounds and a table of matched holdout results. These are descriptive results for the illustrated settings; they do not establish statistical superiority.

## Week 8 — Alternative models, stacking and statistical comparison

**Alternative supervised models.** Study logistic additive splines, k-nearest neighbours, kernel support vector machines and Naive Bayes. Explain scaling, model assumptions, probability calibration and compute constraints. Use frozen tree-ensemble predictions only as benchmarks; boosting mechanics belong to Week 7.

**Stacking.** Compare the single model selected by a predeclared development criterion, an equal-weight probability blend and a logistic stack. Train the meta-model only on out-of-fold base predictions. Fit preprocessing and, when needed, tune base settings inside each outer training fold. With forward splits, initial warm-up rows do not supply honest level-two features. Freeze the entire procedure and score the same test rows for each contender. Use a fresh evaluation sample for a confirmatory claim if the earlier results influenced model design.

**Statistical comparison.** Report ROC-AUC, average precision, log loss and Brier score. Pair predictions on the same accounts or forecast dates. Estimate effect sizes and confidence intervals using paired resampling, clustered by entity or blocked in time where dependence warrants it. Use paired DeLong for correlated ROC-AUCs on independent observations; use exact McNemar for discordant classifications under prespecified rules. For time-indexed forecasts, use a suitable Diebold–Mariano test with a dependence-aware variance estimate or a block bootstrap for the loss difference. Declare a primary comparison, adjust a family of tests (e.g. Holm), and explain why a small p-value need not imply a useful gain.

**Student output.** A reproducible out-of-fold prediction matrix, a single/blend/stack comparison and a short conclusion stating the size, uncertainty and practical relevance of the difference. Do not treat overlapping cross-validation folds as independent test observations.

## Week 9 — PSI, stability and financial performance

**Stability.** Keep fixed reference bins and count definitions. Calculate PSI for scores and input bins or categories, report each bin's contribution and show monthly movements. Use a separate monthly series of observed default rates with account counts and mature outcome windows. Distinguish input drift, a change in the event rate and a change in the feature–outcome relationship.

**Financial performance.** Evaluate frozen scores at common review capacity or approval rates. Compare captured defaults, exposure-weighted loss, assumed LGD and intervention or review costs. For an investment case, compare net return, turnover, drawdown and risk-adjusted return on matched dates with common timing and cost assumptions. Diagnostic ML metrics may explain a financial result by cohort; formal model-superiority tests and stacking belong to Week 8.

**Lab and student output.** A monthly stability dashboard, a matched cost or net-value comparison, and a discussion of what an alert or apparent economic gain does and does not justify.

## Week 10 — Explainable AI and model explanations

**Theory.** Distinguish global model behaviour, local prediction attribution and causal claims. Use coefficients or score points for transparent baselines; use held-out permutation importance, PDP/ICE or ALE, and SHAP for nonlinear models. Explain the effect of correlated inputs, background samples, output scale and unsupported feature combinations. An attribution explains the fitted model under the stated assumptions and does not establish why an outcome happened.

**Lab and application.** Explain a tree ensemble and a simple benchmark at portfolio and account level. Calculate contributions for two credit clients, check that the contributions reconstruct the stated model output, and compare global ranks across folds or cohorts. Investigate a disagreement between SHAP and permutation importance and one feasible counterfactual.

**Student output.** An account-level explanation sheet, a portfolio-level evidence plot and a short note on stability, limitations and the intended audience.

## Week 11 — Calibration, decision policies and model risk

**Purpose.** Distinguish a model that ranks well in Week 8 and shows financial promise in Week 9 from a probability estimate that can support an actual policy. Put the explanations from Week 10 into an independent validation record.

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

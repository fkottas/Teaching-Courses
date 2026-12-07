# Remaining lectures: Machine Learning in Finance, 2026–2027

The course stays focused on **supervised prediction**. Week 7 develops the technical mechanics of boosting. Week 8 tests whether alternative models or a stack improve predictions. Week 9 asks whether scores remain stable and whether improvements matter financially. For confirmed dates, see the lecture index. Only weeks marked **Published** in the [lecture index](../lectures/README.md) have a released package.

## Week 7 — Boosting: split gain, leaf updates and regularisation

**Teaching date:** Monday, 7 December 2026, 15:00–18:00 Athens time (Europe/Athens).

**Theory.** Calculate both AdaBoost weight updates, compare competing residual trees, and derive the regularised Newton leaf weight and split gain. Work through missing-value routing, histogram cuts, LightGBM best-first growth and CatBoost ordered statistics. Random forests are a benchmark only.

**Lab and application.** Verify the first XGBoost split and loan-level score against the fit-account counts. Compare learning rates under a common training budget and explain early stopping, with a single historical credit snapshot and a matched holdout.

**Student output.** An executed lab, a trace of the branch and arithmetic behind one prediction, and a descriptive comparison on common accounts. Formal paired comparison belongs to Week 8.

## Week 8 — Alternative models, stacking and statistical comparison

**Teaching date:** Wednesday, 9 December 2026, 15:00–18:00 Athens time.

**Alternative supervised models.** Study logistic additive splines, k-nearest neighbours, kernel support vector machines and Naive Bayes. Explain scaling, model assumptions, probability calibration and compute constraints. Use frozen tree-ensemble predictions only as benchmarks; boosting mechanics belong to Week 7.

**Stacking.** Compare the single model selected by a predeclared development criterion, an equal-weight probability blend and a logistic stack. Train the meta-model only on out-of-fold base predictions. Fit preprocessing and, when needed, tune base settings inside each outer training fold. With forward splits, initial warm-up rows do not supply honest level-two features. Freeze the entire procedure and score the same test rows for each contender. Use a fresh evaluation sample for a confirmatory claim if the earlier results influenced model design.

**Statistical comparison.** Report ROC-AUC, average precision, log loss and Brier score. Pair predictions on the same accounts or forecast dates. Estimate effect sizes and confidence intervals using paired resampling, clustered by entity or blocked in time where dependence warrants it. Use paired DeLong for correlated ROC-AUCs on independent observations; use exact McNemar for discordant classifications under prespecified rules. For time-indexed forecasts, use a suitable Diebold–Mariano test with a dependence-aware variance estimate or a block bootstrap for the loss difference. Declare a primary comparison, adjust a family of tests (e.g. Holm), and explain why a small p-value need not imply a useful gain.

**Student output.** A reproducible out-of-fold prediction matrix, a single/blend/stack comparison and a short conclusion stating the size, uncertainty and practical relevance of the difference. Do not treat overlapping cross-validation folds as independent test observations.

## Week 9 — PSI, stability and financial performance

**Teaching date:** Monday, 14 December 2026, 15:00–18:00 Athens time.

**Stability.** Keep fixed reference bins and count definitions. Calculate PSI for scores and input bins or categories, report each bin's contribution and show monthly movements. Use a separate monthly series of observed default rates with account counts and mature outcome windows. Distinguish input drift, a change in the event rate and a change in the feature–outcome relationship.

**Financial performance.** Evaluate frozen scores at common review capacity or approval rates. Compare captured defaults, exposure-weighted loss, assumed LGD and intervention or review costs. For an investment case, compare net return, turnover, drawdown and risk-adjusted return on matched dates with common timing and cost assumptions. Diagnostic ML metrics may explain a financial result by cohort; formal model-superiority tests and stacking belong to Week 8.

**Lab and student output.** A monthly stability dashboard, a matched cost or net-value comparison, and a discussion of what an alert or apparent economic gain does and does not justify.

## Week 10 — Explainable AI for credit decisions

**Teaching date:** Tuesday, 15 December 2026, 15:00–18:00 Athens time. Open the published [Week 10 materials](../lectures/week-10/README.md) for slides, labs, figures and the unsolved assignment.

**Theory.** Separate the predicted default probability from policy routing and expected financial value. Distinguish model reliance on a holdout, individual response curves, and contributions to one prediction. Check the reference population, output scale and dependence before interpreting feature importance or credit explanations.

**Lab and application.** Trace one loan through a transparent rule and a fitted depth-two tree. Use KernelSHAP, TreeSHAP, weighted LIME, ALE and Integrated Gradients in a second Python notebook. The July replay uses the archived Week 9 probabilities without refitting. None of the explanations identifies a causal effect.

**Student output.** A reproducible notebook explaining two new fictional loan files, reconciling contributions against two references, and separating manual-review routing from expected net value.

## Week 11 — Credit Model Validation and Monitoring

**Teaching date:** Wednesday, 16 December 2026, 15:00–18:00 Athens time. Open [Week 11](../lectures/week-11/README.md) for slides, executed lab, worked mathematics and assignment, published on 6 December 2026.

**Theory.** Reproduce a live decision, identify which 12-month outcomes are observable, and check the same loans with original and recalibrated probabilities. Distinguish a risk limit from financial break-even and the forecast comparison from a change in policy.

**Lab and application.** Fit a calibration map on April–May, choose on June and test on July. Replay a fixed cap under both probability scales. Stress the same book and interpret subgroup uncertainty before recommending a repair or further validation.

**Student output.** An executed notebook and a one-page independent review with a recommendation, limitation and next test.

## Week 12 — Neural Networks for Financial Prediction

**Teaching date:** Wednesday, 23 December 2026, 15:00–18:00 Athens time. Open [Week 12](../lectures/week-12/README.md) for the slides, executed notebook, worked mathematics and assignment, published on 7 December 2026.

**Theory and lab.** Score one borrower, measure how loss changes with a bias, and trace the chain rule through a 2–2–1 network. Reproduce all nine parameter gradients and one simultaneous update in NumPy and PyTorch. Then extend the same logic to mini-batches and validation checkpoints.

**Optional extension.** Read CNN, RNN, GRU, LSTM and attention diagrams, then compare snapshot and history models on the same synthetic test loans and at fixed lending capacity. The unsolved assignment uses a different borrower to check the full training calculation.

## Week 13 — Capstone project presentations

**In person:** Wednesday, 3 February 2027, 15:00–18:00 Athens time. See the [presentation program](../lectures/week-13/README.md). The room and team order will be announced separately.

**Session.** Students present and defend a supervised-learning project. The [capstone guide](../project/README.md) identifies the credit-risk, fraud-risk, stock-prediction and supervised portfolio routes. Teams may consist of one or two students.

**Presentation and code Q&A.** Up to five projects present. Each has 15–30 minutes for the presentation and 15–30 minutes for questions about its code. Define the decision, target, horizon and data source. Show the baseline and a stronger model, the held-out design, comparable ML and financial metrics, the practical implication, and one substantive limitation. Be ready to use the notebook or scripts to defend the split, reproduce the key results and explain the financial calculations.

**Deliverables.** An executable notebook or Python project, technical report, documented data source and variables, supporting code and the presentation. The existing course assessment weights and submission rules remain unchanged.

## Final examination

**Wednesday, 10 February 2027.** 25 multiple-choice questions, 1 hour 15 minutes. Bring a calculator. See the [exam details](../README.md#final-examination) for the start time and venue once announced.

# Week 9 — PSI, financial evaluation and model stacking

**Status:** Planned · **Teaching date:** TBA by the official programme timetable

**Stability.** Use a fixed reference cohort, fixed training bins and a documented treatment of empty, missing or unseen categories. Compute Population Stability Index for model scores and inputs, then diagnose which groups moved. Compare score drift with realised default rates once the outcome window has matured. Separate changes in inputs, base rates and conditional performance. A PSI alert identifies a distribution shift to investigate; it does not prove the model has failed.

**Comparisons.** Compare ROC-AUC and discrimination Gini, average precision, KS, Brier score and log loss on matched accounts or dates. Show calibration by score band, capture and precision at the operating cutoff, review or approval rate and an agreed financial loss or net-value measure. In the credit case, declare the cost, exposure, LGD and capacity assumptions. For a trading application, compare realised return and turnover net of costs, drawdown and risk-adjusted return on a common backtest window. Keep uncertainty visible, for example with paired resampling that respects cohorts or time blocks.

**Stacking.** Compare a single model, a simple blend and a stack. Generate each base model's out-of-fold predictions under the same fold structure, fit the meta-model only to those predictions, and freeze the workflow before the final holdout. Use forward folds for time-dependent data and avoid reusing test labels to select weights or thresholds.

**Lab and student output.** A monthly stability chart, a matched model scoreboard and an ablation showing whether the stack adds value over the best single model or blend. Give a decision recommendation supported by the declared finance metric.

[Lecture index](../README.md) · [Detailed course roadmap](../../syllabus/remaining_lecture_plan.md)

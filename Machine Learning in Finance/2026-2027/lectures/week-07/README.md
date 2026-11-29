# Week 7 — Decision trees, random forests and validation

**Status:** Planned · **Teaching date:** TBA by the official programme timetable

**Theory.** Build on the Week 6 tree rather than repeating its hand calculations. Cover cost-complexity pruning, bagging versus a random forest, feature subsampling, out-of-bag estimates, bias–variance and hyperparameter search. Compare random validation within a snapshot against a forward or grouped split when the data have a time or entity structure. An out-of-bag result is not evidence of performance on a later cohort.

**Lab and application.** Benchmark a pruned tree, random forest and logistic scorecard. Fit preprocessing inside validation folds, reserve a final holdout, and compare an in-sample model with the cross-validated version. Show why a future observation, a duplicate customer across folds, or a completed outcome window can invalidate a reported estimate.

**Student output.** A baseline comparison, a split diagram and a reproducible tuning record. Reuse the same validation design for Weeks 8–9 where the data allow it.

[Lecture index](../README.md) · [Detailed course roadmap](../../syllabus/remaining_lecture_plan.md)

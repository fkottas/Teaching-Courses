# Week 11 — Calibration, decision policies and model risk

**Status:** Planned · **Teaching date:** TBA by the official programme timetable

**Purpose.** Distinguish a model that ranks well in Week 9 from a probability estimate that can support an actual policy. Put the explanations from Week 10 into an independent validation record.

**Theory.** Compare reliability diagrams, calibration intercept and slope, logistic (Platt-style) recalibration and isotonic calibration. Separate the model fit, the calibration sample or folds, the policy choice and final test. Discuss how review capacity, asymmetric losses and incorrect PDs change a decision threshold. Test sensitivity to prevalence, exposure and loss assumptions and account for incomplete outcomes or selective observation.

**Lab and application.** Calibrate a chosen credit model, lock a cost-sensitive review rule on development data and assess it once on a held-out sample. Document stability by vintage or subgroup, uncertainty and small sample limitations, challenger-model results, monitoring triggers, ownership and a response to an important breach. Compare unchanged thresholds with a recalibration scenario; do not present an automatic retraining rule as a governance decision.

**Student output.** A reproducible calibration and threshold analysis and a short independent-validation memo or model card stating intended use, controls and approval questions.

[Lecture index](../README.md) · [Detailed course roadmap](../../syllabus/remaining_lecture_plan.md)

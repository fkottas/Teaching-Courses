# Week 10 data

The lecture uses three small teaching tables and one separately published portfolio snapshot. All records are fictional or simulated. The notebooks build the teaching cases directly; these CSVs make the exact inputs easy to inspect.

| Data | Rows | Use |
|---|---:|---|
| [teaching_loans.csv](teaching_loans.csv) | 4 | Explain R04 and audit feature importance using four funded classroom loans with outcomes. |
| [reference_profiles.csv](reference_profiles.csv) | 4 | Supply hidden-input values for Shapley calculations. These are reference profiles, not outcome-labeled audit records. |
| [tree_profile_counts.csv](tree_profile_counts.csv) | 4 | Recreate the 400 training loans and 2,000 distinct test loans for the two-feature tree and logit comparison. |
| [Week 9 synthetic portfolio](../../week-09/data/synthetic_monthly_credit.csv.gz) | 36,000 | Replay the frozen recalibrated scores and contract economics for the 1,000 applications from July 2024. The archive is stored once in Week 9. |

## Teaching data dictionary

| Variable | Definition |
|---|---|
| loan, donor | Fictional row identifier. Loan IDs begin with R; donor IDs begin with D. The two tables are not interchangeable. |
| utilization | Drawn balance divided by limit on the existing credit line, as a fraction. The teaching score treats 0.60 and above as high utilization. |
| high_use | Binary utilization flag: 1 if utilization is at least 0.60, otherwise 0. |
| past_late | 1 if the applicant has a prior late payment, otherwise 0. This is measured at application. |
| default_12m | 1 if the funded teaching loan subsequently defaulted in 12 months, otherwise 0. This label is for loss evaluation, not scoring. |
| train_loans, train_defaults | Number of constructed training loans and defaults with that feature profile. |
| test_loans, test_defaults | Number of separately constructed held-out loans and defaults with that profile. Counts are not empirical estimates. |

## Archived July replay

This is the separate Week 9 simulation with a **three-month** outcome horizon. The data are generated with seed 907 and follow 1,000 synthetic applications per month from January 2022 to December 2024. The loan-level identifiers are synthetic. The [Week 9 dictionary](../../week-09/data/README.md) defines every field.

For the Week 10 replay, use **origin** (month), **application** (identifier and tie-break), **p_recal** (frozen recalibrated PD as a fraction), **gain_if_paid_eur** (net repayment gain in euros), and **loss_if_default_eur** (positive net default loss in euros). The lab ranks expected net from largest to smallest, breaking ties by application ID. Use the actual snapshot, not values rounded off a slide.

[Download the exact snapshot for the notebook](https://raw.githubusercontent.com/fkottas/Teaching-Courses/96dab6ffe04f7bb0b2a275c272f889a989ab5e3e/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-09/data/synthetic_monthly_credit.csv.gz). SHA-256: **191125438156605dd0c6095f523f462fb87a29bda2a2b1cdba28e1156d912924**. The [core lab](../notebooks/lecture_10_credit_decision_explanations.ipynb) checks this value before reading the archive.

[Back to Week 10](../README.md)

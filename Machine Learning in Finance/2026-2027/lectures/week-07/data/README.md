# Dataset and variable dictionary

**Citation:** I-Cheng Yeh (2009), *Default of Credit Card Clients* [Dataset], UCI Machine Learning Repository. [DOI: 10.24432/C55S3H](https://doi.org/10.24432/C55S3H). The source data are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

This package reuses the [course's Week 6 teaching extract](https://github.com/fkottas/Teaching-Courses/tree/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-06/data). It selects five source columns and renames them. It preserves all 30,000 rows and their source order. The model uses only the numeric fields described below. The label is as recorded; the extract does not verify a separate contractual, regulatory or accounting definition of default.

| Source field | Teaching field | Definition | Role |
|---|---|---|---|
| ID | `record_id` | Unique course record identifier; not a timestamp | Split integrity and deterministic ties only |
| X1 / LIMIT_BAL | `limit_ntd` | Granted credit amount in New Taiwan dollars | Predictor |
| X6 / PAY_0 | `sep_status` | Repayment status in September 2005. Positive values encode delay in months; retain nonpositive source codes as observed | Predictor |
| X12 / BILL_AMT1 | `sep_bill_ntd` | Billed amount in September 2005, in New Taiwan dollars | Predictor |
| default payment next month | `default_next_month` | 1 for next-month default; 0 otherwise | Outcome |
| Derived | `bill_to_limit` | September bill divided by credit limit; not capped and may fall outside 0–1 | Predictor computed in notebook |

The original study is from Taiwan and includes payment records through September 2005. The extract is a single scoring snapshot. Use disjoint account splits for the teaching lab. To test future performance, obtain multiple reliable scoring dates, horizon definitions and label-availability times from a time-indexed source. Do not use this dataset to infer today’s default rates, eligibility or sensitivity to protected characteristics.

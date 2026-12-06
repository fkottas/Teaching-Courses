# Data and observation policy

The observed-only extract preserves the supplied Gemini **synthetic_credit_monitoring.csv** fields and observations from a simulation with seed **202611**. It contains 16,000 applications, 1,000 per month from January 2025 to April 2026. **approved** proxies booking. The portfolio is fictional.

| Field | Definition and units |
|---|---|
| app_id | Unique synthetic application identifier; ties use ascending ID. |
| orig_month | Application vintage (YYYY-MM). |
| channel, region | Synthetic channel and geography. |
| dti, util | Debt-to-income and revolving utilization, decimal fractions. |
| bureau_z | Standardized bureau score, higher means lower modeled risk. |
| inq_6m | Hard-credit inquiries during the last six months, count. |
| emp_yrs | Employment tenure, years. |
| logit_v21 | Frozen raw logistic score including coefficient and intercept effects. |
| pd_v21 | Frozen 12-month PD, fraction. |
| ev_eur | Contract-specific expected net using the uniform classroom contract, euros. |
| approved | Historical booking proxy: 1 for selected by Policy v1.4, 0 otherwise. |
| mob_asof_2026_04, mob_asof_2026_07 | Months on book at 30 April / 31 July 2026. |
| mature_12m_jul26 | 1 if at least 12 months elapsed by the July snapshot. This flag alone does not make an outcome observable. |
| default_12m_obs | Binary 12-month outcome for historical bookings with sufficient time, blank otherwise. |
| dpd30_mob3_obs | 30+ days past due at month 3 on booked loans with the early window observed. The lab enforces the April cutoff. |

The implementation audit CSV holds separate unit-test fixtures. Its ID, production and validation PDs, decisions, difference in basis points, and diagnosis describe only those fixtures; do not join them to estimate the portfolio incident rate.

## Cohorts and constants

The frozen score has intercept −3.10 and coefficients 2.40 (DTI), 1.35 (utilization), −0.95 (bureau z), 0.22 (inquiries), and −0.06 (employment). Apply the sigmoid to log odds. The classroom baseline contract has a repayment gain of €1,140, exposure of €12,000 and LGD of 45%, so default loss is €5,400. The archived policy keeps PDs at or below 12%, ranks by expected net with deterministic ties, and takes at most 600 per vintage.

Stage 1 DTI PSI compares each vintage to the pooled applicants of January–October 2025. Fixed bins are [0,.20,.30,.40,.50,.60,1]. For each bin and both distributions add 0.5 to the counts and re-normalize. The original packets use a different numerical PSI reference, so do not substitute the packet's monthly summary.

Stage 2 uses only booked rows with observed outcomes at 31 July 2026. Estimate calibrators on April–May 2025 vintages, select by June log loss, test the locked choice on July. This is retrospective out-of-vintage validation. The July replay can compare projected value of policies on all applicants, but actual outcomes are observed only in the historically booked and mature population.

O/E limits are exact Poisson count intervals divided by expected defaults, conditional on a fixed prediction sum; for observed proportions use Wilson intervals. Bootstrap intervals resample paired loans conditional on the single July holdout. Neither method incorporates all calendar dependence or future shifts.

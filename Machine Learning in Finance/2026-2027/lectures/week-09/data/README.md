# Data and label definitions

## Synthetic application snapshot

[Download the compressed CSV](synthetic_monthly_credit.csv.gz) · [Monthly monitoring CSV](../results/monthly_monitoring.csv)

The notebook generates one application per synthetic borrower and 1,000 applications per month from January 2022 to December 2024. The seed is 907. The observation cutoff is 31 December 2024; outcomes are released at the end of the three-month follow-up. Some rows have blank scores before live scoring, or blank outcomes before maturity. A blank outcome is never a non-default.

| Field | Meaning and unit |
|---|---|
| application | Synthetic unique application ID; available for tie-breaking |
| origin | Decision month, YYYY-MM |
| label_available | Month when the full follow-up becomes available |
| segment_B | 1 for simulated segment B; 0 for A; not a demographic attribute |
| utilization | Revolving balance over limit, decimal fraction |
| dti | Debt payments over income, decimal fraction |
| delinquent | Prior overdue flag: 1 or 0 |
| ead_eur | Assumed exposure at default, euro |
| lgd | Assumed fraction of exposure lost on default |
| gain_if_paid_eur | Net contribution if repaid, euro |
| loss_if_default_eur | Positive loss magnitude if default occurs, euro |
| y | Default within three months: 1/0, blank if immature at the snapshot |
| p_logit, p_tree | Original default probabilities; scored from December 2022 |
| p_recal | Intercept-adjusted logistic PD; scored from July 2024 |

Utilization PSI always uses the same four bins and a missing bucket. Score PSI uses the fixed logistic PD boundaries 0%, 4%, 8%, 12%, 20%, and the upper endpoint near 100%, plus a missing bucket. In the scored monthly report, `u_count_0` through `u_count_4` and `p_count_0` through `p_count_5` count those bins in ascending order, with missing last. The label metrics are not reported for the last three origin months.

The realized alternative-policy comparison assumes the synthetic outcome and payoff for an applicant do not depend on which simulated approval rule selects that row. In practice rejected applicants usually lack comparable repayment outcomes, and changing terms or limits can change outcomes.

## Federal Reserve context

`fed_card_delinquency_q4.csv` contains Q4 observations from the Federal Reserve Board's seasonally adjusted commercial-bank [delinquency rate table](https://www.federalreserve.gov/releases/chargeoff/delallsa.htm), column **Consumer loans → Credit cards**. Values are percentages of outstanding balances; they are not bad-rate estimates for application cohorts. The chart redraws these tabular values. No macroeconomic cause is inferred from this series.

[Back to Lecture 9](../README.md)

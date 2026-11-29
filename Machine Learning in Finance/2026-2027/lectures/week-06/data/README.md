# UCI credit-card teaching data

**Source:** Yeh, I.-C., [*Default of Credit Card Clients*](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients), UCI Machine Learning Repository. DOI [10.24432/C55S3H](https://doi.org/10.24432/C55S3H). The dataset is licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

This week's CSV is a derivative. It preserves the original row order and all 30,000 observations and renames five selected columns. The remaining source fields, including demographics, are omitted. No fabricated dates or outcomes are added. There are 6,636 defaults and 23,364 non-defaults.

| CSV column | UCI field | Meaning |
|---|---|---|
| record_id | ID | Anonymous UCI row identifier, not an input |
| limit_ntd | LIMIT_BAL | Credit limit in New Taiwan dollars, strictly positive in the supplied file |
| sep_status | PAY_0 | September 2005 payment status. For this lab, every nonpositive source code maps to teaching code 0, source code 1 maps to 1, and higher codes to 2. The grouped label “no positive delay” is not a claim that all these clients repaid in full. |
| sep_bill_ntd | BILL_AMT1 | September 2005 statement amount in New Taiwan dollars. Signed balances are retained. |
| default_next_month | default payment next month | Observed payment default in the following month: 1 = default, 0 = no default |

**Ordered feature groups, fixed before fitting**

| Derived feature | First group | Second group | Third group |
|---|---|---|---|
| delay_band | sep_status ≤ 0 | sep_status = 1 | sep_status ≥ 2 |
| bill_band | September bill / limit < 0.25 | 0.25 ≤ ratio < 0.75 | ratio ≥ 0.75 |
| limit_band | ≤ 50,000 NTD | 50,000 < limit ≤ 150,000 NTD | > 150,000 NTD |

Statement/limit is a snapshot billing proxy, not a claim about a complete utilisation history. Ratios can be above 1 or below 0. The bins are pre-set teaching choices. They are not derived from test labels. The notebook assigns 0, 1 and 2 to the first, second and third groups. A stored split at 1.5 sends the first two groups left and the third right. Read that rule in the units of the original variable.

The notebook stratifies over clients by target, first splitting fit and pool with seed 7 and then validation/test with seed 8. Fit, validation and test have 18,000, 6,000 and 6,000 accounts respectively. Do not sort the data differently if you want identical splits. This is a historical cross-section and is not a calendar-time validation or a contemporary lending model.

**Reconstructing the CSV:** Download UCI dataset 350. Read the original workbook with pandas using the second row as the header. Keep ID, LIMIT_BAL, PAY_0, BILL_AMT1, and the next-month-default column in that order. Rename them as shown above and save without a pandas index. The supplied CSV already performs these two changes; no web request is necessary to run the lab.

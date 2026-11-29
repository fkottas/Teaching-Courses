# Ensemble results on the same credit-card accounts

Keep the same three predictors, 18,000 fit clients, 6,000 validation clients and 6,000 test clients as in the [worked mathematics](mathematics.md). The comparison is a historical holdout, not an out-of-time deployment test.

| Model | Fixed settings |
|---|---|
| Small tree | Gini, depth 2, at least 750 clients per leaf, minimum whole-fit-weighted gain 0.000001 |
| Bagged trees | 220 bootstrap trees, at least 90 per leaf, all three features eligible |
| Random forest | As for bagged trees, with one feature proposed per split |
| Gradient boosting | 180 depth-two stages, learning rate 0.04, at least 90 per leaf, row subsample 80% |

## One held-out comparison

| Model | ROC-AUC ↑ | AP ↑ | Brier ↓ | Log loss ↓ |
|---|---:|---:|---:|---:|
| Constant fit PD | 0.5000 | 0.2212 | 0.1723 | 0.5284 |
| Small tree | 0.7047 | 0.4366 | 0.1413 | 0.4517 |
| Bagged trees | 0.7538 | 0.5130 | 0.1385 | 0.4417 |
| Random forest | 0.7519 | 0.5136 | 0.1386 | 0.4420 |
| Gradient boosting | 0.7516 | 0.5138 | 0.1388 | 0.4432 |

The ensembles rank the cases better than the small tree in this sample. Rankings among the ensembles depend on the metric, and the small differences have no uncertainty intervals here. AUC measures discrimination; Brier and log loss also respond to the probability magnitudes.

## Review results with a validation-selected rule

Each model selected its own exact cutoff on validation using the same 30% capacity and cost rule (one unit for a false referral, five for a missed default). Test labels did not select the thresholds below.

| Model | Validation PD cut, rounded for display | Test reviews | Test defaults caught | Test false referrals | Test defaults missed | Test cost |
|---|---:|---:|---:|---:|---:|---:|
| Small tree | 33.786% | 1,361 | 698 | 663 | 629 | 3,808 |
| Bagged trees | 20.522% | 1,588 | 752 | 836 | 575 | 3,711 |
| Random forest | 20.522% | 1,588 | 752 | 836 | 575 | 3,711 |
| Gradient boosting | 21.687% | 1,588 | 752 | 836 | 575 | 3,711 |

All three ensemble review masks match on test, as verified in the [notebook](../notebooks/lecture_06_trees_and_credit_risk_metrics.ipynb). Better ranking at some score boundaries does not force a change at the boundary actually used. If a future queue is physically capped, check its volume and specify permitted handling of ties without consulting future outcomes.

![Boosting stages](../figures/04_boosting_validation.png)

The validation curve checks complexity before test; stage 179 slightly improves on the fixed 180-stage benchmark's validation loss (0.447019 versus 0.447024). This small difference is not a general optimum.

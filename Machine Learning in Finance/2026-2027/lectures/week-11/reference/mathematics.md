# Week 11 worked mathematics

[Back to Week 11](../README.md) · [Copyable equations by slide](equations_by_slide.md) · [Run the lab](../notebooks/README.md)

Each section starts with a question. Probabilities appear as decimals in calculations: 12% is 0.12. All numerical examples are synthetic.

## 1. Why did the same application cross the risk limit? (slides 6–10)

In the frozen model, the linear score is the starting value plus one term for each recorded input. The sigmoid turns that score into a probability.

```math
z = \beta_0 + \sum_{j=1}^{5}\beta_j x_j,
\qquad p = \frac{1}{1+\exp(-z)}.
```

Here, **z** is the score in log odds, **p** is the 12-month probability of default (PD), **β₀** is the intercept, and **βⱼ** and **xⱼ** are the weight and observed value of input **j**. The summation adds the five input terms.

| Term | Correct record | Contribution to z |
|---|---:|---:|
| Intercept | — | −3.1000 |
| Debt-to-income | 0.34 | 2.40 × 0.34 = +0.8160 |
| Utilization | 0.45 | 1.35 × 0.45 = +0.6075 |
| Bureau score | −0.10 | −0.95 × (−0.10) = +0.0950 |
| Credit inquiries | 1 | 0.22 × 1 = +0.2200 |
| Years employed | 5 | −0.06 × 5 = −0.3000 |
| **Total** | | **−1.6615** |

With the right record, `1 / (1 + exp(1.6615)) = 0.15956`. The stale bureau value was +0.55, so its contribution was −0.5225 rather than +0.0950. This lowers **z** by 0.6175 to −2.2790 and gives 9.29%. The difference is **6.67 percentage points**, enough to cross the 12% policy limit. The limit belongs to the lending policy, not the sigmoid.

## 2. How many defaults did the model expect? (slides 23–28, 37–39)

```math
E=\sum_{i=1}^{N}p_i,\qquad
O=\sum_{i=1}^{N}y_i,\qquad
\mathrm{O/E}=\frac{O}{E}.
```

**N** is the number of eligible loans; **i** is one loan; **pᵢ** is its prediction; and **yᵢ** is 1 for an observed default or 0 for an observed non-default. **E** and **O** are expected and observed default counts on the same loans. Do not include an unavailable outcome. Four forecasts of 5%, 10%, 15% and 20% sum to 0.50 expected defaults, even though no loan can half-default.

For the 483 later test loans, the original and adjusted forecasts sum to 31.11 and 38.12. Actual defaults stay at 49. The resulting O/E moves from 1.58 to 1.29. The ranking is unchanged (AUC 0.6746), while the expected count moves closer to the observed count.

To construct one reliability point, average the forecasts and outcomes in the same fixed group. In the 9%–12% band of the April–July monitoring sample, the horizontal value is `47.34 / 452 = 10.47%` and the vertical value is `66 / 452 = 14.60%`. The point lies above the equal-rates diagonal.

## 3. What exactly does recalibration change? (slides 29–42, 65–67)

An intercept adjustment adds **a** to the old log odds. The original PD is **p**, the adjusted PD is **q**. Adding **a** to log odds is equivalent to multiplying the odds by **exp(a)**.

```math
\mathrm{odds}_{\mathrm{new}}=\frac{p}{1-p}\exp(a),\qquad
q=\frac{\mathrm{odds}_{\mathrm{new}}}{1+\mathrm{odds}_{\mathrm{new}}}.
```

At 8% original risk, the old odds are `0.08 / 0.92 = 0.08696`. The April–May adjustment `a = 0.2222` multiplies them by about 1.249. Converting the new odds back to a probability gives 9.80%. Applying the same increasing map to every loan preserves the ranking, but some values now cross the cut-off.

The two-parameter map instead uses `logit(q) = a + b × logit(p)`, where **b** changes the spread in log odds, and **logit(p)** is `ln(p / (1 − p))`. Isotonic calibration fits a monotone curve and may pool neighboring observations into a tie. Fit adjustments on **875 April–May 2025 loans**, select the map by log loss on **425 June loans**, then evaluate that locked choice on **483 July loans**. These origination cohorts are assessed retrospectively with the July 2026 snapshot.

```math
\ell(y,p)=-y\ln(p)-(1-y)\ln(1-p),
\qquad
\mathrm{Brier}=\frac{1}{N}\sum_{i=1}^{N}(y_i-p_i)^2.
```

**ℓ** is one loan's log loss; **ln** is natural logarithm. A loan that defaults contributes `−ln(p)`: 3.912 at 2% compared with 1.609 at 20%. Brier loss averages squared probability errors. Lower losses are better when compared on the same outcome rows.

## 4. How do probabilities turn into euros? (slides 43–51, 69)

```math
V=(1-p)G-pL=G-p(G+L),
\qquad p^*=\frac{G}{G+L}.
```

**V** is expected net per loan, **G** is gain on repayment, **L** is the positive loss amount on default, and **p\*** is the break-even default probability from setting **V** equal to zero. At 10% PD, **G** = €1,140 and **L** = €5,400, so `0.90 × 1,140 − 0.10 × 5,400 = €486`. The economic break-even is 17.43%; the different, stricter 12% lending cap still applies.

For the stressed illustration, exposure **A** is €12,000, and **LGD** is loss given default as a fraction of that exposure. At **LGD** = 65%, **L** = €7,800. A multiplier of 1.60 turns a 10% PD into 16%. Keeping the loan and its repayment gain fixed gives `€1,140 − 0.16 × (€1,140 + €7,800) = −€290.40`.

The policy replay and stress simulation answer different questions. Replay uses all 1,000 July applicants to test a numerical cap and capacity. Stress leaves the original 483 booked loans unchanged and varies PD and LGD assumptions.

## 5. What can we see before outcomes are ready? (slides 17–21, 62)

```math
\mathrm{PSI}=\sum_{k=1}^{6}(s_k-r_k)\ln\left(\frac{s_k}{r_k}\right).
```

The population stability index (PSI) compares how reference share **rₖ** and current share **sₖ** are spread across the same DTI bins, indexed by **k**. For 50% to below 60% DTI, add half a count in each of six bins: `r = 579.5 / 10,003` and `s = 186.5 / 1,003`. This bin contributes about 0.1493. Adding all six gives 0.610 for February 2026 against the January–October 2025 reference. It identifies an input mix change. It does not show why the mix changed or that default risk at a given DTI changed.

## 6. What uncertainty do these intervals describe? (slides 27–28, 63–64, 68)

- A **Wilson interval** is for the observed default proportion. With three defaults in 38 loans, the estimate is 7.89% and the 95% Wilson interval is approximately 2.72%–20.80%. The 5% forecast is inside it. The sample is too small to rule out either 5% or many materially higher rates.
- The **conditional Poisson interval for O/E** first gives bounds for the observed count, then divides them by the fixed expected count. For 49 observed and 38.12 expected, it is about 0.95–1.70. This working interval does not account for uncertainty in the fitted probabilities or default dependence.
- The **paired log-loss comparison** computes adjusted minus original loss for each of the same 483 later loans; the mean difference is −0.006669. The classroom row-bootstrap interval is conditional on one vintage and need not generalize to future vintages. Do not turn either interval into a universal release threshold.

The [copyable equations](equations_by_slide.md) and [lab](../notebooks/README.md) give the full notation and checks.

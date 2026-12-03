# Lecture 09 — Mathematical reference

Machine Learning in Finance · National and Kapodistrian University of Athens

The worked numbers follow one simulated bank review from the November alert to the later committee decision. Dollar-delimited LaTeX below renders as mathematics in GitHub and supporting viewers. Financial cash amounts use euros. All percentages in calculations use the underlying decimal shares.

Use the [lecture guide](lecture_guide.md) to see how the examples build on each other. The numbers below match the current slide order.

## Slide 4 — Why the forecast changes the approval decision

$$
V_i=(1-p_i)G_i+p_i(-L_i)=G_i-p_i(G_i+L_i)
$$

**Notation**

- **pᵢ**: Probability of default over the defined horizon.
- **Gᵢ, Lᵢ**: Net gain if repaid; positive loss amount if defaulted.
- **Vᵢ**: Expected incremental contribution from approval, in € per loan.

**Worked calculation**

1. Application 22125: p ≈ 6.20%, G = €463.52, L = €4,405.29.
2. Expected repayment contribution: (1 − p)G ≈ €435.
3. Subtract expected default loss of €273. Net value ≈ €162.

A higher p both lowers the chance of earning G and raises the chance of losing L.

Factor p out of (1−p)G−pL to give G−p(G+L). The forecast enters twice. Keep the gain and loss fixed when examining how the probability changes the decision. There is only one possible realized outcome for this row.

## Slide 6 — The break-even probability for application 22125

$$
0=G-p^{\ast}(G+L)\quad\Longrightarrow\quad p^{\ast}=\frac{G}{G+L}
$$

**Notation**

- **G**: Positive net gain if the loan is repaid.
- **L**: Positive lost amount if the loan defaults.
- **p***: Break-even default probability, assuming G + L > 0.

**Worked calculation**

1. Set the expected value to zero: G − p(G + L) = 0.
2. Use €463.52 of gain and €4,405.29 of loss.
3. Divide €463.52 by €4,868.81. The break-even PD is 9.52%.

Its frozen probability of 6.20% is below the cutoff. If the risk estimate crosses 9.52%, this rule reverses its decision.

Notice that this applicant’s cutoff depends on its payoff and loss. It is not a universal model threshold. Both figures are for the same three-month horizon and gains and losses are held fixed.

## Slide 13 — How many November outcomes can we use?

$$
c_m(A)=\frac{1}{N_m}\sum_{i\in m}\mathbf{1}\{a_i\le A\}
$$

**Notation**

- **m, Nₘ**: Origin month and the number of cases in it.
- **aᵢ, A**: Label-available date for row i; reporting cutoff.
- **1{·}**: Indicator: 1 when the condition is true, else 0.

**Worked calculation**

1. January close: 0 of 1,000 November labels are complete.
2. February close: 1,000 of 1,000 are complete.
3. Use 208 ÷ 1,000 for the observed rate only at full follow-up.

Keep coverage beside the default rate so a pending month cannot appear to have no defaults.

Let m denote November 2023 and A the end-of-month as-of date. The indicator checks whether each row’s availability date has passed. This is a proportion of labels ready, not a proportion of loans defaulting.

## Slide 21 — Why the weighted rates add up to 20.8%

$$
r=\Pr(Y=1)=\sum_{g=1}^{G}\Pr(S=g)\,\Pr(Y=1\mid S=g)=\sum_{g=1}^{G}w_gd_g
$$

**Notation**

- **Y, S**: Default label and segment membership.
- **g, G**: A segment index and the number of segments.
- **w₍g₎, d₍g₎**: Segment share and its within-segment default rate.

**Worked calculation**

1. A: (458 ÷ 1,000) × (53 ÷ 458) = 53 ÷ 1,000.
2. B: (542 ÷ 1,000) × (155 ÷ 542) = 155 ÷ 1,000.
3. Add the two contributions: (53 + 155) ÷ 1,000 = 20.8%.

This calculation lets us replace sizes and risks separately rather than assume that all borrowers behave the same.

Translate each symbol back into the previous table. w is a population share, d a default rate conditional on the group. Multiplying cancels the group denominator. A and B partition the full set of 1,000 applicants.

## Slide 22 — Applicant mix explains just 0.13 of the extra defaults

$$
\begin{aligned}\Delta r &= r_1-r_0 \\ &=\underbrace{\sum_g(w_{1g}-w_{0g})d_{0g}}_{\text{mix}}+\underbrace{\sum_g w_{1g}(d_{1g}-d_{0g})}_{\text{within groups}}\end{aligned}
$$

**Notation**

- **0, 1**: Old and new window, respectively.
- **w₀g, w₁g**: Shares of group g, before and after.
- **d₀g, d₁g**: Observed rates of group g, before and after.

**Worked calculation**

1. Mix: (132.127 − 132) ÷ 1,000 ≈ 0.013 points.
2. Within groups: (208 − 132.127) ÷ 1,000 ≈ 7.587 points.
3. Total change: (208 − 132) ÷ 1,000 = 7.600 points.

Comparing with October, the increase is almost entirely within the two measured groups.

Express each rate change in percentage points by multiplying the underlying fraction by 100. In the first term, the October rates are fixed. In the second term, the November shares are fixed. Reproduce the two differences from slide 20, keeping unrounded counts until the display.

## Slide 33 — Compute the first term before adding the other bins

$$
\mathrm{PSI}(p,q)=\sum_{i=1}^{K}(q_i-p_i)\ln\!\left(\frac{q_i}{p_i}\right)
$$

**Notation**

- **K, i**: Number of bins and bin index.
- **pᵢ, qᵢ**: Reference and current share in bin i.
- **ln**: Natural logarithm; apply a documented zero-bin rule.

**Worked calculation**

1. Lowest bin: reference share 0.274703 and May share 0.180050.
2. Multiply (0.180050 − 0.274703) by ln(0.180050 ÷ 0.274703).
3. This is about 0.0400. Add all five terms to get 0.1197.

Each term is nonnegative, so the total measures the size of the distribution shift. Check the shares to see the direction.

Use the actual May and reference values from slide 32. The log ratio and the share difference are both negative for this bin. Their product is positive. PSI does not tell you what caused the shift or whether the probabilities are calibrated.

## Slide 34 — Use the same smoothing when a bin has no applicants

$$
\widetilde p_i=\frac{n_{0i}+\alpha}{N_0+K\alpha},\qquad \widetilde q_i=\frac{n_{1i}+\alpha}{N_1+K\alpha}
$$

**Notation**

- **n₀ᵢ, n₁ᵢ**: Reference and current counts in fixed bin i.
- **N₀, N₁**: Total counts in the two windows; K is bin count.
- **α**: Pseudocount; the lab uses 0.5.

**Worked calculation**

1. Reference share: (0 + 0.5) ÷ (4,000 + 5 × 0.5).
2. May share: (0 + 0.5) ÷ (1,000 + 5 × 0.5).
3. These shares are positive, so their ratio has a finite log.

Use the same bins and the same smoothing rule for every month. Show the real counts alongside smoothed shares.

The convention regularizes the estimate; it does not pretend the two months contained missing values. The unequal denominators create a small term even when unadjusted counts are zero in both windows. The sum after smoothing still includes all bins.

## Slide 38 — What changes when PSI monitors the outcome itself?

$$
\mathrm{PSI}_{Y}=(q-p)\ln\!\left(\frac{q}{p}\right)+\big[(1-q)-(1-p)\big]\ln\!\left(\frac{1-q}{1-p}\right)
$$

**Notation**

- **p, q**: Reference and new default fractions, both mature.
- **1 − p, 1 − q**: The corresponding nondefault fractions.
- **PSIᵧ**: Unsigned distance between the two outcome mixes.

**Worked calculation**

1. Smoothed default shares: reference 0.08585, November 0.20829.
2. The default bin contributes 0.1085. The nondefault bin contributes 0.0176.
3. Add the unrounded terms: November target PSI ≈ 0.1261.

Only calculate target PSI after follow-up. It measures a changed default rate, but does not identify its cause.

Reuse slide 33’s formula with a binary partition. Raw proportions are 343/4,000 and 208/1,000. With half a count added to each bin, the corresponding denominators are 4,001 and 1,001. Compare the rate itself first and use PSI to summarize its distance from the reference.

## Slide 40 — The November default count has sampling uncertainty

$$
\frac{\widehat r+z^2/(2n)\;\pm\;z\sqrt{\widehat r(1-\widehat r)/n+z^2/(4n^2)}}{1+z^2/n}
$$

**Notation**

- **r̂, n**: Observed bad rate B/n, and mature cohort size.
- **B**: Number of defaults in those same n applications.
- **z**: Normal critical value; about 1.96 for nominal 95%.

**Worked calculation**

1. Oct: 132 / 1,000 = 13.2%; interval 11.2% to 15.4%.
2. Nov: 208 / 1,000 = 20.8%; interval 18.4% to 23.4%.
3. Do not use interval overlap as a formal two-sample test.

An interval quantifies uncertainty in one cohort rate. It does not explain the shift or validate a model.

Connect the equation to the dots and intervals just shown. The default counts and sample sizes are known. Dependence, subgroup searches and multiple monthly alerts require additional care. Next we test whether predictions systematically miss the outcome.

## Slide 42 — Observed-to-expected turns the alert into a ratio

$$
O=\sum_{i=1}^{n}y_i,\quad E=\sum_{i=1}^{n}p_i,\qquad \frac{O}{E}=\frac{\widehat r}{\overline p}
$$

**Notation**

- **i, n**: Row index and number of mature rows.
- **yᵢ, pᵢ**: Observed 0/1 default and estimated default probability.
- **r̂, p̄**: Mean observed rate and mean predicted probability.

**Worked calculation**

1. November observed = 208 defaults.
2. November expected = 1,000 × 0.129917 ≈ 129.9.
3. Ratio = 208 ÷ 129.9 ≈ 1.60, about 60% more defaults than expected.

A value above 1 tells us the forecast total is low. It tells us nothing by itself about ranking.

Keep the numerator and denominator on the exact same 1,000 mature rows. Dividing by 129.9 gives a relative difference. Subtracting gives an absolute difference of 78.1 defaults, equivalent to approximately 7.81 points for a cohort of 1,000.

## Slide 46 — Brier score measures errors on the original predictions

$$
\mathrm{Brier}=\frac{1}{n}\sum_{i=1}^{n}(y_i-p_i)^2
$$

**Notation**

- **n, i**: Number of mature applications and row index.
- **yᵢ**: Actual label, either 0 or 1.
- **pᵢ**: Model probability of default, between 0 and 1.

**Worked calculation**

1. 22125 defaulted: (1 − 0.0620)² ≈ 0.8798.
2. 22362 did not: (0 − 0.1003)² ≈ 0.0101.
3. Average the two squared errors: 0.4450.

The portfolio Brier score averages this calculation over all eligible rows, not just these two examples.

These two records were picked to teach the arithmetic, not to estimate model quality. Use the same records with log loss next. The forecasts shown on the slide are rounded; the calculation uses their full data values.

## Slide 47 — Log loss asks how likely the actual outcome looked

$$
\mathrm{LogLoss}=-\frac{1}{n}\sum_{i=1}^{n}\Big[y_i\ln p_i+(1-y_i)\ln(1-p_i)\Big]
$$

**Notation**

- **yᵢ, pᵢ**: Actual default label and predicted PD for row i.
- **n**: Number of rows in the evaluation sample.
- **ln**: Natural log; probabilities at the edge require care.

**Worked calculation**

1. 22125 defaulted: loss = −ln(0.0620) ≈ 2.781.
2. 22362 did not: loss = −ln(0.8997) ≈ 0.106.
3. Mean loss for the two demonstration rows ≈ 1.443.

A default that the model treated as unlikely incurs a large penalty. Compute the average on the full test set.

For a default use the forecast of default. For a nondefault use one minus that forecast. Take negative natural logarithms, then average the two losses. This score depends on the probability scale, so recalibration can improve it without changing risk order.

## Slide 49 — Three of the four default–nondefault pairs are in order

$$
\mathrm{AUC}=\Pr(s^+>s^-)+\tfrac12\Pr(s^+=s^-)
$$

**Notation**

- **s⁺**: Risk score for a borrower who defaulted.
- **s⁻**: Risk score for a borrower who did not default.
- **Pr**: Fraction of comparable pairs; ties contribute one half.

**Worked calculation**

1. Rank 1 default beats the nondefaults at ranks 2 and 4: two correct pairs.
2. Rank 3 default beats rank 4, but loses to rank 2: one correct pair.
3. AUC on these four demonstration comparisons is 3 ÷ 4 = 0.75.

Ranking measures the order of the scores. It does not penalize calling a 20% risk 13% if the order stays the same.

Read all four cross-class pairs from the earlier table. At equal scores count half a successful pair, per the formula. Class AUC on four selected records illustrates counting only. Use all mature test cases to draw portfolio conclusions.

## Slide 50 — Average precision uses the same four applicants

$$
\mathrm{AP}=\sum_{j}(R_j-R_{j-1})P_j,\qquad P_j=\frac{TP_j}{TP_j+FP_j},\quad R_j=\frac{TP_j}{TP_j+FN_j}
$$

**Notation**

- **j, Pⱼ, Rⱼ**: Threshold step, precision and recall at that step.
- **TP, FP**: Flagged defaults and flagged nondefaults.
- **FN**: Actual defaults not flagged at that threshold.

**Worked calculation**

1. At rank 1: one flagged, one default captured. Precision = 1, recall = 1/2.
2. At rank 3: three flagged, both defaults captured. Precision = 2/3, recall = 1.
3. Average precision = 0.5 × 1 + 0.5 × (2/3) ≈ 0.833.

Read precision alongside the base default rate when comparing different months.

The ranking pattern is default, nondefault, default, nondefault. Recall only rises at the first and third rows. Hence the precision at the second and fourth ranks has zero weight in this definition. Judge the full cohort with the notebook, not these four teaching cases.

## Slide 55 — A level correction works on odds

$$
\operatorname{logit}(\widetilde p_i)=a+b\operatorname{logit}(p_i),\qquad \operatorname{logit}(p)=\ln\frac{p}{1-p}
$$

**Notation**

- **pᵢ, p̃ᵢ**: Original and adjusted probabilities of default.
- **a**: Intercept; shifts the log-odds by a constant.
- **b**: Slope; if 0 < b < 1 and a = 0, pulls probabilities toward 0.5.

**Worked calculation**

1. 22125: original PD 6.20% gives odds ≈ 0.0661.
2. Keep the slope b at 1. Fit only the intercept a.
3. Adding a to log-odds multiplies the old odds by exp(a).

The correction raises or lowers risk levels together and keeps higher original scores above lower original scores.

Odds are a ratio of chances, not a probability. Use the current loan to compute p/(1−p). If the slope b were fitted as well, it could change spread; in this case it is fixed by design. Reversing the transform maps the result back to a probability.

## Slide 56 — Replay the original application with the June adjustment

$$
p_i^{\star}=\frac{1}{1+\exp[-(\operatorname{logit}(p_i)+a)]},\qquad \frac{p_i^{\star}}{1-p_i^{\star}}=e^a\frac{p_i}{1-p_i}
$$

**Notation**

- **pᵢ, pᵢ★**: Original and new PD for the same row.
- **a**: Fitted log-odds increment; eᵃ is the odds multiplier.
- **exp**: Inverts the natural log; logit measures log-odds.

**Worked calculation**

1. Old odds for 22125: 0.0661.
2. Multiply by exp(0.7497) ≈ 2.116 to get odds 0.1399.
3. Convert back: new PD = odds ÷ (1 + odds) ≈ 12.27%.

The replay crosses its 9.52% break-even PD. Expected value changes from +€162 to about −€134 at the same terms.

Explicitly separate the dates. We apply the June odds multiplier in hindsight to explain the consequence on one familiar loan. This is not a forecast made in November or evidence about actual approval in the holdout. The test only uses later July–September applicants.

## Slide 57 — Choose a so the revised probabilities match the fit count

$$
\frac{\partial\ell(a)}{\partial a}=\sum_{i=1}^{n_{\mathrm{cal}}}(y_i-p_i^{\star}(a))=0
$$

**Notation**

- **ℓ(a)**: Sum of Bernoulli log likelihoods in calibration.
- **n₍cal₎**: Number of mature calibration rows; here 5,000.
- **yᵢ, pᵢ★(a)**: Actual default and adjusted PD at a trial value of a.

**Worked calculation**

1. Old expected count: sum of frozen PDs ≈ 639.7.
2. Observed outcomes: 1,074 defaults on those same 5,000 rows.
3. Find a such that the sum of adjusted PDs is 1,074.

The fit gives a ≈ 0.7497. Matching the fit period is guaranteed by construction, so check a later period.

The likelihood first-order condition for an intercept-only logit adjustment equates the sum of probabilities to the sum of labels. It is not a guarantee of matching subgroup counts or having a good out-of-time calibration curve.

## Slide 59 — Why the corrected score cannot improve ordering by itself

$$
p_i<p_j\;\Longrightarrow\;\operatorname{logit}(p_i)+a<\operatorname{logit}(p_j)+a\;\Longrightarrow\;p_i^{\star}<p_j^{\star}
$$

**Notation**

- **i, j**: Two applicants on the same evaluation rows.
- **pᵢ, pⱼ**: Original scores; ★ denotes recalibrated scores.
- **a**: The same constant log-odds adjustment for every row.

**Worked calculation**

1. 22362 ranked above 22125 before the adjustment.
2. Logit, addition of a constant and the inverse logit all preserve order.
3. After the adjustment the first row still has a higher probability.

Because every cross-class comparison is unchanged, ROC AUC is identical on the same evaluation cases.

This argument explains a result before the reader sees the table. The tie rule is also preserved. An approval cutoff can still change selections because the probability levels change. Do not confuse changes to a threshold with changes to ordering.

## Slide 63 — The loss amount depends on exposure, not just default risk

$$
L_i=\mathrm{EAD}_i\,\mathrm{LGD}_i,\qquad \mathrm{EL}_i=p_iL_i=p_i\,\mathrm{EAD}_i\,\mathrm{LGD}_i
$$

**Notation**

- **EADᵢ**: Exposure in euros if the default event occurs.
- **LGDᵢ**: Lost fraction of that exposure, conditional on default.
- **ELᵢ, pᵢ**: Expected loss in euros and probability of default.

**Worked calculation**

1. Exposure at default (EAD) = €8,330.73.
2. Loss given default (LGD) = 52.88% of that exposure.
3. Multiply EAD × LGD ≈ €4,405.29. Multiply by PD for ≈ €273 expected loss.

Two borrowers with equal default probabilities can carry very different expected losses.

The first product is the size of the loss if a default occurs. The second weights it by probability. In the case, expected default loss is one term in the simplified cash contribution, not an accounting provision or a capital calculation.

## Slide 64 — The lending rule sees expected euros before it sees outcomes

$$
\widehat V=\sum_{i=1}^{N}A_i[(1-p_i)G_i-p_iL_i],\qquad V_{\mathrm{obs}}=\sum_{i=1}^{N}A_i[(1-y_i)G_i-y_iL_i]
$$

**Notation**

- **Aᵢ, N**: Approval indicator and number of eligible applications.
- **pᵢ, yᵢ**: Estimated PD and the observed 0/1 target.
- **Gᵢ, Lᵢ**: Gain if paid and positive loss if defaulted.

**Worked calculation**

1. Use the adjusted PD 7.92% and this row’s two possible cash outcomes.
2. If approved, expected net ≈ €303.16.
3. At maturity y = 0. If approved, realized cash is €803.08.

Rank applicants by expected value at decision time. Evaluate that choice with realized cash later.

This selected case row is in the later test window. Its two outcomes are €803.08 if repaid and −€5,508.00 if defaulted. The decision rule cannot use its observed target when ranking. The realized contribution applies only if that rule approved the row.

## Slide 67 — How to allocate 600 approvals on estimated value

$$
\max_{A_i\in\{0,1\}}\;\sum_{i=1}^{N} A_iV_i\qquad\text{subject to}\quad\sum_{i=1}^{N}A_i=K
$$

**Notation**

- **Aᵢ**: Decision indicator: 1 approved, 0 declined.
- **N, K**: Application count and required approval count.
- **Vᵢ**: Expected incremental value of approving row i.

**Worked calculation**

1. Set Aᵢ = 1 for an approval and 0 for a decline.
2. Require a total of 600 approvals in each 1,000-application cohort.
3. With this simple count constraint, take the 600 highest expected values.

Sorting by expected value solves a count constraint. A capital or exposure constraint can require a different allocation.

The result uses additivity and a single identical-capacity slot per applicant. If a selected applicant has lower value than an unselected applicant, exchanging them improves expected total. When approvals are capped at at most 600 rather than fixed at exactly 600, negative-value candidates need not fill remaining slots.

## Slide 73 — Only loans that change approval explain the euro difference

$$
V_B-V_A=\sum_i(A_i^{(B)}-A_i^{(A)})\,c_i,\qquad c_i=(1-y_i)G_i-y_iL_i
$$

**Notation**

- **Aᵢ⁽ᴬ⁾, Aᵢ⁽ᴮ⁾**: Approval indicators under policy A or B.
- **cᵢ**: Realized incremental payoff if approved.
- **Vₐ, Vᵦ**: Portfolio realized net under each policy.

**Worked calculation**

1. A loan approved by both adds the same euro amount to both totals.
2. A loan declined by both adds zero to both totals.
3. Sum only the switched decisions. This gives the €104.8k difference.

The same decisions imply the same realized cash, even if the model probabilities are now better.

Read the difference formula as a switch: +1 for a new approval, −1 for an approval dropped, and 0 for a decision held fixed. This is why the two low-PD quotas match exactly. Confirm the result against the preceding gain-minus-loss totals.

## Slide 79 — Calculate the 10% stress from the same gain and loss

$$
V_{\mathrm{obs}}(m)=\sum_i A_i(1-y_i)G_i-m\sum_i A_i y_i L_i=G_{\mathrm{obs}}-mL_{\mathrm{obs}}
$$

**Notation**

- **m**: Common multiplier on losses. m = 1 is the base case.
- **Gₒᵦₛ, Lₒᵦₛ**: Realized gain and positive loss on the selected rows.
- **Aᵢ, yᵢ**: Fixed approvals and actual defaults in the holdout.

**Worked calculation**

1. Gain on repayments stays about €1,052.4k.
2. Multiply default losses of €959.9k by 1.10.
3. Recalculate net: around −€3,479, or −€1.16 per eligible applicant.

A higher loss amount alone can remove the base-case profit.

The exact calculation is 1,052,374.87 − 1.1 × 959,867.17 = −3,479.017. No applications, realized defaults or gains change. This lets the committee separate uncertainty about recovery/severity from uncertainty about probability forecasts.

## Slide 80 — What severity would turn the value rule’s net to zero?

$$
m^{\ast}=\frac{G_{\mathrm{obs}}}{L_{\mathrm{obs}}}\quad\text{when}\quad L_{\mathrm{obs}}>0
$$

**Notation**

- **m***: Loss multiplier at break-even on these rows.
- **Gₒᵦₛ**: Total realized gain from repayments.
- **Lₒᵦₛ**: Total positive realized loss under base terms.

**Worked calculation**

1. Value rank: €1,052,374.87 / €959,867.17 ≈ 1.096.
2. About 9.6% more loss absorbs the observed net.
3. A 10% increase crosses the break-even level.

The break-even multiplier is about 1.096. The base-case profit is vulnerable to a loss rise of roughly 9.6%.

This is a fixed-selection stress. Divide all realized gains by the base default losses: 1,052,374.87 / 959,867.17 ≈ 1.0964. The number applies to these simulated test selections. Applying the same multiplier to predicted loss and rescreening applicants would be a different scenario.

## Sources

- [Lecture 04 reference — events and PSI](https://github.com/fkottas/Teaching-Courses/blob/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-04/reference/mathematics_to_insert.md)
- [Probability calibration, scikit-learn User Guide](https://scikit-learn.org/stable/modules/calibration.html)
- [Metrics and scoring, scikit-learn User Guide](https://scikit-learn.org/stable/modules/model_evaluation.html)
- [Dataset Shift in Machine Learning, MIT Press](https://doi.org/10.7551/mitpress/9780262170055.001.0001)
- [Gama et al. (2014), A survey on concept drift adaptation](https://doi.org/10.1145/2523813)
- [Federal Reserve Board, seasonally adjusted bank loan delinquency table](https://www.federalreserve.gov/releases/chargeoff/delallsa.htm)

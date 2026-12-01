# Lecture 7 mathematics and worked examples

Use $x_i$ for the predictors of account $i$, $y_i$ for its outcome, and $n$ for the number of observations. A hat denotes an estimate. A subscript $t$ identifies the boosting round. The examples are solved. The credit-card observations and model output are in the companion notebook.

## 1. From probability to the score and back (slides 3–5)

Suppose one of four comparable loans defaults. The illustrative frequency is $p_0=1/4=0.25$. Odds compare defaults with **non-defaults**, so the odds are $p_0/(1-p_0)=0.25/0.75=1/3$. The model score is their natural logarithm: $F_0=\ln(1/3)\approx-1.0986$. Starting with $\exp(F)=p/(1-p)$, multiply by $1-p$ and collect the $p$ terms:

$$
\exp(F)-p\exp(F)=p,\qquad
\exp(F)=p[1+\exp(F)],\qquad
p=\frac{\exp(F)}{1+\exp(F)}=\frac{1}{1+\exp(-F)}.
$$

$$
F_t(x_i)=F_{t-1}(x_i)+\eta f_t(x_i),\qquad
p_t(x_i)=\frac{1}{1+\exp[-F_t(x_i)]}.
$$

$F_t$ is the current log-odds score for binary logistic boosting, $f_t$ is the unshrunk output of the one leaf reached by account $i$, and $\eta$ is the learning rate. A £ or € recovery model using squared loss predicts directly in the units of the target. A logistic boosting model adds on the log-odds scale, then applies the sigmoid. Random forests appear only as a benchmark in the lab.

**Follow slide 4.** The split asks whether the latest delay is at least two months. Loan A, at zero months, reaches a leaf with $f_1=-0.20$. Loan B, at two months, reaches $f_1=+0.80$. With $\eta=0.50$, A adds $-0.10$ and B adds $+0.40$:

| Route | Updated score | Exponential in sigmoid denominator | Updated probability |
|---|---|---|---:|
| A | $\ln(1/3)-0.10$ | $\exp(-F_1)=3\exp(0.10)\approx3.3155$ | $1/(1+3.3155)\approx23.17\%$ |
| B | $\ln(1/3)+0.40$ | $\exp(-F_1)=3\exp(-0.40)\approx2.0110$ | $1/(1+2.0110)\approx33.21\%$ |

The probabilities change by −1.83 and +8.21 **percentage points** relative to the 25% input on slide 3. The $-0.10$ and $+0.40$ are log-odds changes, not percentages.

## 2. AdaBoost in the signed binary convention (slides 6–14)

Here $y_i$ and stump prediction $h_t(x_i)$ belong to $\{-1,+1\}$. Use normalised weights $w_{ti}$ that sum to 1. The indicator $\mathbb{1}[\cdot]$ equals 1 when the condition holds.

$$
\epsilon_t = \sum_i w_{ti}\mathbb{1}[y_i\ne h_t(x_i)],
\qquad
\alpha_t = \tfrac12\ln\frac{1-\epsilon_t}{\epsilon_t}.
$$

The coefficient $\alpha_t$ measures the strength of the **whole stump's vote**, while $w_{ti}$ measures one **training account's influence**. A correct signed vote has $y_i h_t(x_i)=+1$; a wrong vote has product $-1$. The new exponential loss therefore multiplies correct terms by $e^{-\alpha_t}$ and wrong terms by $e^{+\alpha_t}$. Grouping by correctness and setting the derivative to zero gives

$$
Q(\alpha_t)=(1-\epsilon_t)e^{-\alpha_t}+\epsilon_t e^{\alpha_t},\qquad
Q'(\alpha_t)=-(1-\epsilon_t)e^{-\alpha_t}+\epsilon_t e^{\alpha_t}=0.
$$

Move the first term to the other side, multiply by $e^{\alpha_t}$ and divide by $\epsilon_t$: $e^{2\alpha_t}=(1-\epsilon_t)/\epsilon_t$. Take the logarithm and divide by 2. The curvature $Q''(\alpha_t)=Q(\alpha_t)>0$ so the stationary point is a minimum. These steps use $0<\epsilon_t<1/2$. The update is

$$
w_{t+1,i}
= \frac{w_{ti}\exp[-\alpha_t y_i h_t(x_i)]}
        {\sum_j w_{tj}\exp[-\alpha_t y_j h_t(x_j)]}.
$$

The final class is the sign of $\sum_t\alpha_t h_t(x)$. An exact tie needs a documented convention. Stump 1 votes default when delay is at least 2 months. Stump 2 votes default when the bill-to-limit ratio is above 50%. Their outputs can be read directly from the two input columns:

| Row | Delay (months) | Bill / limit | Label | Stump 1 | Stump 2 | Weight after 1 | Weight after 2 | Final score |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 0 | 20% | −1 | −1 | −1 | 0.10 | 0.05556 | −1.90333 |
| B | 0 | 35% | −1 | −1 | −1 | 0.10 | 0.05556 | −1.90333 |
| C | 2 | 40% | −1 | +1 | −1 | 0.50 | 0.27778 | −0.29389 |
| D | 2 | 40% | +1 | +1 | −1 | 0.10 | 0.50000 | −0.29389 |
| E | 3 | 65% | +1 | +1 | +1 | 0.10 | 0.05556 | +1.90333 |
| F | 4 | 80% | +1 | +1 | +1 | 0.10 | 0.05556 | +1.90333 |

Initially each row has weight $1/6$. First stump error is $1/6$ and the vote weight is $\tfrac12\ln 5=0.80472$. The second stump's error is the current weight of D, 0.10, and its vote weight is $\tfrac12\ln 9=1.09861$. A wrong row gains normalised weight relative to a correct one. Stump 2 receives the stronger vote and C becomes correct while D becomes wrong. This signed vote is not itself a calibrated probability. The scikit-learn classifier uses its documented SAMME convention; the two-round toy uses the explicit signed convention above.

**Round 1 denominator (slides 7–9).** Only C is wrong under the selected stump. Its label $-1$ times the vote $+1$ is $-1$, so the exponent $-\alpha_1(-1)$ is $+\alpha_1$. Its raw weight is $\sqrt{5}/6\approx0.37268$. Correct votes give exponent $-\alpha_1$, so each of the five other rows has raw weight $1/(6\sqrt 5)\approx0.07454$. Sum all six unrounded terms:

$$
Z_1=\frac{\sqrt{5}}{6}+\frac{5}{6\sqrt{5}}=\frac{\sqrt{5}}{3},\qquad
\frac{\sqrt{5}/6}{Z_1}=\frac12,\qquad
\frac{1/(6\sqrt{5})}{Z_1}=\frac1{10}.
$$

**Round 2 denominator (slides 11–12).** The old rule still misses C (weight $0.50$), whereas the alternative misses D (weight $0.10$). For the latter use $\alpha_2=\tfrac12\ln[(1-0.10)/0.10]=\ln 3$. D's raw amount is $0.10(3)=0.30$. The other five rows carry $0.90$ before reweighting, so their new raw sum is $0.90/3=0.30$. Divide by their common total $Z_2=0.60$: D gets $0.30/0.60=1/2$; C gets $(0.50/3)/0.60=5/18$; each of A, B, E and F gets $(0.10/3)/0.60=1/18$. Check $1/2+5/18+4(1/18)=1$.

**Loss versus accuracy (slides 13–14).** The new mean exponential loss equals the old mean times the normaliser because the old weights are proportional to the old row losses. Thus $\bar L_2=\bar L_1Z_2\approx0.74536(0.60)=0.44721$, while hard accuracy remains $5/6$. The identity refers to the fitting rows, not a held-out sample.

## 3. Squared loss: a recovery tree changes its second split (slides 21–30)

Use current estimate $F_i$, outcome $y_i$ and half squared loss $\ell_i=(y_i-F_i)^2/2$. Then $g_i=\partial\ell_i/\partial F_i=F_i-y_i$. The learner fits the negative gradient $r_i=-g_i=y_i-F_i$. Under squared loss, the optimum update in a fixed leaf is the mean of its $r_i$ values. Shrinkage $\eta$ multiplies the tree update before adding it to $F$.

For the leaf, minimise $\tfrac12\sum_i(r_i-c)^2$ over its common correction $c$. Its derivative is $n c-\sum_i r_i$. Setting it to zero gives $c=\sum_i r_i/n$; the second derivative is $n>0$. The same argument with $y_i$ in place of $r_i$ gives the best constant on slide 22.

All monetary quantities in the table are in thousands of euros; the two flags exist at the scoring date.

| Account | Prior contact? | Payment plan? | Actual (€k) | Residual at start | Round 1 forecast | New residual | Round 2 forecast |
|---|---|---|---:|---:|---:|---:|---:|
| A | No | No | 2 | −4 | 3.75 | −1.75 | 3.00 |
| B | No | Yes | 4 | −2 | 3.75 | +0.25 | 4.50 |
| C | Yes | No | 8 | +2 | 8.25 | −0.25 | 7.50 |
| D | Yes | Yes | 10 | +4 | 8.25 | +1.75 | 9.00 |

Round 1 starts at the mean forecast €6k. The split on contact gives leaf means −3 for A/B and +3 for C/D, and an unshrunk residual SSE of 4. The split on a prior plan gives means −1 for A/C and +1 for B/D, and SSE 36. Contact wins. Applying $\eta=0.75$ produces forecasts 3.75 and 8.25. At round 2, contact now gives unshrunk SSE 4, while plan gives SSE 2.25 and wins. Round 2's unshrunk plan corrections are −1 and +1. Account B follows the no-contact leaf then the plan leaf: $6+0.75(-3)+0.75(+1)=4.50$. Actual fit MSE is 10, 1.5625 and 0.625 at rounds 0, 1 and 2 respectively. Reducing learning rate to 0.50 changes round 2's target residuals and makes contact win again.

**What makes 2.25 smaller than 4? (slide 27)** Updated residuals are on slide 26. The contact left leaf has mean $(-1.75+0.25)/2=-0.75$. Subtract it from both residuals: $-1.75-(-0.75)=-1$, $0.25-(-0.75)=+1$. Their two squares total 2; the right leaf also totals 2. The no-plan leaf has mean $(-1.75-0.25)/2=-1$. The adjusted residuals are $-0.75,+0.75$, yielding $0.5625+0.5625=1.125$. The with-plan leaf also contributes $1.125$, so its total is 2.25. The tree is selected before applying the learning rate.

## 4. Binary log loss and regularised Newton updates (slides 34–64)

Let $F_i$ be current log odds for default and $\sigma$ the sigmoid. For $y_i\in\{0,1\}$, define

$$
p_i = \sigma(F_i) = \frac{1}{1+\exp(-F_i)},\qquad
\ell_i = \ln(1+\exp F_i)-y_iF_i.
$$

Differentiating yields $g_i=p_i-y_i$ and $h_i=p_i(1-p_i)$. The unweighted constant intercept satisfies $\sum_i g_i=0$, so its probability is the fit event share. The gradient uses the opposite sign of the pseudo-residual: $r_i=y_i-p_i$. The loss is measured using natural logs.

To reproduce the derivative on slide 34: $\partial_F\ln(1+\exp F)=\exp(F)/(1+\exp(F))=p$, and $\partial_F(-yF)=-y$ for a fixed observed label. Differentiating $p=(1+\exp[-F])^{-1}$ on slide 35 gives

$$
\frac{\partial p}{\partial F}
=\frac{\exp(-F)}{[1+\exp(-F)]^2}
=p(1-p).
$$

The factors are $1/[1+\exp(-F)]$ and $\exp(-F)/[1+\exp(-F)]$. For a default at $p=0.25$ (slide 3), these give $g=-0.75$ and $h=0.1875$. At the illustrative change $w=0.40$ (slide 4), the quadratic change is $-0.75(0.40)+\tfrac12(0.1875)(0.40)^2=-0.285$, close to the exact log loss change $-0.2840$ (slide 44).

Let $f(x_i)=w_j$ for rows assigned to leaf $j$, $G_j=\sum_{i\in j}g_i$, $H_j=\sum_{i\in j}h_i$, $\lambda\ge 0$ the squared leaf penalty and $\gamma\ge 0$ the cost per leaf. Taylor expansion, ignoring constants, gives for leaf $j$

$$
J_j(w_j) = G_jw_j+\tfrac12(H_j+\lambda)w_j^2+\gamma,\qquad
w_j^*=-\frac{G_j}{H_j+\lambda}.
$$

For $H_j+\lambda>0$, the derivative vanishes there and the curvature is positive. Let $D=H_j+\lambda$. The substitution on slide 49 is $G_j(-G_j/D)+\tfrac12D(-G_j/D)^2+\gamma=-G_j^2/D+\tfrac12G_j^2/D+\gamma$. This leaves $J_j(w_j^*)=-\tfrac12G_j^2/(H_j+\lambda)+\gamma$. The unsplit parent $P$ pays one $\gamma$, and its two children $L,R$ pay $2\gamma$. Subtracting the two optimised child objectives from the optimised parent objective yields the approximate improvement

$$
\mathrm{Gain} = \tfrac12\left(
\frac{G_L^2}{H_L+\lambda} + \frac{G_R^2}{H_R+\lambda}
- \frac{G_P^2}{H_P+\lambda}\right)-\gamma .
$$

The eight-account toy begins at $p_0=3/8=0.375$ and $F_0=\ln(3/5)=-0.51083$. The per-row gradient is 0.375 for non-defaults and −0.625 for defaults. Every row has $h=0.234375$.

| Candidate | Left defaults / rows | Right defaults / rows | $G_L$ | $G_R$ | $H_L=H_R$ | Gain at $\lambda=1,\ \gamma=0.1$ |
|---|---:|---:|---:|---:|---:|---:|
| A | 0/4 | 3/4 | +1.50 | −1.50 | 0.9375 | 1.06129 |
| B | 1/4 | 2/4 | +0.50 | −0.50 | 0.9375 | 0.02903 |

The parent has $G_P=0$. For A, $w_L^*=-1.50/1.9375=-0.77419$ and $w_R^*=+0.77419$. The split passes a minimum child curvature of 0.90 but fails a minimum of 0.95. With $\eta=0.30$, the updated scores are −0.74308 and −0.27857, so the probabilities are 0.32233 and 0.43080. Exact mean log loss drops from 0.66156 to 0.58078 across these eight toy accounts. The approximate objective gain is not the same quantity as the observed change in mean log loss after shrinkage.

When one extra default case has no delay value and the starting margin stays fixed, it contributes $g=-0.625$, $h=0.234375$. The parent changes to $G=-0.625$ and $H=2.109375$. Add these row derivatives to the left child for one trial and the right for the other. The child-gradient pairs are $(0.875,-1.5)$ and $(1.5,-2.125)$ respectively. The adjusted gains, after the same parent term and penalty, are 0.59409 and 1.45740. The new missing value follows the second direction at scoring without revealing an outcome.

With an additional absolute-value penalty $\alpha |w|$, the optimum is

$$
w^*=-\frac{\mathrm{sign}(G)\max(|G|-\alpha,0)}{H+\lambda}.
$$

At $\alpha=0.60$, a candidate-B leaf with $|G|=0.50$ can contribute zero. For a candidate-A leaf with $G=1.50$, the same penalty yields $w^*=-0.90/1.9375$.

## 5. Reconstructing an actual one-tree fit

The separate XGBoost audit uses all 18,000 fit accounts, pins $p_0=3,982/18,000$, sets $\eta=.30$, $\lambda=1$, $\gamma=0$ and fits one depth-one tree. The model dump chooses September repayment status strictly below 2 as its left rule.

| Branch | Fit rows $n$ | Observed defaults $d$ | Observed share | $G$ | $H$ | Stored margin change | Assigned PD |
|---|---:|---:|---:|---:|---:|---:|---:|
| Status < 2 | 16,131 | 2,681 | 16.62% | +887.536 | 2,779.096 | −0.095774 | 20.52% |
| Status ≥ 2 | 1,869 | 1,301 | 69.61% | −887.536 | 321.997 | +0.824345 | 39.31% |

Each child has $G=np_0-d$ and $H=np_0(1-p_0)$ at the pinned intercept. The shape's full tree output is scaled before storage: $\Delta F=-\eta G/(H+\lambda)$. To verify the right branch, substitute $-\eta(-887.536)/(321.997+1)=+0.824345$ to rounding. The assigned probability is the sigmoid of $\ln[p_0/(1-p_0)]+\Delta F$. It differs from $d/n$, as the left and right visible values illustrate. The notebook asserts equality with model-dump outputs and fitted predictions within numerical tolerance. This audit model is separate from the tuned many-tree benchmark.

## 6. Binned cuts, ordered categories and weighted probabilities

- **Histogram split:** order four bins with $(G,H)$ values $(0.75,0.46875)$, $(0.75,0.46875)$, $(-0.25,0.46875)$, $(-1.25,0.46875)$. To test the cut after bin 2, sum the first two and subtract from parent totals for the right. The result is candidate A. Cut locations cannot go inside a bin.
- **Ordered category statistic:** use $(s+a p_0)/(n+a)$ with $s$ prior events and $n$ prior rows in the category. If $a=2$, $p_0=.25$ and the previous two outcomes are 1 and 0, encode the third row as $(1+.5)/(2+2)=.375$ before reading its outcome. A permutation is an internal training device, not a substitute for time-based validation.
- **Class weighting:** for a homogeneous group with event probability $p$, positive-class weight $w_1$ and negative-class weight $w_0$, minimising expected weighted log loss gives $q^*=w_1p/[w_1p+w_0(1-p)]$. If $p=.10$, $w_1=3$, $w_0=1$, the optimum under the weighted objective is .25. Raw weighted model outputs need calibration checks for the original population.

## Sources

- [Freund and Schapire, A decision-theoretic generalization of on-line learning and an application to boosting (1997)](https://doi.org/10.1006/jcss.1997.1504)
- [Friedman, Greedy function approximation: A gradient boosting machine (2001)](https://doi.org/10.1214/aos/1013203451)
- [Chen and Guestrin, XGBoost (2016)](https://doi.org/10.1145/2939672.2939785) and the [XGBoost objective derivation](https://xgboost.readthedocs.io/en/stable/tutorials/model.html)
- [Ke et al., LightGBM (2017)](https://papers.neurips.cc/paper/2017/hash/6449f44a102fde848669bdd9eb6b76fa-Abstract.html)
- [Prokhorenkova et al., CatBoost (2018)](https://proceedings.neurips.cc/paper/2018/hash/14491b756b3a51daac41c24863285549-Abstract.html)

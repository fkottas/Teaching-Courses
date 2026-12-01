# Boosting: worked calculations and model choice

Lecture 7 · Machine Learning in Finance · 9 December 2026

The account numbers on the slides are deliberately small enough to check by hand. Start with slides 3–12 and the main mathematics notes if you are new to model scores or weight updates. The final section of the notebook reruns the extensions below, then evaluates a simulated categorical feature. These examples are not claims about comparative model performance.

## Slides 18–20 · AdaBoost: where the weight goes

For binary labels and votes coded as $-1$ or $+1$, let $\epsilon$ be the total current weight of the wrong predictions. One full AdaBoost round gives its weak rule the vote $\alpha=\tfrac12\ln[(1-\epsilon)/\epsilon]$. A correct row's weight is multiplied by $e^{-\alpha}$; a wrong row's by $e^{\alpha}$. Before normalisation, the two group masses are equal:

$$
(1-\epsilon)e^{-\alpha}
=\epsilon e^{\alpha}
=\sqrt{\epsilon(1-\epsilon)}.
$$

For one wrong prediction among 100 equally weighted rows, $\epsilon=0.01$ and $\alpha=2.2976$. The sole wrong row has raw weight $0.00995$ after multiplying by $e^{\alpha}$; the 99 correct rows jointly have raw weight $0.00995$. After dividing by their sum, the sole wrong row carries **50%** of the next round's weight. This is the full unshrunk binary update with a positive vote. Check whether a repeatedly missed row is a genuine hard case or a label error.

For the discrete multiclass variant SAMME, with $K$ distinct classes, $y_i$ the true class and $h_i$ the weak rule's predicted class:

$$
\alpha=\ln\!\frac{1-\epsilon}{\epsilon}+\ln(K-1), \qquad
w_i^{\,\mathrm{new}}=\frac{w_i e^{\alpha\,\mathbf 1[y_i\ne h_i]}}{Z}.
$$

$w_i$ is row $i$'s current weight, $\mathbf 1[\cdot]$ is 1 for a true condition and 0 otherwise, and $Z$ is the sum of multiplied weights. In the three-class delinquency diagram, rows D and F are wrong and A, B, C and E are right. The equal starting weights give $\epsilon=2/6$, below the weak-rule boundary $1-1/3$. Thus $\alpha=\ln 4$ and $Z=(4+4+1+1+1+1)/6=2$. Each wrong row moves from $1/6$ to $1/3$; each correct row to $1/12$. This loss treats the classes as distinct, not as ordered stages with different costs.

## Slide 33 · A recovery quantile

Let $y$ be the realised recovery in thousands of euros, $q$ the prediction, and $\tau=0.75$ the desired quantile. Quantile loss charges $0.75$ for an underestimate of €1,000, and $0.25$ for an overestimate of €1,000, in these units:

$$
L_\tau(y,q)=(y-q)\bigl(\tau-\mathbf 1[y<q]\bigr).
$$

| Candidate $q$ | Actual 2 | Actual 3 | Actual 6 | Actual 7 | Actual 12 | Total |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 1.00 | 0.75 | 0.00 | 0.75 | 4.50 | 7.00 |
| 7 | 1.25 | 1.00 | 0.25 | 0.00 | 3.75 | **6.25** |
| 12 | 2.50 | 2.25 | 1.50 | 1.25 | 0.00 | 7.50 |

Just below 7, there are three realised values below the prediction and two above it, so increasing $q$ changes total loss at a rate of $3(0.25)-2(0.75)=-0.75$. Just above 7 the rate is $4(0.25)-0.75=0.25$. The sign change gives the loss-minimising value $q=7$ in this leaf. A fitted 75th percentile does not guarantee 75% coverage in the future; measure it on later cohorts.

## Slides 42–43 · Fit the tree first; then set the leaf update

Use the eight-account diagram at the 50% utilisation cut. The current probability is $p_0=3/8$, so the common log-odds score is $F_0=\ln[p_0/(1-p_0)]=-0.5108$. The observed default flag is $y_i$. Binary log loss has derivative $p_0-y_i$ with respect to the score, so the tree can be fit to its negative, $r_i=y_i-p_0$.

| Child, account IDs | Defaults / rows | Mean negative gradient | Exact unpenalised leaf step $\rho$ | New PD, with $\eta=0.30$ |
|---|---:|---:|---:|---:|
| Left: A, B, C, E | 1 / 4 | $[3(-0.375)+0.625]/4=-0.125$ | $-1.0986-F_0=-0.5878$ | 33.47% |
| Right: D, F, G, H | 2 / 4 | $[2(-0.375)+2(0.625)]/4=+0.125$ | $0-F_0=+0.5108$ | 41.15% |

The mean negative gradient is the prediction of the residual tree. Once the leaf is fixed, an exact step for log loss solves $n\,\sigma(F_0+\rho)-d=0$, since each of the $n$ rows begins at $F_0$ and $d$ rows default. Here $\sigma(F)=1/(1+e^{-F})$, $\rho=\ln[d/(n-d)]-F_0$, and the shrunken update gives probability $\sigma(F_0+\eta\rho)$. With unequal current scores, solve $\sum_i\sigma(F_i+\rho)=d$ for that leaf. For a pure leaf the unpenalised solution runs to infinity; implementations approximate, regularise or constrain the update. Do not substitute the residual mean for the exact log-odds change.

## Slides 59–64 · A genuine later-round split, from account to probability

For logistic loss in a later boosting round, $p_i$ is a row's current fitted probability, $y_i$ is its observed outcome (1 = default), $g_i=p_i-y_i$ is the first derivative with respect to its score, and $h_i=p_i(1-p_i)$ is the second derivative.

| Account | Utilisation | $p_i$ | $y_i$ | $g_i$ | $h_i$ |
|---|---:|---:|---:|---:|---:|
| A | 20% | 0.20 | 0 | +0.20 | 0.16 |
| B | 42% | 0.30 | 0 | +0.30 | 0.21 |
| E | 55% | 0.40 | 0 | +0.40 | 0.24 |
| C | 70% | 0.10 | 1 | −0.90 | 0.09 |
| D | 83% | 0.60 | 1 | −0.40 | 0.24 |
| F | 92% | 0.50 | 1 | −0.50 | 0.25 |

For any node, add its $g_i$ values to get $G$ and its $h_i$ values to get $H$. A local quadratic approximation plus a penalty $\lambda w^2/2$ for the leaf update $w$ gives $Gw+(H+\lambda)w^2/2$. Setting its derivative to zero yields $w^*=-G/(H+\lambda)$, so the reduction relative to zero update is $S/2$, where $S=G^2/(H+\lambda)$. To split, compare the reductions from the two children with the reduction from keeping the parent:

$$
\mathrm{Gain}=\tfrac12(S_L+S_R-S_P)-\gamma.
$$

$L,R,P$ denote left, right and parent; $\gamma$ is the cost of adding one leaf. Here $\lambda=1$, $\gamma=0.10$, and the parent has $G=-0.90$, $H=1.19$ and $S=0.3699$.

| Cut and child IDs | Left $(G,H)$ | Right $(G,H)$ | Gain |
|---|---:|---:|---:|
| 50%: AB / CDEF | $(0.50,0.37)$ | $(-1.40,0.82)$ | $0.3448$ |
| 65%: ABE / CDF | $(0.90,0.61)$ | $(-1.80,0.58)$ | $\tfrac12(0.5031+2.0506-0.3699)-0.10=0.9919$ |
| 75%: ABCE / DF | $(0,0.70)$ | $(-0.90,0.49)$ | $\tfrac12(0+0.5436-0.3699)-0.10=-0.0131$ |

At 75%, forgetting the parent contribution makes the gain look like $0.1718$. The parent term is the same for all candidate cuts at this node, so it changes acceptance, not their order. These are three illustrative cuts, not the only possible thresholds.

**Follow account C.** C has 70% utilisation, so at a 65% cut it goes right, with D and F. Its original score is $\ln(0.1/0.9)=-2.1972$. Its leaf contributes $-(-1.80)/(0.58+1)=1.1392$ before shrinkage. The updated score is $-2.1972+0.30(1.1392)=-1.8555$, so the PD is 13.52%, compared with 11.17% if the unsplit parent had provided the update. The 1.1392 is in **log-odds**, not percentage points. The observed label was needed to fit the tree, not to route an account through it.

**Class weighting (slide 63).** Row weight multiplies both derivatives, not just the first. Take two non-defaults and one default with $p=0.20$ each. Under unit weights, $G=2(0.20)-0.80=-0.40$ and $H=3(0.16)=0.48$. Giving the default weight 4 gives $G=2(0.20)-4(0.80)=-2.80$ and $H=(2+4)(0.16)=0.96$. At $\lambda=1$, the unweighted and weighted leaf updates are $0.40/1.48\approx0.2703$ and $2.80/1.96\approx1.4286$. This example uses $\eta=0.20$. Add $0.20w^*$ to $\ln(0.20/0.80)$ to get scores $-1.3322$ and $-1.1006$. The sigmoid gives 20.88% and 24.96%, respectively. Check calibration on unweighted held-out data if the aim is an observed-frequency PD.

**Monotone rule.** A loan variable with an approved non-decreasing risk constraint cannot use an update that lowers the fitted score as that variable rises, with other inputs fixed. In the toy example the low/high groups have 4/4 and 1/4 defaults; all eight rows start at $p=0.50$. Their $(G,H)$ are $(-2,1)$ and $(+1,1)$. Raw gain is $0.9833$, yet their updated PDs, 57.44% and 46.26%, reverse the required order. Unconstrained gain is not sufficient to approve the split. How an implementation enforces that condition depends on its algorithm.

## Slides 75–76 · Bins and leaf-wise growth

The coarse histogram groups AB, EC, DF with contributions $(0.50,0.37)$, $(-0.50,0.33)$ and $(-0.90,0.49)$. That grid lets 50% and 75% compete, but it puts E (55%) and C (70%) in the same bin, so it cannot express 65%. The best available gain is $0.3448$, below $0.9919$ on the finer grid. Binning does not make a model worse automatically; this example shows exactly what information a coarser grid can hide.

In the growth diagram, terminal node A would split two eight-row children with 3 and 5 defaults, all starting at $p=0.50$. They give $(G,H)=(+1,2),(-1,2)$ and the parent has $G=0$. Its best displayed gain is $\tfrac12(1/3+1/3)-0.10=0.2333$. Terminal node B offers $0.9919$ from the six-row calculation. A best-first search grows B if both are eligible, even when B is deeper. Check minimum leaf support, maximum leaves and out-of-time loss rather than assuming deeper leaves are always better. This uses the same teaching objective to compare two regions; it is not a printed gain from a fitted LightGBM tree.

## Slides 84–85 · Categories with little history

Let $n$ be the number of earlier fitting rows with the category and $s$ how many of those are events. With prior event rate $p_0=0.25$ and prior strength $a=2$, the illustrative smoothed frequency is

$$
c=\frac{s+a p_0}{n+a}.
$$

An unseen group has $n=0$, hence $c=0.2500$. A group with $1/2$ earlier events has $c=1.50/4=0.3750$; a group with $10/20$ has $c=10.50/22=0.4773$. Both observed frequencies are 50%, but the group with more history moves further from the prior. This illustrates ordered target statistics; it does not reproduce every CatBoost category transformation. “Earlier” here means earlier in the permitted fitting order; never use evaluation outcomes to compute features.

The notebook fits CatBoost twice to the same 6,000 simulated observations with fixed settings, once with just numeric features and once adding merchant group. Evaluation is the same simulated next batch:

| Evaluation subset | Rows | Events | Numeric log loss | Numeric + group log loss |
|---|---:|---:|---:|---:|
| Seen merchant group | 2,006 | 471 | 0.5383 | **0.4599** |
| New merchant group | 394 | 78 | **0.4966** | 0.5244 |
| All next-batch rows | 2,400 | 549 | 0.5314 | **0.4705** |

Overall loss is the row-weighted mean: $[2006(0.459930)+394(0.524376)]/2400=0.4705$ for the group model. It can improve overall even while deteriorating on first-seen merchants. This is one controlled feature ablation, not a comparison between libraries.

## Slides 88–90 · Which model belongs on the shortlist?

| Candidate | Try it when… | What to verify |
|---|---|---|
| **AdaBoost** | You want a compact weak-rule baseline for a well-labelled binary review or classification task; sequential weighting targets earlier errors. | Check whether reweighted extremes are genuine, whether the label is noisy, and whether predicted probabilities are calibrated. Consider SAMME only if the multiclass loss matches the task. |
| **Classic gradient-boosted trees** | You have a modest tabular sample or need to teach objective-specific updates, such as median or upper-quantile recovery. | Choose the loss for the decision, and test later-cohort calibration or quantile coverage. Competing libraries may implement the same objective too. |
| **Histogram gradient boosting** | Repeated split searches dominate runtime on a large tabular portfolio; aggregating candidate splits in bins can save time. | Test bin resolution, missing-value behaviour and loss by segment. Useful thresholds can disappear on a coarse grid. |
| **XGBoost** | You need a regularised, flexible credit-risk challenger with requirements such as accepted monotone directions. | Set leaf support, shrinkage and early stopping on validation; inspect monotonicity, calibration and forward-cohort behaviour. |
| **LightGBM** | Repeated fits on large sparse transaction or lending tables make training speed a priority; best-first growth can exploit strong local splits. | Compare runtime on the same hardware and validation scheme. Put bounds on leaves and minimum support, and check small or young segments. |
| **CatBoost** | Merchant, product or other categorical identifiers matter and the category history that will be available at scoring time is well defined. | Separate seen/rare/new groups, use time-safe splits, and audit data unavailable at the scoring timestamp. |

Compare models with the same features available at scoring time, target horizon, validation cohorts and review capacity. In the illustrated deployment gate, the 95th-percentile scoring latency must be at most 20 ms: at least 95% of requests must finish within the approved limit. The hypothetical tuples (validation log loss, latency) are $(0.456,9\,\mathrm{ms})$, $(0.452,12\,\mathrm{ms})$ and $(0.447,32\,\mathrm{ms})$ for histogram GBDT, LightGBM and CatBoost respectively. The last is ineligible; of the two eligible choices, LightGBM has the lower validation loss by $0.004$. These timings are not measurements or software claims.

Establish constraints before looking at the final test period. A higher overall ranking metric is not sufficient if a required segment, probability-quality or latency check fails. Conversely, clearing a toy gate does not show a statistically reliable or financially valuable improvement. The weekly assignment is the only unsolved task.

### Sources

- [AdaBoost: Freund and Schapire (1997)](https://doi.org/10.1006/jcss.1997.1504); [multiclass AdaBoost: Zhu et al. (2009)](https://doi.org/10.4310/SII.2009.v2.n3.a8)
- [Gradient boosting: Friedman (2001)](https://doi.org/10.1214/aos/1013203451); [scikit-learn gradient boosting guide](https://scikit-learn.org/stable/modules/ensemble.html#gradient-boosting)
- [XGBoost derivation](https://xgboost.readthedocs.io/en/stable/tutorials/model.html); [XGBoost monotonic constraints](https://xgboost.readthedocs.io/en/stable/tutorials/monotonic.html)
- [LightGBM features](https://lightgbm.readthedocs.io/en/stable/Features.html); [CatBoost paper](https://proceedings.neurips.cc/paper/2018/hash/14491b756b3a51daac41c24863285549-Abstract.html); [CatBoost category transformations](https://catboost.ai/en/docs/concepts/algorithm-main-stages_cat-to-numberic)

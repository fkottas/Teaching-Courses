# Lecture 08 · Classifiers and comparison mathematics

The hand calculations below use toy inputs. The repeated cross-validation results use the supplied 30,000-account UCI teaching extract. Neither a toy threshold nor an observed historical score is a lending policy. [Slide_Equations.md](slide_equations.md) includes the editable LaTeX source of the displayed formulas.

## 1. KNN: from units to a decision

For feature $j$, let $\widehat\mu_j$ and $\widehat s_j$ be the mean and scale fitted to eligible training rows. Write $z_{ij}=(x_{ij}-\widehat\mu_j)/\widehat s_j$. The same mean cancels in $z_{ij}-z_{qj}=(x_{ij}-x_{qj})/\widehat s_j$. In $D$ dimensions the Minkowski metric is

$$
d_p(i,q)=\Bigg(\sum_{j=1}^{D}|z_{ij}-z_{qj}|^p\Bigg)^{1/p},\qquad p\ge1.
$$

$p=1$ gives Manhattan distance and $p=2$ gives Euclidean distance. For query $q=(1,0.50)$ and scales $(1,0.25)$:

| Row | Raw inputs | Scaled row minus query | Euclidean distance | Event |
|---|---|---|---:|---:|
| A | $(1,0.35)$ | $(0,-0.60)$ | $0.6000$ | 0 |
| B | $(2,0.55)$ | $(1,0.20)$ | $\sqrt{1.04}=1.0198$ | 1 |
| C | $(0,0.40)$ | $(-1,-0.40)$ | $\sqrt{1.16}=1.0770$ | 0 |
| D | $(3,0.85)$ | $(2,1.40)$ | $\sqrt{5.96}=2.4413$ | 1 |

Let $\mathcal N_k(q)$ be the set of $k$ nearest rows. With $k=3$, $A,B,C$ vote and the uniform estimate is $(0+1+0)/3$. If the toy cutoff is $0.40$, the hard prediction is zero. Inverse-distance weighting uses

$$
\widehat p_w(q)=\sum_{i\in\mathcal N_k(q)}\widetilde w_i y_i,\qquad
\widetilde w_i=\frac{1/d_i}{\sum_{r\in\mathcal N_k(q)}1/d_r}.
$$

For these three distances the unnormalised weights are approximately $1.667,0.981,0.928$. Only B defaults. With exact distances $\widehat p_w\approx0.2742$. At zero distance, specify a convention rather than dividing by zero, e.g. average only exact matches. A change of metric can reverse a vote: for offsets $u=(1.1,0)$ and $v=(0.7,0.7)$, $d_1(u)=1.1<1.4=d_1(v)$ but $d_2(u)=1.1>\sqrt{0.98}=d_2(v)$.

Conditional on the neighbour locations and with independent labels in a working model, $\mathrm{Var}(\widehat p_w)=\sum_i\widetilde w_i^2 p_i(1-p_i)$. If the local probabilities are nearly equal, this is approximately $p(1-p)/k_{\mathrm{eff}}$ with $k_{\mathrm{eff}}=1/\sum_i\widetilde w_i^2$. Large $k$ or more uniform weights can reduce variability but may average across a boundary and increase bias.

With $q_{\mathrm{ev}}$ events in $k$ neighbours, a Beta$(a,b)$ working prior yields posterior density proportional to $p^{q_{\mathrm{ev}}+a-1}(1-p)^{k-q_{\mathrm{ev}}+b-1}$. Its mean is $(q_{\mathrm{ev}}+a)/(k+a+b)$. Thus $1/3$ becomes $2/5$ at $a=b=1$. The credit comparison sets $k=101$ and calculates $(q_{\mathrm{ev}}+1)/103$. Smoothing a local estimate does not establish that the neighbour labels are independent or that the resulting probabilities are calibrated.

Nearest centroid instead picks the class minimising $\lVert x-\widehat\mu_c\rVert_2^2$. With means $(0,1)$ and $(2,3)$, query $(1,2.6)$ is at squared distances $3.56$ and $1.16$. The default centroid wins. This geometric comparison coincides with the Gaussian Bayes class rule when priors are equal and both classes have one common isotropic covariance.

## 2. SVM: margin, loss, dual and probability

Use outcome signs $y_i\in\{-1,+1\}$. The linear score is $f(x)=w^{\mathsf T}x+b$. For $w\ne0$, let $x_\perp=x-f(x)w/\lVert w\rVert_2^2$. Since $w^{\mathsf T}x_\perp+b=0$, $x_\perp$ lies on the boundary. The signed distance is $f(x)/\lVert w\rVert_2$; the perpendicular gap between the parallel planes $f(x)=\pm1$ is $2/\lVert w\rVert_2$. With $w=(0.8,0.6)$, $b=-1$ and $x=(1,0.7)$, the score and signed distance are both $0.22$.

The standard soft-margin SVC solves

$$
\min_{w,b,\xi}\;\tfrac12\lVert w\rVert_2^2+C\sum_i\xi_i,\qquad
y_i f(x_i)\ge1-\xi_i,\quad \xi_i\ge0.
$$

For fixed $w,b$, the smallest feasible slack is $\xi_i=\max(0,1-y_i f(x_i))$. For margins $(1.4,0.22,-0.35)$, hinge losses are $(0,0.78,1.35)$ and squared hinge losses are $(0,0.6084,1.8225)$. A point with a correct sign but $0<y_i f(x_i)<1$ still incurs loss. With two fixed candidates $J_A=0.50+1.6C$ versus $J_B=1.62+0.6C$, $A$ wins for $C<1.12$ and $B$ wins for $C>1.12$. This is a comparison of two illustrative objectives, not the solution to a particular fitted dataset.

### Derivation of the ordinary-hinge dual

Write $\phi_i=\phi(x_i)$ and give the constraints nonnegative multipliers $\alpha_i$ and $\beta_i$:

$$
\mathcal L=\tfrac12\lVert w\rVert_2^2+C\sum_i\xi_i
-\sum_i\alpha_i[y_i(w^{\mathsf T}\phi_i+b)-1+\xi_i]
-\sum_i\beta_i\xi_i.
$$

Stationarity in $w$, $b$ and $\xi_i$ yields

$$
w=\sum_i\alpha_i y_i\phi_i,\qquad \sum_i\alpha_i y_i=0,\qquad C-\alpha_i-\beta_i=0.
$$

Nonnegative $\beta_i$ implies $0\le\alpha_i\le C$. Eliminating the primal parameters gives the dual objective:

$$
\max_\alpha\left\{\sum_i\alpha_i-\tfrac12\sum_i\sum_j\alpha_i\alpha_j y_i y_j K(x_i,x_j)\right\},
\qquad K(x_i,x_j)=\phi_i^{\mathsf T}\phi_j.
$$

The notation $\max_\alpha$ here includes the equality and box constraints just derived. Complementary slackness implies $y_if(x_i)=1$ when $0<\alpha_i<C$. An observation with $\alpha_i=0$ makes no direct contribution to $f(x)=b+\sum_i \alpha_i y_iK(x_i,x)$. For two support vectors with equal $\alpha=0.75$, signs $+1,-1$, similarities $0.65,0.30$ and $b=0.05$, the score is $0.3125$.

For RBF, $K_\gamma(x,z)=\exp[-\gamma\lVert x-z\rVert_2^2]$. If $x-z=(1,0.8)$ then the squared distance is $1.64$. Changing $\gamma$ from $0.5$ to $2$ changes similarity from about $0.4404$ to $0.0376$. The NumPy/scikit-learn lab draws landmarks from training rows and uses a Nyström approximation with $M=64$, conceptually $\Phi_M(X)=K(X,Z)[K(Z,Z)]^{\dagger/2}$. The fitted feature-map pipeline uses a linear SVM with **squared** hinge, not an exact RBF SVC fit. The classic dual above belongs to the **ordinary** hinge case.

A separate sigmoid calibration map $p(x)=[1+\exp(-(a f(x)+b_c))]^{-1}$ estimates probability using predictions from training-internal validation folds. For $x=(1,0.50)$ and the same $w,b$ above, $f=0.10$. With illustrative $a=1.5,b_c=-1.2$, the logit is $-1.05$ and $\widehat p\approx0.2592$. An SVM's score or kernel similarity alone has no probability interpretation.

## 3. Bayesian classification: posterior, likelihoods and action

For fraud $F$ and an alert $A$, using $\pi=\Pr(F)$, sensitivity $s=\Pr(A\mid F)$ and false-positive rate $u=\Pr(A\mid F^c)$,

$$
\Pr(F\mid A)=\frac{\pi s}{\pi s+(1-\pi)u},\qquad
\frac{\Pr(F\mid A)}{\Pr(F^c\mid A)}=\frac{\pi}{1-\pi}\frac{s}{u}.
$$

At $(\pi,s,u)=(0.05,0.80,0.10)$, there are 40 true alerts and 95 false alerts in the toy batch of 1,000. The posterior is $40/135=29.63\%$. The likelihood ratio is $8$. Lowering the prior to $0.005$ with the same likelihoods gives $8/(199+8)=3.86\%$. Doubling an exactly copied signal incorrectly squares its ratio: $64/(19+64)=77.11\%$, although a copy supplies no new information.

If review costs $C_{\mathrm{FP}}$ only when the transaction is legitimate and missing fraud costs $C_{\mathrm{FN}}$, conditional risks are $(1-p)C_{\mathrm{FP}}$ and $pC_{\mathrm{FN}}$. A lower-risk review action is preferred if $p>C_{\mathrm{FP}}/(C_{\mathrm{FP}}+C_{\mathrm{FN}})$. For $€60$, $€600$ and $p=40/135$, these are $9.09\%$, $€42.22$ review risk and $€177.78$ skip risk. All are illustrative and assume fixed costs and no throughput constraints.

### Bayes versus Naive Bayes

General Bayes classification uses $L_c(x)=\pi_c p(x\mid Y=c)$ and posterior $L_c(x)/\sum_dL_d(x)$. Naive Bayes models $p(x\mid Y=c)$ as a product of feature terms $g_{jc}(x_j)$. Under the factorisation, the log odds are

$$
\log\frac{L_1(x)}{L_0(x)}
=\log\frac{\pi_1}{\pi_0}+\sum_j\log\frac{g_{j1}(x_j)}{g_{j0}(x_j)}.
$$

Two known warning flags observed to be on give toy scores $0.20(0.60)(0.50)=0.060$ and $0.80(0.20)(0.25)=0.040$, hence a posterior of $60\%$. This assumes conditional independence within each class, not marginal independence. Some useful likelihoods are:

| Features | Likelihood contribution | Worked implication |
|---|---|---|
| Known binary flags | $\theta_{jc}^{x_j}(1-\theta_{jc})^{1-x_j}$ | $x_j=0$ contributes $\log(1-\theta_{jc})$. With 0 events in 10 observations, additive-one smoothing gives $\theta_{jc}=1/12$. |
| Token counts $n_j$ | Log odds add $n_j\log(\theta_{j1}/\theta_{j0})$. | Prior odds $1:4$, two tokens of ratio 6, one of ratio 2: odds 18 and posterior $18/19$. This is a document-class probability. |
| Continuous measurements | $\log g_{jc}(x_j)=-\tfrac12\log(2\pi\sigma_{jc}^2)-\tfrac12(x_j-\mu_{jc})^2/\sigma_{jc}^2$ | Gaussian NB estimates $\mu_{jc},\sigma_{jc}^2$ separately for each feature and class. |

For a one-feature Gaussian example, take means 0 and 2, both variances 1, and class prior $0.20$ for the event. If $\phi$ is the standard normal density, the log odds are

$$
\log\frac{0.20\,\phi(x-2)}{0.80\,\phi(x)}=-\log4-\tfrac12(x-2)^2+\tfrac12x^2=2x-2-\log4.
$$

The squared $x$ terms cancel, so the two weighted densities cross at $(2+\log4)/2=1.6931$. At $x=2$, the odds are $\exp(2-\log4)$ and the posterior is $64.88\%$. With correlated features, LDA/QDA instead use the full Gaussian class covariance, scoring

$$
\delta_c(x)=\log\pi_c-\tfrac12\log|\Sigma_c|
-\tfrac12(x-\mu_c)^{\mathsf T}\Sigma_c^{-1}(x-\mu_c).
$$

LDA shares $\Sigma_c=\Sigma$, so the common quadratic $x^{\mathsf T}\Sigma^{-1}x$ cancels and the boundary is linear. QDA uses separate covariances so that term does not generally cancel. A diagonal per-class covariance gives the Gaussian NB structure. Regularisation stabilises estimation; it does not guarantee a preferable out-of-sample model.

## 4. Other classifier rules and cross-fitted stacking

Binary logit and probit use $p=(1+\exp(-z))^{-1}$ and $p=\Phi(z)$ respectively. At $z=-0.275$, their fixed-score values are $43.17\%$ and $39.17\%$. Nominal softmax uses $p_c=\exp(z_c-h)/\sum_j\exp(z_j-h)$ with $h=\max_jz_j$ for stability. Ordinal proportional odds uses $F_k(x)=\mathrm{sigmoid}(\tau_k-z)$, with $\tau_1<\tau_2$; class probabilities are $F_1,F_2-F_1,1-F_2$.

A tree follows one path to an empirical class proportion. A random forest averages tree probabilities; logistic boosting adds score updates and applies one link. A Gaussian process classifier integrates over uncertain latent scores, and a neural classifier learns intermediate nonlinear transformations. These mechanisms and the synthetic decision pictures do not rank the methods on the real credit snapshot.

Inside each outer training set, use three **inner** folds to build a matrix $Z$ from the four base pipelines. For every $i$ and every base $j$, $Z_{ij}$ is predicted by a training-complement fit excluding $i$. Fit meta-logit

$$
\widehat p_{\mathrm{stack}}(x)=\mathrm{sigmoid}\Big(\beta_0+\sum_{j=1}^4\beta_j\widehat p_j(x)\Big).
$$

The fitted meta estimator uses training labels only. Refit the bases on all outer training rows and apply them to outer test features; the meta model combines those four forecasts without seeing outer test labels. If parameters are not fixed, nest tuning and calibration inside the appropriate training partitions. For toy inputs $(0.20,0.15,0.25,0.30)$, slopes $(0.7,1.1,0.8,1.3)$ and intercept $-1.50$, the score is $-0.605$ and probability $35.32\%$ versus $22.50\%$ under simple averaging.

## 5. Repeated CV and statistical comparison

The 30,000 UCI rows, of which 6,636 are events, form five different stratified five-fold partitions. Within each repeat every row is tested once; each individual fit trains on 24,000 and predicts on 6,000. There is **no permanent holdout**. Candidate pipelines, input fields and the primary log-loss metric are fixed for the lecture. The reported historical experiment is exploratory rather than a preregistered external validation.

For candidate $A$ and split $j$ with test rows $\mathcal T_j$,

$$
L_{A,j}=-\frac1{n_j}\sum_{i\in\mathcal T_j}
\Big[y_i\log p_{Ai}+(1-y_i)\log(1-p_{Ai})\Big],\qquad
d_j=L_{B,j}-L_{A,j}.
$$

Positive $d_j$ favours $A$. With $N=RK=25$, compute $\bar d=N^{-1}\sum_jd_j$ and $s_d^2=(N-1)^{-1}\sum_j(d_j-\bar d)^2$. Training sets overlap, so the independent-pair standard error $s_d/\sqrt N$ is not appropriate. The corrected repeated-CV calculation uses

$$
\widehat{\mathrm{SE}}_{\mathrm{cv}}=s_d\sqrt{\frac1N+\frac{n_{\mathrm{te}}}{n_{\mathrm{tr}}}}
=s_d\sqrt{0.29},\qquad
t=\frac{\bar d}{\widehat{\mathrm{SE}}_{\mathrm{cv}}},\qquad
p=2\Pr(T_{24}\ge|t|).
$$

This correction and t reference are approximate; do not infer assurance on a different population. For a toy mean gain $0.0030$ and $s_d=0.0050$, the naive SE is $0.00100$ ($t=3.00$, $p=0.0062$), but the corrected SE is $0.00269$ ($t=1.11$, $p=0.2762$).

Ten models produce $m=45$ two-sided tests. Sort raw p-values, multiply the $j$th by $m-j+1$, carry the cumulative maximum forward, cap at 1 and return to the original pair order:

$$
p^{\mathrm{Holm}}_{(i)}=\min\Big\{1,\max_{j\le i}(m-j+1)p_{(j)}\Big\}.
$$

For the toy raw p-values $(0.003,0.009,0.040,0.200)$ with $m=4$, the adjusted values are $(0.012,0.027,0.080,0.200)$. The first two pass the 5% family criterion. Holm is the testing rule. For reporting magnitudes, separate approximate simultaneous Bonferroni intervals use

$$
\bar d\ \pm\ t_{N-1,\,1-\alpha/(2m)}\widehat{\mathrm{SE}}_{\mathrm{cv}},\qquad \alpha=0.05.
$$

The $t$ quantile is 3.7033 at 24 df. A positive point effect with Holm-adjusted $p\le0.05$ supports A versus B on log loss in this design. A lower simultaneous bound above $0.002$ additionally supports a gain larger than this *illustrative* practical margin. A nonsignificant comparison is inconclusive, not proof of equivalence or non-inferiority.

### Executed example

Histogram GB had mean log loss $0.43748$, and Stack $0.44006$. The exact paired calculations yield $\bar d=0.00258005$, $s_d=0.00093724$, corrected SE $0.00050472$ and $t=5.11184$. Raw $p=0.0000313$ and Holm-adjusted $p=0.0004385$. The simultaneous 95% interval is $[0.0007109,0.0044492]$. It supports a difference in favour of Histogram GB; it does **not** show the improvement is greater than 0.002. Histogram GB has a supported win against each of the nine tested comparators on this historical log-loss task. Seven of the 45 model pairs remain inconclusive overall.

For KNN versus approximate RBF SVM, the observed gain for KNN is $0.0008610$, Holm-adjusted $p=1.000$, and the simultaneous interval is $[-0.0026496,0.0043716]$. The experiment cannot conclude which is superior. ROC-AUC, average precision and Brier are descriptive in this exercise; no claims of significance are made on them.

### What would support a broader claim?

Multiple independent datasets would supply dataset-level comparison blocks, not one block per fold. One can use the Friedman test followed by adjusted paired model contrasts at dataset level when assumptions are met. For repeated borrowers use grouped validation; for forecasting through time use forward, horizon-aware folds and dependence-aware inference. More random folds never substitute for a later cohort or a new dataset.

## Sources

- [Nadeau & Bengio, inference for the generalization error (2003)](https://doi.org/10.1023/A:1024068626366); [scikit-learn corrected comparison worked example](https://scikit-learn.org/stable/auto_examples/model_selection/plot_grid_search_stats.html).
- [Holm, a simple sequentially rejective multiple test procedure (1979)](https://doi.org/10.2307/4615733).
- [Bengio & Grandvalet, variance of k-fold cross-validation (2004)](https://jmlr.org/papers/v5/grandvalet04a.html); [Demšar, classifier comparison over datasets (2006)](https://jmlr.org/papers/v7/demsar06a.html).
- [scikit-learn neighbours](https://scikit-learn.org/stable/modules/neighbors.html), [SVM](https://scikit-learn.org/stable/modules/svm.html), [Naive Bayes](https://scikit-learn.org/stable/modules/naive_bayes.html), [LDA and QDA](https://scikit-learn.org/stable/modules/lda_qda.html).
- [UCI Default of Credit Card Clients](https://doi.org/10.24432/C55S3H); see the bundled data dictionary for extract and attribution.

# Lecture 08: Slide equations

Each equation is linked to its slide number and followed by the notation used on the slide. See [Mathematics](mathematics.md) for derivations.

## 6. Distance after fit-only standardisation

$$
\displaystyle z_{ij}=\frac{x_{ij}-\widehat\mu_j}{\widehat s_j},\qquad z_{ij}-z_{qj}=\frac{x_{ij}-x_{qj}}{\widehat s_j}
$$

- xᵢⱼ is feature j of training record i.
- The training mean is μ̂ⱼ and training scale is ŝⱼ.
- The subscript q identifies the query.

## 8. Euclidean and Manhattan distance

$$
\displaystyle d_p(i,q)=\Bigg(\sum_{j=1}^{D}\lvert z_{ij}-z_{qj}\rvert^p\Bigg)^{1/p},\quad p\ge 1
$$

- D is the number of features.
- p = 1 sums absolute differences.
- p = 2 takes the square root of the squared differences.

## 11. Uniform votes estimate local default risk

$$
\displaystyle \widehat p(q)=\frac{1}{k}\sum_{i\in \mathcal{N}_k(q)}y_i,\qquad \widehat y_q=\mathbf{1}\{\widehat p(q)\ge \tau\}
$$

- 𝒩ₖ(q) is the set of k closest training rows.
- yᵢ is each neighbour’s observed default flag (0 or 1).
- τ is the classification cutoff.

## 12. Closer neighbours can carry more weight

$$
\displaystyle \widehat p_w(q)=\frac{\sum_{i\in \mathcal{N}_k(q)}d_i^{-1}y_i}{\sum_{i\in \mathcal{N}_k(q)}d_i^{-1}}
$$

- dᵢ is the positive distance to neighbour i.
- The denominator normalises the three inverse distances.
- The numerator includes weight only from defaults.

## 15. A Beta prior smooths a neighbour vote

$$
\displaystyle p\mid q,k\sim\mathrm{Beta}(q+a,k-q+b),\qquad \mathbb E[p\mid q,k]=\frac{q+a}{k+a+b}
$$

- q counts observed defaults among k neighbours.
- a and b are prior pseudo-counts for events and non-events.
- Use a = b = 1 for the comparison lab.

## 16. Nearest centroid uses class means

$$
\displaystyle \widehat c(x)=\arg\min_c \lVert x-\widehat\mu_c\rVert_2^2
$$

- x is the scaled query vector.
- μ̂c is the fitted mean vector for class c.
- The arg min selects the class with the smaller distance.

## 18. A linear score separates two classes

$$
\displaystyle f(x)=w^{\mathsf T}x+b,\qquad \widehat y=\mathrm{sign}\big(f(x)\big)
$$

- w is the normal vector. b is the intercept.
- The boundary is the set of x with f(x) = 0.
- Training labels for this algebra use −1 and +1.

## 20. The geometric margin is a projection

$$
\begin{aligned}x_{\perp}&=x-\frac{f(x)}{\lVert w\rVert_2^2}w,\\ \mathrm{signed\ distance}(x)&=\frac{f(x)}{\lVert w\rVert_2},\qquad \mathrm{width}=\frac{2}{\lVert w\rVert_2}.\end{aligned}
$$

- x⊥ is the projection onto f = 0.
- The supporting planes are f = −1 and f = +1.
- The separation width is the distance between those planes.

## 21. Hard margin and the training constraints

$$
\displaystyle \min_{w,b}\;\tfrac12\lVert w\rVert_2^2\quad \mathrm{subject\ to}\quad y_i(w^{\mathsf T}x_i+b)\ge1\quad\mathrm{for\ all\ }i.
$$

- yᵢ ∈ {−1,+1}; each sign is known during fitting.
- The constraint is yᵢ f(xᵢ) ≥ 1 for every point.
- Minimising the normal length maximises the geometric width.

## 22. Slack gives rise to hinge loss

$$
\begin{aligned}\min_{w,b,\xi}&\;\tfrac12\lVert w\rVert_2^2+C\sum_i\xi_i\\ y_i f(x_i)&\ge 1-\xi_i,\quad \xi_i\ge0\quad\Longrightarrow\quad \xi_i^{\star}=\max\{0,1-y_if(x_i)\}.\end{aligned}
$$

- ξᵢ measures how much the signed margin is short of 1.
- C sets the cost of violations relative to the norm penalty.
- The displayed objective uses the ordinary, not squared, hinge.

## 25. C changes the preferred trade-off

$$
\displaystyle J_A(C)=0.50+1.60C,\qquad J_B(C)=1.62+0.60C
$$

- A has normal length 1; B has normal length 1.8.
- The first term is half the squared normal length.
- The second term is C times the sum of hinge losses.

## 26. The kernel SVM dual

$$
\begin{aligned}\max_{\alpha}&\;\sum_i\alpha_i-\tfrac12\sum_i\sum_j\alpha_i\alpha_jy_i y_jK(x_i,x_j)\\ &0\le\alpha_i\le C,\qquad \sum_i\alpha_i y_i=0.\end{aligned}
$$

- αᵢ is the multiplier on the ith margin constraint.
- K(xᵢ,xⱼ) is an inner product in the feature space.
- The balance constraint comes from the intercept.

## 27. A decision from two support vectors

$$
\displaystyle f(x)=b+\sum_{i\in\mathrm{SV}}\alpha_i y_iK(x_i,x)
$$

- SV is the set of support vectors.
- yᵢ is the outcome sign and αᵢ the fitted weight.
- The balance constraint holds for the two equal multipliers.

## 28. RBF similarity decays with squared distance

$$
\displaystyle K_{\gamma}(x,z)=\exp\!\big[-\gamma\,\lVert x-z\rVert_2^2\big]
$$

- x and z are in the same scaled feature space.
- γ > 0 controls the locality of the similarity.
- Each record is maximally similar to itself: K(x,x) = 1.

## 31. The lab approximates an RBF feature map

$$
\displaystyle \Phi_M(X)=K(X,Z)\big[K(Z,Z)\big]^{\dagger/2}
$$

- Z holds M = 64 training landmarks.
- K(X,Z) contains pairwise RBF similarities to landmarks.
- The exponent denotes an inverse square root on retained eigendirections.

## 32. From a margin to a probability

$$
\displaystyle \widehat p(x)=\frac{1}{1+\exp\{-\big(a f(x)+b_c\big)\}}
$$

- f(x) is the separating score.
- a and b_c are calibration coefficients, separate from the SVM parameters.
- Fit them using inner held-out scores within outer training.

## 34. Bayes’ rule normalises all paths to an alert

$$
\displaystyle \Pr(F\mid A)=\frac{\Pr(A\mid F)\Pr(F)}{\Pr(A\mid F)\Pr(F)+\Pr(A\mid F^c)\Pr(F^c)}
$$

- F means fraud. A means an alert. Fᶜ means legitimate.
- The numerator is the joint probability of fraud and alert.
- The denominator is the total probability of an alert.

## 36. Odds make the prior and evidence separable

$$
\displaystyle \frac{\Pr(F\mid A)}{\Pr(F^c\mid A)}=\frac{\Pr(F)}{\Pr(F^c)}\cdot\frac{\Pr(A\mid F)}{\Pr(A\mid F^c)}
$$

- Prior odds = π/(1−π); posterior odds use the new evidence.
- The multiplier is the likelihood ratio, here 0.80/0.10 = 8.
- Convert odds o back to probability as o/(1+o).

## 37. A Bayes action minimises expected loss

$$
\begin{aligned}R(\mathrm{review}\mid x)&=(1-p)C_{\mathrm{FP}},\qquad R(\mathrm{skip}\mid x)=pC_{\mathrm{FN}},\\ \mathrm{review\ if}\quad p&>\frac{C_{\mathrm{FP}}}{C_{\mathrm{FP}}+C_{\mathrm{FN}}}.\end{aligned}
$$

- p is the posterior probability of fraud.
- Correct decisions cost zero in this toy problem.
- Choose the action with the smaller conditional loss.

## 38. What is “naive” about Naive Bayes?

$$
\begin{aligned}L_c(x)&=\pi_c\,p(x\mid Y=c)\approx\pi_c\prod_{j=1}^{D} g_{jc}(x_j),\\ \Pr(Y=c\mid x)&=\frac{L_c(x)}{\sum_dL_d(x)}.\end{aligned}
$$

- πc is the class prior.
- gⱼc is the feature’s class-conditional mass or density.
- The approximation becomes equality under the assumed factorisation.

## 40. Bernoulli likelihood includes an absent flag

$$
\begin{aligned}g_{jc}(x_j)&=\theta_{jc}^{x_j}(1-\theta_{jc})^{1-x_j},\quad x_j\in\{0,1\},\\ \widehat\theta_{jc}&=\frac{n_{jc}+a}{N_c+2a}.\end{aligned}
$$

- θⱼc is the chance flag j is on under class c.
- nⱼc counts on; N_c counts known flags in that class.
- a > 0 is added to both binary outcomes.

## 41. A copied flag is not a second observation

$$
\begin{aligned}O_{\mathrm{true}}&=\tfrac1{19}\times 8,\\ O_{\mathrm{duplicated}}&=\tfrac1{19}\times 8^2.\end{aligned}
$$

- O is the posterior odds of fraud.
- An exactly copied flag contains the same information.
- A naive product counts both copies as independent.

## 42. Gaussian Naive Bayes for continuous inputs

$$
\displaystyle \log L_c(x)=\log\pi_c-\tfrac12\sum_{j=1}^{D}\Bigg[\log(2\pi\sigma^2_{jc})+\frac{(x_j-\mu_{jc})^2}{\sigma_{jc}^2}\Bigg]
$$

- µⱼc and σ²ⱼc are the fitted mean and variance of feature j in class c.
- The square measures distance from the class mean in variance units.
- Class log scores are normalised to obtain a posterior.

## 43. A Bayesian decision boundary by hand

$$
\begin{aligned}\log\frac{L_1(x)}{L_0(x)}&=\log(0.20/0.80)-\tfrac12(x-2)^2+\tfrac12x^2\\ &=2x-2-\log 4.\end{aligned}
$$

- L₁ and L₀ are prior-weighted densities, not probabilities.
- Equal costs imply the default class wins when log odds > 0.
- The crossing marks probability 0.50.

## 46. Multinomial Naive Bayes for counts

$$
\displaystyle \log O(x)=\log\frac{\pi_1}{\pi_0}+\sum_{j=1}^{D}n_j\log\frac{\theta_{j1}}{\theta_{j0}}
$$

- nⱼ is the count of token j.
- θⱼc is the class-specific probability of drawing token j.
- The multinomial coefficient is common to the class scores.

## 47. Why LDA is linear and QDA can curve

$$
\displaystyle \delta_c(x)=\log\pi_c-\tfrac12\log\lvert\Sigma_c\rvert-\tfrac12(x-\mu_c)^{\mathsf T}\Sigma_c^{-1}(x-\mu_c)
$$

- µc is the class mean vector; Σc is its covariance.
- The quadratic term measures distance accounting for correlation.
- The determinant adjusts for how dispersed the class is.

## 49. Logit turns a score into default probability

$$
\displaystyle z=\beta_0+\sum_j\beta_jx_j,\quad p_{\mathrm{logit}}=\frac1{1+e^{-z}},\quad p_{\mathrm{probit}}=\Phi(z)
$$

- β₀ is the intercept; βⱼ are fitted feature coefficients.
- Φ is the standard normal cumulative distribution.
- A spline replaces a linear effect with a smooth basis expansion.

## 58. A stacked probability by hand

$$
\displaystyle \widehat p_{\mathrm{stack}}(x)=\mathrm{sigmoid}\!\bigg(\beta_0+\sum_{j=1}^{4}\beta_j\widehat p_j(x)\bigg)
$$

- p̂ⱼ is the probability from base model j.
- β is fitted in the training partition using out-of-fold base forecasts.
- The coefficients are not required to sum to one.

## 63. Repeated folds reuse the same accounts

$$
\displaystyle N=R K=5\times5=25,\qquad \frac{n_{\mathrm{te}}}{n_{\mathrm{tr}}}=\frac{6{,}000}{24{,}000}=0.25
$$

- R counts independent random partitions conditional on the same dataset.
- K counts folds in each partition.
- N is the number of matched split scores, not the number of independent cohorts.

## 65. Log loss scores probabilities, not just flags

$$
\displaystyle L_{A,j}=-\frac1{n_j}\sum_{i\in\mathcal T_j}\Big[y_i\log p_{Ai}+(1-y_i)\log(1-p_{Ai})\Big]
$$

- A denotes a fitted candidate; j denotes an outer split.
- 𝒯ⱼ is the common set of outer test observations, of size nⱼ.
- The probability p_Ai is produced without training on i in that split.

## 67. The paired effect compares models on each split

$$
\displaystyle d_j=L_{B,j}-L_{A,j},\quad \bar d=\frac1N\sum_{j=1}^{N}d_j,\quad s_d^2=\frac1{N-1}\sum_j(d_j-\bar d)^2
$$

- dⱼ > 0 means A improves on B in split j.
- d̄ describes the average log-loss gain for A.
- s_d² describes variation in those paired differences.

## 70. The corrected repeated-CV standard error

$$
\displaystyle \widehat{\mathrm{SE}}_{\mathrm{cv}}=s_d\sqrt{\frac1N+\frac{n_{\mathrm{te}}}{n_{\mathrm{tr}}}},\qquad t=\frac{\bar d}{\widehat{\mathrm{SE}}_{\mathrm{cv}}},\quad \mathrm{df}=N-1
$$

- s_d comes from the N paired differences.
- n_te and n_tr describe one outer split, not pooled counts.
- The reference t distribution has 24 degrees of freedom in this exercise.

## 72. The actual Histogram GB–stack contrast

$$
\begin{aligned} \bar d &=0.002580,\qquad s_d=0.000937\\ \widehat{\mathrm{SE}}_{\mathrm{cv}}&=0.000937\sqrt{0.29}\approx 0.000505,\qquad t\approx 5.112.\end{aligned}
$$

- A = Histogram GB and B = Stack.
- A positive B−A favours Histogram GB.
- Use full precision from the lab when reproducing the value.

## 73. What the p-value tests

$$
\displaystyle H_0:\;\mathbb E[d_j]=0,\qquad H_1:\;\mathbb E[d_j]\ne0,\qquad p=2\Pr(T_{24}\ge\lvert t_{\mathrm{obs}}\rvert)
$$

- dⱼ is the held-out log-loss difference.
- T₂₄ is the approximate reference distribution for this statistic.
- The two-sided test allows either model to win.

## 74. Holm adjustment for all 45 comparisons

$$
\displaystyle p^{\mathrm{Holm}}_{(i)}=\min\!\Big\{1,\,\max_{j\le i}\big[(m-j+1)p_{(j)}\big]\Big\},\qquad m=45
$$

- Sort the raw p-values p₍₁₎ through p₍ₘ₎ in ascending order.
- Rank j gets multiplier m−j+1.
- Use the cumulative maximum and cap at one before restoring the original order.

## 76. Simultaneous intervals show how large the gain could be

$$
\displaystyle \bar d\;\pm\;t_{N-1,\,1-\alpha/(2m)}\widehat{\mathrm{SE}}_{\mathrm{cv}},\qquad m=45,\quad \alpha=0.05
$$

- The two tails share α/m for each contrast.
- The quantile is about 3.703 instead of 2.064 for a single 95% interval.
- The resulting family of intervals uses the same approximate split correction.

## 84. Multiple datasets are different from repeated folds

$$
\displaystyle Q=\frac{12D}{m(m+1)}\sum_{a=1}^m\bar r_a^{\,2}-3D(m+1)
$$

- D is the number of independent datasets. m is the number of models.
- r̄ₐ is model a’s average within-dataset rank.
- This is the Friedman statistic without tie adjustment.


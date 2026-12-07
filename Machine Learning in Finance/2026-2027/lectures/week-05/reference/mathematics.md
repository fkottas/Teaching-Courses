# Week 5 mathematics reference

This reference follows the 96-slide Lecture 5 deck. The formula map links the notation to the slides, and the examples show how to read and calculate the equations.

## Formula map

| Slide | Concept | Formula or rule |
|---:|---|---|
| 4 | Model mapping | $f(\theta;X)$ maps available inputs $X$ to an output using model parameters $\theta$. |
| 11 | Predictive objective | $\widehat f=\arg\min_{f\in\mathcal F}\frac{1}{n_{\mathrm{train}}}\sum_{i\in\mathcal T}\mathcal L(y_i,f(x_i))$. |
| 20 | Supervised target | Use inputs $X_t$ available at cutoff $t$ to predict the later outcome $Y_{t+h}$. |
| 25 | PCA scores | $z_k=Xw_k$, where $w_k$ is the loading direction for component $k$. |
| 28 | PCA explained variance | $\mathrm{EVR}_k=\lambda_k/\sum_{r=1}^{p}\lambda_r$. Add the first $K$ ratios for the cumulative share. |
| 30 | K-means assignment | Assign row $i$ to the nearest centroid $\mu_k$ under Euclidean distance. |
| 30 | K-means centroid | $\mu_k=\frac{1}{n_k}\sum_{i\in C_k}x_i$ for the current members $C_k$. |
| 31 | K-means objective | $I=\sum_{k=1}^{K}\sum_{i\in C_k}\lVert x_i-\mu_k\rVert_2^2$. |
| 33 | Reinforcement learning value | $Q(S,A)$ is the expected discounted return from taking action $A$ in state $S$ and following a policy afterward. |
| 33 | Temporal-difference target | $T=R+\gamma\max_{A'}Q(S',A')$ is the target, not the updated value. |
| 41 | Information boundary | A feature must be available as of prediction time; an earlier event date alone is insufficient. |
| 47 | Bias–variance decomposition | Expected squared error = squared bias + variance + irreducible noise. |
| 49 | Regularised objective | $J_{\mathrm{reg}}(\theta)=J(\theta)+P(\theta)$, with data-fit loss $J$ and penalty $P$. |
| 61 | Logistic score | $\eta_i=\beta_0+x_i^{\mathsf T}\boldsymbol{\beta}=\beta_0+\sum_{j=1}^{p}\beta_jx_{ij}$. |
| 62 | Sigmoid probability | $p_i=\Pr(Y_i=1\mid x_i)=1/[1+\exp(-\eta_i)]$. |
| 63 | Odds and log-odds | $p_i/(1-p_i)=\exp(\eta_i)$, so $\ln[p_i/(1-p_i)]=\eta_i$. |
| 65 | Coefficient interpretation | One extra unit of $x_j$ multiplies the odds by $\exp(\beta_j)$, holding other features fixed. |
| 66 | Threshold rule | $\widehat y_i(c)=1$ if $p_i\ge c$, and $0$ otherwise. |
| 67 | Bernoulli likelihood | $L(\beta_0,\boldsymbol{\beta})=\prod_{i=1}^{n}p_i^{y_i}(1-p_i)^{1-y_i}$. |
| 68 | Log-likelihood | $\ell=\sum_{i=1}^{n}[y_i\ln(p_i)+(1-y_i)\ln(1-p_i)]$. |
| 69 | Binary log-loss | $J=-\ell/n$. |
| 71 | Logistic gradient | $\nabla_{\boldsymbol{\beta}}J=X^{\mathsf T}(\boldsymbol p-\boldsymbol y)/n$. |
| 72 | Gradient update | $\boldsymbol{\beta}^{(t+1)}=\boldsymbol{\beta}^{(t)}-a\nabla_{\boldsymbol{\beta}}J$. |
| 77 | Regularisation | Minimise $J$ plus a coefficient penalty; exclude $\beta_0$ from the penalty. |
| 78 | Ridge | $J_{\mathrm{Ridge}}=J+\lambda\sum_{j=1}^{p}\beta_j^2$. |
| 79 | LASSO | $J_{\mathrm{LASSO}}=J+\lambda\sum_{j=1}^{p}\lvert\beta_j\rvert$. |
| 80 | Elastic Net | Apply mixture weight $\alpha$ to the L1 sum and $(1-\alpha)/2$ to the squared L2 sum. |
| 81 | Class-weighted loss | Multiply each row's log-loss contribution by the weight $w_{y_i}$ for its observed class. |

## Symbol glossary

| Symbol | Meaning | Reading in the Week 5 example |
|---|---|---|
| $\theta$ | Model parameters | In logistic regression, the intercept and feature coefficients. |
| $X$ | Input data | Where used as a matrix, rows are borrower snapshots and columns are features. |
| $f(\theta;X)$ | Mapping from inputs to an output | With fixed parameters $\theta$, the mapping turns borrower information into a score or probability. |
| $i=1,\ldots,n$ | Observation index | One borrower snapshot is row $i$. |
| $j=1,\ldots,p$ | Feature index | The number of features is $p$; the fitted probability for row $i$ is $p_i$. |
| $x_i$, $x_{ij}$ | Row feature vector and its $j$th entry | The $j$th feature might be credit utilisation. |
| $Y_i$, $y_i$ | Random outcome and realised label | $y_i=1$ means the specified event occurred; $y_i=0$ means it did not. |
| $\beta_0$, $\boldsymbol{\beta}$ | Intercept and feature coefficient vector | $\beta_0$ is the log-odds at zero on every transformed feature. |
| $\beta_j$ | Coefficient of feature $j$ | A one-unit change in that feature changes log-odds by $\beta_j$ with other inputs held fixed. |
| $\eta_i$, $p_i$ | Linear score and fitted event probability | Pass $\eta_i$ through the sigmoid $\sigma$ to obtain $p_i$. |
| $\exp(\cdot)$, $\ln(\cdot)$ | Exponential and natural logarithm | They are inverse functions. |
| $\mathcal L$, $L$, $\ell$, $J$ | Row loss, likelihood, log-likelihood and average training loss | For logistic regression, $J=-\ell/n$. |
| $X^{\mathsf T}$ | Transpose of the feature matrix | Maps the $n$ row errors to $p$ gradient components. |
| $a$, $c$ | Learning rate and decision threshold | $a$ controls the step size; $c$ turns a fitted probability into a class decision. |
| $\lambda\ge 0$, $\alpha\in[0,1]$ | Penalty strength and Elastic Net mixture | $\alpha=1$ gives L1 only; $\alpha=0$ gives L2 only. |
| $w_0,w_1$ | Class weights | Non-event and event weights, respectively. |
| $z_k,w_k,\lambda_k$ | PCA scores, loading direction and eigenvalue | $z_k$ contains the scores of all rows; $\lambda_k$ is the variance along component $k$. |
| $C_k,n_k,\mu_k$ | K-means cluster membership, size and centroid | $\mu_k$ averages the rows currently assigned to cluster $k$. |
| $S,A,R,\gamma$ | State, action, reward and discount factor | $\gamma$ controls how much future rewards count. |
| $Q(S,A)$ | State–action value | Expected discounted reward from taking action $A$ in state $S$ and following a stated policy afterward. |

## 1. From a financial question to a prediction objective

Write $f(\theta;X)$ for the output produced from the inputs $X$ using parameters $\theta$. In supervised learning, a common objective is to minimise average loss on the training rows:

$$
\widehat f
=\arg\min_{f\in\mathcal F}
\frac{1}{n_{\mathrm{train}}}\sum_{i\in\mathcal T}\mathcal L(y_i,f(x_i)).
$$

$\mathcal F$ is the set of candidate functions, $\mathcal T$ is the set of training row indices, $n_{\mathrm{train}}$ is its size, and $\mathcal L$ is the loss for one row. Validation compares models and selects hyperparameters. Evaluate on the final test sample after freezing those choices. For a credit-risk forecast at time $t$, use only inputs available at $t$ to predict the label over the stated future horizon $h$.

## 2. PCA: the overview mathematics

Let $X$ denote the $n\times p$ feature matrix **after centring** each column, and after scaling if the analysis calls for it. The sample covariance matrix $\Sigma$ and its eigenvalue equation are:

$$
\Sigma=\frac{X^{\mathsf T}X}{n-1},
\qquad \Sigma w_k=\lambda_k w_k,
\qquad \lVert w_k\rVert_2=1.
$$

Sort the eigenvalues $\lambda_1\ge\lambda_2\ge\cdots\ge\lambda_p$. All rows' scores for component $k$ are $z_k=Xw_k$. For row $i$ alone, the score is $x_i^{\mathsf T}w_k$ using the same centring and scaling.

$$
\mathrm{EVR}_k=\frac{\lambda_k}{\sum_{r=1}^{p}\lambda_r},
\qquad
\mathrm{EVR}_{\mathrm{cum}}(K)=\sum_{k=1}^{K}\mathrm{EVR}_k.
$$

With eigenvalues $4.0,1.0,0.5$, the total variance is $5.5$. The first component explains $4.0/5.5\approx72.7\%$, and the first two explain $5.0/5.5\approx90.9\%$. PCA constructs new directions; it does not assign rows to groups.

## 3. K-means: distance, centroid, and objective

For two points $P$ and $Q$ with two features, and for a general row $x_i$ and centroid $\mu_k$:

$$
d_2(P,Q)=\sqrt{(x_{Q1}-x_{P1})^2+(x_{Q2}-x_{P2})^2},
\qquad
d_2(x_i,\mu_k)=\sqrt{\sum_{j=1}^{p}(x_{ij}-\mu_{kj})^2}.
$$

With $K$ centroids, first assign each row to the nearest centroid, then recompute each centroid from its new members. Here $c_i$ is the assigned cluster index, $C_k$ is the member set of cluster $k$, and $n_k$ is its size.

$$
c_i=\arg\min_{1\le k\le K}d_2(x_i,\mu_k),
\qquad
\mu_k=\frac{1}{n_k}\sum_{i\in C_k}x_i.
$$

**Worked update.** If the new members of cluster 1 are $(2,4)$ and $(4,8)$, their mean is $((2+4)/2,(4+8)/2)=(3,6)$. That point becomes the new centroid. The next assignment step uses distances to the **updated** centroids.

$$
I=\sum_{k=1}^{K}\sum_{i\in C_k}\lVert x_i-\mu_k\rVert_2^2.
$$

$I$ is within-cluster inertia. The best achievable inertia cannot increase as $K$ grows, so the smallest inertia alone does not select a useful $K$. Inspect the elbow, silhouette, stability across initialisations, and financial interpretation.

## 4. Reinforcement learning: value and update

$Q(S,A)$ is the expected discounted return from taking action $A$ in state $S$ and following a policy afterward. In a finite episode with $H$ rewards remaining, the discounted return observed from time $t$ is $G_t=\sum_{u=0}^{H-1}\gamma^u R_{t+u+1}$. Here $R_{t+u+1}$ is the reward following the action at time $t+u$.

For a Q-learning transition, $R$ is the reward just received, $S'$ is the next state, and $A'$ ranges over the actions available in $S'$. Compute the target $T$ from the old value estimates and then move the current value toward it:

$$
\begin{aligned}
T &= R+\gamma\max_{A'}Q_{\mathrm{old}}(S',A'),\\
Q_{\mathrm{new}}(S,A)
  &= Q_{\mathrm{old}}(S,A)+a[T-Q_{\mathrm{old}}(S,A)].
\end{aligned}
$$

The discount factor is $\gamma$ and $a$ is the learning rate. For a terminal next state, use $T=R$ because there are no future rewards.

**Worked update.** Start at $Q_{\mathrm{old}}(S,A)=0.80$, with $R=0.20$, $\gamma=0.90$, and best estimated value in the next state of $0.90$. With $a=0.05$:

$$
T=0.20+0.90\times0.90=1.01,
\qquad Q_{\mathrm{new}}=0.80+0.05(1.01-0.80)=0.8105.
$$

## 5. Bias, variance, underfitting, and overfitting

For squared loss, fix a new input $x$. Let $f_*(x)=\mathbb E[Y\mid X=x]$ and let $\widehat f_{\mathcal D}(x)$ be the prediction from training sample $\mathcal D$. For a fresh outcome independent of the training sample conditional on $x$:

$$
\begin{aligned}
\mathbb E_{\mathcal D,Y\mid x}[(Y-\widehat f_{\mathcal D}(x))^2]
&= [\mathbb E_{\mathcal D}[\widehat f_{\mathcal D}(x)]-f_*(x)]^2\\
&\quad+\mathrm{Var}_{\mathcal D}[\widehat f_{\mathcal D}(x)]
+\mathrm{Var}(Y\mid X=x).
\end{aligned}
$$

The terms on the right are **squared bias**, **variance across training samples**, and **irreducible outcome noise**. Underfitting often shows up as high error on both training and validation. Overfitting often shows up as very low training error with substantially higher validation error. Complexity can reduce bias but increase variance; use validation to choose it.

## 6. Logistic score and sigmoid

The linear score combines an intercept and a weighted sum of the features. The sigmoid $\sigma$ converts that score to event probability:

$$
\eta_i=\beta_0+x_i^{\mathsf T}\boldsymbol{\beta}
      =\beta_0+\sum_{j=1}^{p}\beta_jx_{ij},
\qquad
p_i=\Pr(Y_i=1\mid x_i)=\sigma(\eta_i)
   =\frac{1}{1+\exp(-\eta_i)}.
$$

For a finite score, $0<p_i<1$. Some useful checks are $\sigma(0)=0.500$, $\sigma(0.40)\approx0.599$, and $\sigma(-1.10)\approx0.250$.

## 7. Odds and coefficient interpretation

$$
\mathrm{odds}_i=\frac{p_i}{1-p_i}=\exp(\eta_i),
\qquad
\ln\bigl[\frac{p_i}{1-p_i}\bigr]=\eta_i.
$$

When $x_j$ rises by one unit and the other inputs stay fixed, the score rises by $\beta_j$. The new odds are the old odds multiplied by $\exp(\beta_j)$. For $\beta_j=0.40$, the multiplier is $\exp(0.40)\approx1.49$. Starting at a probability of $20\%$, the old odds are $0.25$. The new odds are about $0.373$, giving probability $0.373/(1+0.373)\approx27.2\%$. That is about **7.2 percentage points**, not 49 percentage points.

## 8. Likelihood, log-likelihood, and log-loss

Assuming the binary outcomes are independent conditional on the feature rows, the likelihood $L$ is the product of the probabilities assigned to the observed labels. An event contributes $p_i$; a non-event contributes $1-p_i$.

$$
\begin{aligned}
L(\beta_0,\boldsymbol{\beta})&=\prod_{i=1}^{n}p_i^{y_i}(1-p_i)^{1-y_i},\\
\ell(\beta_0,\boldsymbol{\beta})&=\ln L=\sum_{i=1}^{n}[y_i\ln(p_i)+(1-y_i)\ln(1-p_i)],\\
J(\beta_0,\boldsymbol{\beta})&=-\frac{\ell(\beta_0,\boldsymbol{\beta})}{n}.
\end{aligned}
$$

Taking logs turns the product into a sum. Maximising $\ell$ is equivalent to minimising its negative average, $J$. For an event ($y_i=1$), prediction $p_i=0.90$ incurs loss $-\ln(0.90)\approx0.105$. Predicting $p_i=0.10$ for the same event incurs $-\ln(0.10)\approx2.303$. Log-loss penalises a confident mistake more heavily.

## 9. Gradient descent

For the unpenalised loss $J$, let $\boldsymbol p$ and $\boldsymbol y$ collect the fitted probabilities and observed labels. In the gradient the residual is $p_i-y_i$; each row is weighted by its feature value for the coefficient being differentiated.

$$
\begin{aligned}
\nabla_{\boldsymbol{\beta}}J &= \frac{1}{n}X^{\mathsf T}(\boldsymbol p-\boldsymbol y),\\
\frac{\partial J}{\partial\beta_j} &= \frac{1}{n}\sum_{i=1}^{n}(p_i-y_i)x_{ij},\\
\frac{\partial J}{\partial\beta_0} &= \frac{1}{n}\sum_{i=1}^{n}(p_i-y_i).
\end{aligned}
$$

At step $t$, calculate the gradient at the current parameters, then subtract a multiple of it:

$$
\boldsymbol{\beta}^{(t+1)}
=\boldsymbol{\beta}^{(t)}
-a\nabla_{\boldsymbol{\beta}}J(\beta_0^{(t)},\boldsymbol{\beta}^{(t)}).
$$

If the current coefficient is $0.30$, its gradient component is $0.20$, and $a=0.10$, its next value is $0.30-0.10(0.20)=0.28$. A positive derivative means that a small increase in that coefficient would raise the loss locally.

## 10. Threshold and decision policy

The model produces the event probability $p_i$. A separate rule flags the observation when it meets a cutoff $c$:

$$\widehat{y}_i(c)=1 \quad \text{if } p_i\ge c,\qquad \widehat{y}_i(c)=0 \quad \text{otherwise.}$$

Changing $c$ does not refit the model. It changes which rows are flagged, and therefore the counts of false positives and false negatives. Select a threshold using the decision objective, such as a validation cost or available review capacity.

## 11. Ridge, LASSO, and Elastic Net

Let $J=J(\beta_0,\boldsymbol{\beta})$ be the unpenalised average logistic loss. The following objectives add a penalty to the $p$ feature coefficients, leaving the intercept $\beta_0$ unpenalised:

$$
\begin{aligned}
J_{\mathrm{Ridge}}&=J+\lambda\sum_{j=1}^{p}\beta_j^2,\\
J_{\mathrm{LASSO}}&=J+\lambda\sum_{j=1}^{p}\lvert\beta_j\rvert,\\
J_{\mathrm{EN}}&=J+\lambda[
       \alpha\sum_{j=1}^{p}\lvert\beta_j\rvert
       +\frac{1-\alpha}{2}\sum_{j=1}^{p}\beta_j^2].
\end{aligned}
$$

- **Ridge (L2)** shrinks coefficients toward zero but does not generally force them to zero.
- **LASSO (L1)** can set coefficients exactly to zero, which can remove features from the fitted model.
- **Elastic Net** combines the two penalties. $\lambda$ sets the overall strength; $\alpha$ sets the mixture.
- At $\alpha=1$, Elastic Net gives the LASSO formula above with the same $\lambda$. At $\alpha=0$, it gives Ridge with penalty coefficient $\lambda/2$ under the Ridge convention written above. This is a difference in scaling, not in the type of penalty.

### Elastic Net numerical example

Let $\boldsymbol{\beta}=(0.8,0.7)$, $\lambda=0.10$ and $\alpha=0.50$. The absolute values sum to $1.50$, and the squares sum to $1.13$.

$$
\begin{aligned}
P_{\mathrm{EN}}&=0.10[0.50(1.50)+\tfrac{1-0.50}{2}(1.13)]\\
&=0.10[0.7500+0.2825]=0.10325.
\end{aligned}
$$

Add $0.10325$ to the data-fit loss for these candidate coefficient values. This quantity is a penalty, not a probability or a feature.

## 12. Class-weighted loss

To emphasise some outcomes when fitting, multiply each row loss by the weight for its observed class. With $w_0$ for non-events and $w_1$ for events, the lecture uses the following average over $n$ rows:

$$
J_w=-\frac{1}{n}\sum_{i=1}^{n}w_{y_i}[y_i\ln(p_i)+(1-y_i)\ln(1-p_i)].
$$

Class weighting can change the fitted coefficients. Threshold selection acts on the predictions after fitting. A model fitted with class weights should be checked for calibration on the unweighted target population if its scores are used as probabilities.

## Interpretation rules

1. A probability model and its decision threshold are separate.
2. Interpret a coefficient first on the log-odds scale, then use $\exp(\beta_j)$ for the odds multiplier.
3. The sigmoid bounds the probability. An unrestricted linear forecast does not impose that bound.
4. The likelihood multiplies contributions, and the log-likelihood sums them.
5. Select regularisation within the validation design.
6. In these objectives the intercept is not penalised.
7. PCA creates directions, K-means creates groups, and reinforcement learning values sequential actions.
8. Validation performance alone does not establish causality, fairness, profitability, or deployment readiness.

[Back to Lecture 5](../README.md)

## Solver convention in the executed notebook

The displayed Ridge/LASSO/Elastic Net objectives exclude the intercept. The executed L1 `liblinear` fit instead penalizes a synthetic intercept feature with default `intercept_scaling=1`; `saga` supports L1 with the usual unpenalized intercept. The existing outputs are retained as a solver-specific illustration. Compare both on identical training folds; `C` is inverse regularization strength under the library's normalization, not universally an exact reciprocal of a textbook lambda.

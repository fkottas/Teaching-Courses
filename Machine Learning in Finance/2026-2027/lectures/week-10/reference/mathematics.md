# Lecture 10 mathematics

Every symbol below refers to a calculation introduced in the deck. Work in probability fractions in formulas such as Brier loss and expected value. Multiply by 100 for display. Differences between two percentages use **percentage points** (pp).

## 1. Application, score and policy (slides 4–9 and 22)

Let $B$ be the balance on the existing credit line and $C$ its limit. Utilization is $B/C$. The indicator $u$ is 1 when utilization is at least 0.60 and 0 otherwise. The indicator $l$ is 1 when a past late payment is present and 0 otherwise. The model’s prediction written in percent units is $r$; a value of 8 means 8%, or $p=0.08$ as a probability.

$$
r(u,l)=2+2u+l+3ul,\qquad p=\frac{r}{100}.
$$

The classroom rule is specified by hand. For R04, €700/€1,000 is 70%, so $u=l=1$. The score is $2+2+1+3=8$. The last 3 pp disappear when either flag is 0. Separately, the illustrative referral policy sends $p\ge 0.07$ to manual review.

For a payment $a$ on the existing line, the trial utilization is $(B-a)/C$. In the worked grid, the first payment making utilization strictly lower than 60% is €150. The late flag is held fixed and the policy result changes only after re-scoring. This is a question about a fitted rule, not evidence that the payment changes real-world default outcomes.

## 2. A prediction relative to a reference (slides 11–21 and 66–67)

Let $N$ be the full set of model input positions and $m=|N|$ its size. Let $S$ be the subset already supplied from the target loan. In the main example, a missing input is supplied from D01; with four donors, fill the missing inputs from each donor row and average the resulting scores. Write that score or mean as $v(S)$. $v(\emptyset)$ is the baseline. $v(N)$ gives the target score. Let $j$ be the feature we wish to explain, and $k!$ the product of the integers 1 through $k$ with $0!=1$.

$$
\phi_j=\sum_{S\subseteq N\setminus\{j\}}\frac{|S|!(m-|S|-1)!}{m!}\,[v(S\cup\{j\})-v(S)].
$$

Why the weight? Each of the $m!$ full orders is equally likely. The members of $S$ can be placed before $j$ in $|S|!$ ways, and the remaining positions after $j$ in $(m-|S|-1)!$ ways. The expression in square brackets is the added value at that step. For two inputs, each goes first in one out of two orders.

| Reference | Neither | Utilization only | Late only | Both | Utilization term | Late term |
|---|---:|---:|---:|---:|---:|---:|
| D01 | 2% | 4% | 3% | 8% | (2+5)/2 = 3.5 pp | (1+4)/2 = 2.5 pp |
| Four donors | 4.25% | 6.00% | 5.50% | 8% | (1.75+2.50)/2 = 2.125 pp | (1.25+2.00)/2 = 1.625 pp |

$$
v(\emptyset)+\sum_{j\in N}\phi_j=v(N).
$$

All terms must refer to the same output scale and reference. The formula follows an accounting question; neither the weight nor the add-up check identifies a causal effect. Replacing with marginal donors and averaging conditional on known features are different definitions of $v$.

## 3. Squared probability error and feature reliance (slides 24–37)

Let $i$ denote a loan, $n$ the number of funded audit loans, $y_i=1$ if default occurs in the horizon and $y_i=0$ otherwise. $p_i$ is the model prediction for that same event. Brier loss is

$$
B_0=\frac1n\sum_{i=1}^{n}(y_i-p_i)^2.
$$

On the four rows $B_0=(0.0004+0.0009+0.0016+0.8464)/4=0.212325$. For permutation draw $b$, change only feature $j$ on the evaluation rows and re-score using the fixed model. Call the resulting loss $B_{b,j}$. With $R$ draws the estimated importance is

$$
I_j=\frac1R\sum_{b=1}^{R}\bigl(B_{b,j}-B_0\bigr).
$$

The single swap on slides 27–29 gives $B_{b,j}=0.232325$ and adds $0.020000$. The full distribution over the 24 orders gives a mean of $0.010000$ for the late flag. None of these numbers is a change in R04’s forecast. On slides 35–37, a grouped or conditional replacement changes which information is disrupted. Drop and refit changes the fitted function as well. Split gain records what happened during tree fitting.

## 4. ICE, PDP and ALE (slides 45–51 and 79–81)

Let $f$ be the fixed fitted prediction function, $z$ a candidate value of the feature being varied, and $x_{i,-j}$ the other inputs from record $i$. For a numeric feature $j$,

$$
\mathrm{ICE}_i(z)=f(z,x_{i,-j}),\qquad \mathrm{PDP}(z)=\frac{1}{n}\sum_{i=1}^{n} f(z,x_{i,-j}).
$$

The PDP at 70% utilization is $(4+8+4+8)/4=6$ in percent units. With centered ICE, subtract the value at $z_0$ from each curve separately. R04 at 70% changes by 8% − 3% = 5 pp from trial 20%. R03 changes by 4% − 2% = 2 pp.

For a binned ALE calculation, let $A_k$ be the rows whose observed feature falls in bin $k$, bounded by $z_{k-1}$ and $z_k$. Let $n_k=|A_k|$ and $K$ be the number of bins. Use the same other inputs at the two edges:

$$
d_k=\frac{1}{n_k}\sum_{i\in A_k}\bigl[f(z_k,x_{i,-j})-f(z_{k-1},x_{i,-j})\bigr],\qquad a_k=\sum_{\ell=1}^{k}d_\ell.
$$

The stepwise bin-weighted center is $c=(\sum_{k=1}^{K}n_k a_k)/(\sum_{k=1}^{K}n_k)$; the plotted level in bin $k$ is $a_k-c$. In the three-bin exercise the weights are 2, 3 and 5, so $c=\{2(-0.20)+3(0.10)+5(0.60)\}/10=0.29$ pp. The centered levels −0.49, −0.19 and +0.31 have a zero row-weighted mean. Avoid unsupported extrapolation when interpreting curves.

## 5. Predicted risk and expected euros (slides 52–57)

$G$ is the net gain in euros if the loan repays, and $L$ is the positive loss magnitude if it defaults. $p$ is the probability of default on the model’s scale. $V(p)$ is expected net gain in euros under the two-branch payoff assumption.

$$
V(p)=(1-p)G-pL=G-(G+L)p,\qquad p^*=\frac{G}{G+L}.
$$

The break-even probability $p^*$ is found by letting $V=0$ and solving for $p$, provided $G+L>0$. For fixed contract terms,

$$
V(p_1)-V(p_0)=-(G+L)(p_1-p_0).
$$

For R04, $G=120$ and $L=880$. $p_0=0.08$ gives $V=40$; $p_1=0.03$ gives $V=90$. The slope is −€10 per percentage point of PD. The review cutoff and break-even PD need not coincide.

## 6. Technical checks (slides 63–77)

Let $z$ denote logistic log odds, $e$ the base of natural logs, and $p=\sigma(z)$ the fitted probability. Since $\sigma$ is nonlinear, a log-odds SHAP term is not itself a probability difference.

$$
z=\ln\frac{p}{1-p},\qquad \sigma(z)=\frac{1}{1+e^{-z}},\qquad \frac{dp}{dz}=p(1-p).
$$

To explain PD, build all four **probability** values then recompute the Shapley average. The two probability terms in slide 65 are 2.56283 pp and 1.86163 pp. To translate them to euros with fixed $G,L$ and the very same probability game, multiply the probability-fraction terms by $-(G+L)$. If terms vary, treat payoff differences explicitly.

For a local surrogate let $f(x_r)$ be the original model queried on local record $r$, $g(x_r)$ the surrogate, and $w_r$ a nonnegative weight reflecting closeness to the query. A simple surrogate chooses its parameters to reduce $\sum_r w_r[f(x_r)-g(x_r)]^2$, with complexity controls as appropriate. The LIME example on slides 74–75 uses Gaussian weights with a bandwidth of 3 pp. At the two unused points (58% and 62%) the errors are +1.486 and −0.862 pp; their root mean square is 1.215 pp. The earlier, equal-weight comparison remains in the original lab notebook.

For complete derivations and Python figures for KernelSHAP, TreeSHAP, LIME, ALE and Integrated Gradients, use [Teach the Five Explainers](worked_explainers.md).

For the simplified marginal SAGE-style example, use the same donor game for all audit loans and let $L(S)$ be their Brier loss when inputs $S$ are revealed. Attribute the **improvement in loss** $w(S)=L(\emptyset)-L(S)$ rather than the predictions. Here the two allocations sum to about 0.018231 Brier units. This calculation uses outcomes; averaging absolute prediction contributions does not.

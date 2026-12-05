# Teaching five explainers with one credit case

**Lecture 10 · Slides 68–75, 80–81, 83–84**

Ask **“What explains the 8% estimated default risk for borrower R04?”** R04 has 70% utilization and a past-late flag of 1. The fitted tree splits at 60%. Its four profiles are low use/no late (2% PD), low use/late (3%), high use/no late (4%), and high use/late (8%). There were 100 fictional training loans per profile. Write **percent** for a risk score and **percentage points (pp)** for a change.

The [Python lab notebook](../notebooks/lecture_10_five_python_explainers.ipynb) contains the calculations and all 10 plots, with outputs already visible. To regenerate the figures, install [requirements.txt](../notebooks/requirements.txt) and run **python code/python_explainers.py** from the Week 10 folder (the script is in **code/**). The output folder includes PNG, SVG and [full-precision values](../results/five_explainers.json).

| What the class wants to know | Method | What to read |
|---|---|---|
| How do we split one score difference using model queries? | KernelSHAP | The minimizing value on the horizontal axis of a loss curve. |
| How can the fitted tree itself supply the masked scores? | TreeSHAP | Branch fractions, then a waterfall from the tree’s reference to R04’s score. |
| Can a simpler rule describe the model near a loan? | LIME | A local line, its proximity weights, and its fidelity errors. |
| How does the model use utilization over observed loans? | ALE | Centered changes over bins, not predictions for individuals. |
| How can we split a network’s score difference along a path? | Integrated Gradients | The area under each partial derivative, multiplied by that input’s change. |

## 1. KernelSHAP: split 6 points with a weighted regression

Slides 68–69: [mask queries](../figures/worked_methods/68_kernelshap_masks.png) · [objective curve](../figures/worked_methods/69_kernelshap_objective.png)

![KernelSHAP’s objective with its minimum at 3.5 percentage points](../figures/worked_methods/69_kernelshap_objective.png)

**Say:** “Cover up some inputs, fill them from a reference loan, and ask the model to re-score. Find the additive explanation that best fits the answers under the Shapley weighting rule.”

SHAP stands for Shapley additive explanations. Let $z=(z_U,z_L)$ be a mask. Use R04’s value when a mask entry is 1 and donor D01’s value when it is 0. $U$ is high utilization and $L$ is past late. The additive surrogate score is $g(z)=\phi_0+\phi_U z_U+\phi_L z_L$, with reference score $\phi_0$ and contributions $\phi_U,\phi_L$.

| Mask | Utilization source | Past-late source | Tree PD | Constraint or weight |
|---|---|---|---:|---|
| $(0,0)$ | D01, low | D01, no late | 2% | Exact reference |
| $(1,0)$ | R04, high | D01, no late | 4% | $1/2$ |
| $(0,1)$ | D01, low | R04, late | 3% | $1/2$ |
| $(1,1)$ | R04, high | R04, late | 8% | Exact prediction |

For an intermediate mask, the Shapley kernel is

$$
w(k)=\frac{m-1}{\binom{m}{k}\,k(m-k)},\qquad 0<k<m.
$$

$m$ counts the model inputs, $k$ counts the revealed inputs, and $\binom{m}{k}$ counts the masks with $k$ entries set to one. Here $m=2$, $k=1$, and $w(1)=1/(2\cdot1\cdot1)=1/2$. Handle the two endpoint masks as exact constraints: $\phi_0=2$ and $\phi_U+\phi_L=6$.

| Middle mask | Fitted score if utilization’s share is $a$ | Fit minus tree score |
|---|---:|---:|
| Utilization only | $2+a$ | $2+a-4=a-2$ |
| Past late only | $2+(6-a)$ | $2+6-a-3=5-a$ |

Minimize the weighted sum of squared residuals. The derivative $J'(a)$ measures how fast the loss changes as we change the utilization share:

$$
J(a)=\tfrac12(a-2)^2+\tfrac12(5-a)^2,\qquad
J'(a)=(a-2)-(5-a)=2a-7.
$$

The derivative is zero at $a=7/2=3.5$ pp and the curve has positive curvature. Utilization gets **3.5 pp**, past late gets **2.5 pp**, and $2+3.5+2.5=8$.

**Point to:** The lowest dot on the loss curve. Its horizontal value is the utilization contribution. Its height, 2.25 pp², is not a risk score. The additive surrogate fits both endpoints; the two middle scores still have residuals of +1.5 pp.

**Check:** If $a=2$, which mask fits exactly? The utilization-only mask. The late-only fitted score would be 6% instead of 3%.

## 2. TreeSHAP: read the training counts at each branch

Slides 70–71: [branch-count diagram](../figures/worked_methods/70_treeshap_branches.png) · [attribution waterfall](../figures/worked_methods/71_treeshap_waterfall.png)

![TreeSHAP waterfall from 4.25% to 8%](../figures/worked_methods/71_treeshap_waterfall.png)

**Say:** “A visible input tells us which branch to take. For a hidden input we average the scores of both branches using their training counts.”

At node $s$, let $n_s$ be its training count. Its two children have counts $n_L,n_R$ and recursively calculated scores $v_L,v_R$; here $L$ and $R$ label the left and right branches. The score for the subtree starting at $s$ is

$$
v_s=\frac{n_L}{n_s}\,v_L+\frac{n_R}{n_s}\,v_R
$$

when the split feature is hidden, and the score of the observed child otherwise. At a leaf, return the fraction of training defaults expressed as a percentage.

| Revealed inputs | How to walk the tree | Score |
|---|---|---:|
| Neither | Each of the four leaves has 100 of the 400 loans. Average 2, 3, 4 and 8. | 4.25% |
| Utilization | Follow the high branch. At the hidden late split, weight 4 and 8 by $100/200$ each. | 6.00% |
| Past late | At the hidden root, weight low and high by $200/400$. Then follow “late” in both branches, reading 3 and 8. | 5.50% |
| Both | Follow high, then late. | 8.00% |

For each feature, average the increment when it comes first and second:

$$
\phi_U=\tfrac12[(6.00-4.25)+(8.00-5.50)]=\tfrac12(1.75+2.50)=2.125\ \text{pp},
$$

$$
\phi_L=\tfrac12[(5.50-4.25)+(8.00-6.00)]=\tfrac12(1.25+2.00)=1.625\ \text{pp}.
$$

Here $U$ and $L$ in the attribution formulas label utilization and past late. The waterfall checks $4.25+2.125+1.625=8$.

**Point to:** The floating utilization bar. Its top, 6.375%, is the base plus the averaged contribution. It is not the 6% utilization-only masked score.

**Check:** Is 2.125 pp inconsistent with KernelSHAP’s 3.5 pp? No: those scores were compared against different references. With the same four mask scores in this example, the notebook’s KernelSHAP solution matches the TreeSHAP allocations. The notebook enumerates the masks of a two-input tree; production TreeSHAP is more efficient.

## 3. LIME: fit a local rule and check how well it imitates the model

Slides 74–75: [proximity weights](../figures/worked_methods/74_lime_proximity_weights.png) · [fitted line and errors](../figures/worked_methods/75_lime_fit_and_residuals.png)

![LIME’s local line compared with the tree’s 60% step](../figures/worked_methods/75_lime_fit_and_residuals.png)

**Say:** “We zoom in on a loan at 60% utilization where the tree jumps. We want a simpler explanation, but we have to measure how much it distorts the actual model.”

LIME stands for Local Interpretable Model-agnostic Explanations. This related loan is at 60% rather than R04’s 70%. Keep past late at 1. A probe $k$ has utilization $u_k$ and original model score $r_k$. Its weight is

$$
w_k=\exp\!\left[-\frac{(u_k-u_0)^2}{2\sigma^2}\right],
\qquad u_0=60,\quad\sigma=3.
$$

$u_0$ is the utilization being explained. $\sigma$ is the bandwidth in percentage points of utilization. For probe 55 the distance is −5, so $w=\exp(-25/18)=0.24935$. At 60 the distance is zero, so the weight is 1.

| Probe utilization | Distance $d_k=u_k-u_0$ | Original tree PD $r_k$ | Weight $w_k$ |
|---:|---:|---:|---:|
| 55% | −5 pp | 3% | 0.24935 |
| 59% | −1 pp | 3% | 0.94596 |
| 60% | 0 pp | 8% | 1.00000 |
| 65% | +5 pp | 8% | 0.24935 |

Fit $g(u)=a+b(u-u_0)$ by minimizing $J(a,b)=\sum_{k=1}^{4}w_k[r_k-g(u_k)]^2$. The intercept $a$ is the surrogate score at 60%; the slope $b$ is its PD-point change per point of utilization. This one-feature teaching example does not need a complexity penalty. The normal equations, which follow by setting the two derivatives of $J$ to zero, are

$$
a\sum_k w_k+b\sum_k w_k d_k=\sum_k w_k r_k,\qquad
a\sum_k w_k d_k+b\sum_k w_k d_k^2=\sum_k w_k d_k r_k.
$$

The rounded left-hand coefficients are $(2.444664,-0.945959)$ and $(-0.945959,13.413570)$. The right-hand values are $13.580753$ and $3.395927$. Solve to get $a=5.811825$ and $b=0.663036$. Python solves the same problem by multiplying each design row and response by $\sqrt{w_k}$ before ordinary least squares.

**Point to:** The two dashed residuals. At unused probe 58, $g(58)=5.811825-2(0.663036)=4.4858$ vs. 3% in the tree. At unused probe 62, $g(62)=7.1379$ vs. 8%. The root mean squared deviation from the tree is $\sqrt{[(1.4858)^2+(-0.8621)^2]/2}=1.215$ pp. This measures **fidelity to the tree**, not accuracy against default outcomes.

**Check:** Does the slope imply that one more utilization point raises the original model’s risk by 0.663 pp everywhere? No. For a late borrower the tree is flat on each side and jumps 5 pp at 60%.

## 4. ALE: measure and accumulate changes within observed bins

Slides 80–81: [observed loans and edge probes](../figures/worked_methods/80_ale_loans_and_edges.png) · [centered curve](../figures/worked_methods/81_ale_accumulated_and_centered.png)

![Running and centered accumulated local effects](../figures/worked_methods/81_ale_accumulated_and_centered.png)

**Say:** “Accumulated local effects use borrowers observed in each part of the utilization range. We no longer divide one borrower’s score; we ask how the model score typically moves across that range.”

Let $I_k$ be the set of row indices for bin $k$, $n_k$ its row count, $e_{k-1},e_k$ its edges, $\ell_i$ the past-late flag of row $i$, and $r(u,\ell)$ the tree score for utilization $u$ and flag $\ell$. Score each row at both edges with the same flag, subtract, and average:

$$
d_k=\frac{1}{n_k}\sum_{i\in I_k}\big[r(e_k,\ell_i)-r(e_{k-1},\ell_i)\big].
$$

| Bin | Loan utilization and past late | Lower to upper PD | Mean local difference |
|---|---|---|---:|
| $[20,55)$ | R01: 20%, no; R02: 45%, yes | 2% → 2%; 3% → 3% | 0 pp |
| $[55,67)$ | R03: 65%, no | 2% → 4% | +2 pp |
| $[67,80]$ | R04: 70%, yes | 8% → 8% | 0 pp |

Let $a_k$ be the running total through bin $k$, $j$ the bin index in the sums, and $\bar a$ the row-weighted average of those totals:

$$
a_k=\sum_{j=1}^k d_j,\qquad
\bar a=\frac{\sum_j n_j a_j}{\sum_j n_j},\qquad
\mathrm{ALE}_k=a_k-\bar a.
$$

Totals are $(0,2,2)$. The center is $[2(0)+1(2)+1(2)]/(2+1+1)=1$. Subtract 1 from each bin to get **−1, +1, +1 pp**. The resulting row-weighted average is zero.

**Point to:** The 55–67% bin on both plots. The bin comparison crosses 60%, holding R03’s late flag fixed. The visible rise of 2 pp is an edge-to-edge comparison in this bin. The position of the drawn step on the bin edge is a plotting convention.

**Check:** Does −1 pp mean negative estimated PD? No. The vertical axis shows an accumulated model-score change with a centered origin.

## 5. Integrated Gradients: integrate the two gradients along a baseline path

Slides 83–84: [input path and score](../figures/worked_methods/83_ig_input_path_and_score.png) · [partial derivatives and area](../figures/worked_methods/84_ig_partials_and_area.png)

![The shaded area under the two identical partial derivatives](../figures/worked_methods/84_ig_partials_and_area.png)

**Say:** “Take the network from a 2% reference to the 8% score, and watch how steep the model is with respect to each input as we move.”

This *separate* model is a one-unit network. Let $x=(x_1,x_2)$ be its input values, $x^0=(0,0)$ the reference, and $x=(1,1)$ the inputs for R04. The network outputs $r(x)=2+6\max(0,x_1+x_2-1)$ in percent units. The max clips a negative number to 0; this is a rectified linear unit.

$$
x(\alpha)=x^0+\alpha(x-x^0),\qquad 0\leq\alpha\leq1.
$$

$\alpha$ measures progress along the straight path. Both inputs equal $\alpha$ in this example, so the argument inside the max is $2\alpha-1$. The unit turns on after $\alpha=1/2$. The integrated gradient for feature $j$ is

$$
\mathrm{IG}_j=(x_j-x_j^0)\int_0^1[\partial_j r]\big(x(\alpha)\big)\,d\alpha.
$$

$[\partial_j r](x(\alpha))$ is the slope when only input $j$ moves, evaluated at that path point; it is not the slope with respect to $\alpha$. It is 0 on the first half, when the unit is off, and 6 PD points per input unit on the second half. The derivative at the single kink does not affect the integral. The area is $0(1/2)+6(1/2)=3$; each input changes by 1, giving **3 pp for high use and 3 pp for past late**. Check the sum: $2+3+3=8$.

**Point to:** The diagonal in input space; then the shaded rectangle under the partial derivative. Moving both inputs together gives a path slope of 12 after activation, but each single-input partial slope is 6. Python checks the integral using 1,000 midpoint steps.

**Check:** Can the borrower actually set “past late” to 0.5? No. The interpolation is a calculation inside the model, not an available borrower action.

## Which output answers which question?

KernelSHAP and TreeSHAP assign a difference relative to a stated reference; changing the reference can change the shares. Integrated Gradients does the same for a model with useful derivatives along a path. LIME approximates a *local* response and needs a fidelity check. ALE summarizes a *sample-level* pattern. None of these methods establishes causality or substitutes for the lender’s decision policy.

### Primary references

- [Lundberg & Lee, *A Unified Approach to Interpreting Model Predictions* (2017)](https://proceedings.neurips.cc/paper_files/paper/2017/hash/8a20a8621978632d76c43dfd28b67767-Abstract.html) — Theorem 2 gives the Shapley kernel.
- [Lundberg et al., *From local explanations to global understanding with explainable AI for trees* (2020)](https://doi.org/10.1038/s42256-019-0138-9) — see also [TreeExplainer’s background options](https://shap.readthedocs.io/en/latest/generated/shap.TreeExplainer.html).
- [Ribeiro, Singh & Guestrin, *Why Should I Trust You?* (2016)](https://arxiv.org/abs/1602.04938) — a locally weighted interpretable surrogate.
- [Apley & Zhu, *Visualizing the Effects of Predictor Variables in Black Box Supervised Learning Models* (2020)](https://arxiv.org/abs/1612.08468) — local differences, accumulation, and centering.
- [Sundararajan, Taly & Yan, *Axiomatic Attribution for Deep Networks* (2017)](https://proceedings.mlr.press/v70/sundararajan17a.html) — path-integrated derivatives and completeness.

# Worked mathematics: one credit tree and its metrics

Data: I-Cheng Yeh, [Default of Credit Card Clients](https://doi.org/10.24432/C55S3H), UCI Machine Learning Repository. One observation is a card client in the September 2005 snapshot in Taiwan. Default on payment in the following month is the positive outcome. Stratify the 30,000 clients into 18,000 fit, 6,000 validation and 6,000 test accounts. There are 3,982, 1,327 and 1,327 defaults, respectively. No partition denotes a new calendar period.

## 1. Fit a tree: variable, cutoff and stopping rule

The three candidates are September delay, September bill divided by the credit limit, and credit limit. [The data dictionary](../data/README.md) gives the bands. The groups are fixed before fitting. In any node, order the groups **present in that node** and test each boundary between adjacent groups. The root has two boundaries per variable, or six candidates. Each boundary gives one if/else rule. An account goes left if the condition holds and right otherwise. For delay, the two candidate conditions are “no positive delay” and “at most one month late.” The notebook represents those groups numerically for fitting, so its stored cutoffs are 0.5 and 1.5; both map back to these same conditions.

### Gini and entropy

At each fit node, $p=d/n$ is the **observed** fraction of $d$ default labels among $n$ fit accounts. It is not a model forecast. The root uses all 18,000 fit accounts; a proposed left or right child uses only its assigned accounts. The two impurity criteria are:

$$
G(p)=1-p^2-(1-p)^2=2p(1-p)
$$

$$
H(p)=-p\log_2(p)-(1-p)\log_2(1-p)
$$

Gini is the probability that two independent draws from the node's fitted class mix differ. It ranges from zero to 0.5 for a binary label. Entropy measures label uncertainty in bits and ranges from zero to one bit. Define $0\log_2(0)=0$. Both peak at a 50:50 mix. Fit using one criterion; do not add the two.

At the root there are 3,982 defaults and 14,018 non-defaults, so $p=3982/18000$ and $1-p=14018/18000$. Substituting the counts gives:

$$
G(\mathrm{root})=1-\left[(3982/18000)^2+(14018/18000)^2\right]\approx0.344566
$$

For entropy, substitute the same observed fractions. The default and non-default terms are about 0.4815 and 0.2809 bits. Calculate the result with unrounded shares:

$$
H(\mathrm{root})=-(3982/18000)\log_2(3982/18000)-(14018/18000)\log_2(14018/18000)\approx0.762393
$$

Next, propose the rule “at most one month late” and recompute the observed proportions and both impurities on its two sides:

| Node | Defaults | Accounts | Default rate | Gini | Entropy (bits) |
|---|---:|---:|---:|---:|---:|
| Parent | 3,982 | 18,000 | 22.12% | 0.344566 | 0.762393 |
| Left (at most one month late) | 2,681 | 16,131 | 16.62% | 0.277157 | 0.648942 |
| Right (two or more months late) | 1,301 | 1,869 | 69.61% | 0.423094 | 0.886013 |

### Weighted gain and variable choice

For impurity $I$, a split lowers the parent impurity by

$$
\Delta I=I_{\mathrm{parent}}-
\frac{n_L I_L+n_R I_R}{n_L+n_R}
$$

Here $L$ and $R$ label the left and right children and $n_L$ and $n_R$ count clients. Weight by clients, **not** equally by child. For the above cutoff, the post-split Gini is approximately $(16131/18000)(0.277157)+(1869/18000)(0.423094)\approx0.292311$. The drop is about 0.052255. The same weights give entropy $(16131/18000)(0.648942)+(1869/18000)(0.886013)\approx0.673558$. Information gain is $0.762393-0.673558\approx0.088835$ bits.

| Feature | Left-side rule | Gini drop | Entropy drop (bits) |
|---|---|---:|---:|
| September delay | No positive delay | 0.046198 | 0.086061 |
| **September delay** | **At most one month** | **0.052255** | **0.088835** |
| Bill / limit | Below 25% | 0.002633 | 0.005564 |
| Bill / limit | Below 75% | 0.001819 | 0.003712 |
| Credit limit | At most 50,000 NTD | 0.005773 | 0.011488 |
| Credit limit | At most 150,000 NTD | 0.007014 | 0.015020 |

Both criteria select “at most one month late” here. This is a greedy search: the program maximises the permitted gain in the current node.

### Recursion and refusal to split

- **Left, 16,131 accounts:** separate the no-positive-delay group from the one-month group. This yields a local Gini gain of 0.009346, larger than any of the bill or limit candidates in this branch.
- **Right, 1,869 accounts:** delay is constant. Bill-to-limit below 25% would create a child of 362, and credit limit at most 150,000 NTD a child of 409. Both are below the 750 minimum. The eligible bill-to-limit split at 75% yields 957 and 912 clients, with gain 0.001651. The other eligible credit limit cut has gain 0.000419.
- **Global gain floor:** scikit-learn multiplies local gain by the fraction of all fit accounts at the node. The right gain is $1869/18000$ times 0.001651, about 0.000171. It passes the case's 0.000001 floor, but not a floor of 0.001. A floor of 0.010000 stops both depth-one children and retains only the root split.
- **Depth:** the worked tree stops at depth two. If no split satisfies all configured constraints, keep the existing node as a leaf. A pure node also stops. A strictly positive floor excludes zero-gain splits; do not assume a zero floor always does.

### Leaf rates are predictions

| Leaf | Training rule | Fit defaults / clients | Predicted PD |
|---|---|---:|---:|
| A | No positive delay | 1,935 / 13,923 | 13.898% |
| B | One month late | 746 / 2,208 | 33.786% |
| C | 2+ months and bill / limit below 75% | 693 / 957 | 72.414% |
| D | 2+ months and bill / limit at least 75% | 608 / 912 | 66.667% |

The prediction for a new client assigned to leaf $l$ is $\hat p_l=d_l/n_l$, with $d_l$ the default count and $n_l$ the fit count **of that terminal leaf**. Test client 32 was two or more months late and had a statement/limit of 61.04%, so goes to leaf C. Test client 105 was in the same delay group but had a statement/limit of 94.48%, so goes to leaf D. Their actual labels are 1 and 0. The tree did not use them when assigning scores. The conditional ordering for the bill ratio is associational, not causal.

![Fitted two-level tree](../figures/01_complete_credit_tree.png)

## 2. Weight of Evidence and Information Value

Use the original three delay bins on **fit accounts**, irrespective of the tree's right branch rule. There are 14,018 non-defaults and 3,982 defaults. Let $g_b$ be a bin's share of all non-defaults and $d_b$ its share of all defaults. With the non-default-over-default sign convention:

$$
\mathrm{WoE}_b=\ln(g_b/d_b),\qquad
\mathrm{IV}=\sum_b(g_b-d_b)\mathrm{WoE}_b
$$

| Delay band | Non-defaults | Defaults | Non-default share | Default share | WoE | IV part |
|---|---:|---:|---:|---:|---:|---:|
| No positive delay | 11,988 | 1,935 | 0.855186 | 0.485937 | 0.565241 | 0.208715 |
| One month late | 1,462 | 746 | 0.104294 | 0.187343 | −0.585723 | 0.048643 |
| 2+ months | 568 | 1,301 | 0.040519 | 0.326720 | −2.087325 | 0.597394 |
| Total | 14,018 | 3,982 | 1 | 1 | — | **0.854753** |

For 2+ months, the within-bin default rate is 1,301/1,869 = 69.61%; the share of all defaults is 1,301/3,982 = 32.67%. Compare the latter to 568/14,018 = 4.05% of non-defaults. The ratio gives negative WoE, and multiplying two negative terms gives a positive IV contribution.

**When to use it:** WoE maps a bin to a scorecard feature; IV screens a binned feature before model fitting. Bill-to-limit has IV 0.0482 against delay's 0.8548, yet bill-to-limit wins one branch. IV is bin- and sample-dependent. It is neither the entropy drop, the model Gini, nor evidence against leakage. If a class count is zero, merge bins or document the pseudocount and renormalise both distributions. All displayed bins have positive counts in both classes.

## 3. Freeze a decision before test

Before examining test results, require at most 1,800 validation reviews (30% of 6,000) and minimise the classroom cost $FP+5FN$. For each possible exact cutoff, flag scores **at or above** it. Include all ties. Validation selects $746/2208\approx0.337862$: 1,380 reviews, 696 false referrals and 643 missed defaults, cost 3,911 units. Test uses the same **unrounded** cutoff.

| Actual on test | Review | Do not review | Total |
|---|---:|---:|---:|
| Default | TP = 698 | FN = 629 | 1,327 |
| No default | FP = 663 | TN = 4,010 | 4,673 |
| Total | 1,361 | 4,639 | 6,000 |

| Operating metric | Test calculation | Use and caveat |
|---|---|---|
| Accuracy | (698 + 4,010) / 6,000 = **78.47%** | Overall hit rate. No-review already gives 77.88%, missing every default. |
| Recall | 698 / 1,327 = **52.60%** | Default capture. Does not measure false referrals. |
| Specificity | 4,010 / 4,673 = **85.81%** | Share of non-defaults spared. Complement is FPR. |
| False-positive rate | 663 / 4,673 = **14.19%** | Unnecessary referral risk among non-defaults. The false share of flags uses 1,361 instead. |
| Precision | 698 / 1,361 = **51.29%** | Default share in the queue. Sensitive to prevalence. |
| F1 | 2 × 698 / (2 × 698 + 663 + 629) = **0.5193** | Combines precision and recall, omits true negatives and costs. |
| Balanced accuracy | (52.60% + 85.81%) / 2 = **69.21%** | Mean of recall and specificity, independent of class weights in a binary sample. |
| Review rate | 1,361 / 6,000 = **22.68%** | Staffing volume. Future cohort capacity still needs a check. |
| Lift | 51.29% / 22.12% = **2.32×** | Queue's risk enrichment over test prevalence, at the stated review rate. |
| Policy cost | 663 + 5 × 629 = **3,808 units** | Business comparison under stated assumptions. No-review cost is 6,635. |
| Illustrative expected loss | (693/957) × 40% × 20,000 NTD ≈ **5,793 NTD** | For test client 32, using assumed LGD and EAD, not actual loss. Align the PD, LGD and EAD horizons. |

## 4. Ranking metrics from exactly the same scores

| Added leaf | Fit PD | New test defaults | New test non-defaults | Cumulative recall (TPR) | Cumulative FPR | Precision |
|---|---:|---:|---:|---:|---:|---:|
| C | 72.414% | 233 | 94 | 17.56% | 2.01% | 71.25% |
| D | 66.667% | 207 | 108 | 33.16% | 4.32% | 68.54% |
| B | 33.786% | 258 | 461 | 52.60% | 14.19% | 51.29% |
| A | 13.898% | 629 | 4,010 | 100% | 100% | 22.12% |

- **ROC and AUC:** Plot FPR horizontally and TPR vertically. The origin flags none; the endpoint flags all. AUC is the probability the default has the higher score in a random default/non-default pair, with half-credit for ties. In the top leaf, each of 233 defaults beats 4,579 non-default scores and ties 94, contributing $233(4579+94/2)=1077858$ pair credits. Sum across leaves and divide by $1327\times4673$ for **AUC 0.7047**. Useful for rank order, not the probability scale or a cutoff.
- **Discrimination Gini:** $2(0.704673)-1=0.4093$. A useful rescaling in credit reporting with 0 at no discrimination. It is not node Gini impurity.
- **Precision–recall and AP:** Compare queue precision across capture levels. AP multiplies each **increase** in recall by the resulting precision, then sums. Top leaf contributes $(233/1327)(233/327)\approx0.1251$. All four sum to **0.4366**. The constant-score baseline is the test prevalence, 0.2212. AP is not trapezoidal PR area.
- **KS:** With higher meaning riskier, take the largest gap of TPR minus FPR across score groups. Here it is $698/1327-663/4673=0.3841$, or **38.41 percentage points**. This is a ranking diagnostic, not a reason to reselect the decision on test.

![ROC and precision–recall on test](../figures/02_ranking_on_test.png)

## 5. Probability quality on the same 6,000 clients

For client $i$, $p_i$ is its assigned fit PD and $y_i$ the realised 0/1 test label:

$$
\mathrm{Brier}=\frac{1}{n}\sum_i(p_i-y_i)^2
$$

For leaf C, sum $233(1-693/957)^2+94(693/957)^2$. Repeat for all leaves, then divide by 6,000. The result is **0.1413**. With fit prevalence 3,982/18,000 as a constant prediction the result is **0.1723**. Lower is better on identical outcomes. Brier measures overall probability accuracy, not calibration alone.

$$
\mathrm{LogLoss}=-\frac{1}{n}\sum_i[y_i\ln(p_i)+(1-y_i)\ln(1-p_i)]
$$

For client 105, $p=2/3$ and $y=0$ give $-\ln(1/3)=1.0986$. Log loss for all test accounts is **0.4517** versus **0.5284** with a constant fit PD. Lower is better; confident errors receive high penalties. Values of zero or one at the wrong class have unbounded theoretical loss; implementations clip probabilities.

**Reliability:** Leaf C predicts 72.414% and observes 233/327 = 71.25%. Leaf B predicts 33.786% and observes 258/719 = 35.88%. Compare agreement and report group counts. This holdout does not establish reliability on a later calendar cohort.

![Reliability by leaf](../figures/03_leaf_reliability.png)

## References

- [UCI dataset and licence](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients)
- [scikit-learn decision trees and classification criteria](https://scikit-learn.org/stable/modules/tree.html)
- [Tree constraints and the global impurity floor](https://scikit-learn.org/stable/modules/generated/sklearn.tree.DecisionTreeClassifier.html)
- [Binning statistics and information value](https://gnpalencia.org/optbinning/tutorials/tutorial_binary.html)
- [scikit-learn classification metrics](https://scikit-learn.org/stable/modules/model_evaluation.html)
- [Probability calibration](https://scikit-learn.org/stable/modules/calibration.html)

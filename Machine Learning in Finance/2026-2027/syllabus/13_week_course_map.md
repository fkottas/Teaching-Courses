# Machine Learning in Finance: complete 13-week material map

This map follows the syllabus supplied for the 2026–2027 academic year. The course uses supervised learning throughout. The optional Isolation Forest item in the syllabus is omitted from the core route so the course remains focused on supervised prediction.

## Assessment

| Component | Weight |
|---|---:|
| Weekly exercises, including DataCamp practice and Colab notebooks | 20% |
| Capstone project | 40% |
| Final examination | 40% |
| Bonus exercise | up to +10% |

The regular assessment totals 100%. The bonus can raise the maximum course total to 110%.

## Week 1 — Python Foundations I

**Theory:** Google Colab and Jupyter notebooks, variables, data types, operators, conditions, loops, functions, file handling, package use, descriptive statistics, and introductory visualisation.

**Financial application:** Load a public financial dataset, define the observation unit, calculate descriptive statistics, calculate returns, and produce labelled charts.

**Colab examples:** arithmetic and percentage conventions, lists/tuples/dictionaries/sets, indexing and slicing, `if/elif/else`, `for`, `range`, `enumerate`, `zip`, `while`, functions with docstrings, CSV loading, grouping, correlations, and visualisation.

**Weekly exercise:** A reproducible notebook with basic programming tasks, grouped descriptive statistics, two visualisations, and interpretation.

## Week 2 — Python Foundations II: NumPy and Pandas

**Theory:** NumPy arrays, Pandas DataFrames, indexing, filtering, joins, grouping, transformations, missing values, correlations, and exploratory data analysis.

**Financial application:** Explore a real credit-risk table and document distributions, data types, missingness, class balance, and relationships.

**Colab examples:** vectorised operations, boolean masks, `loc` and `iloc`, `merge`, `groupby`, `pivot_table`, `assign`, `value_counts`, missingness tables, correlation matrices, and EDA charts.

**Weekly exercise:** Complete EDA and identify material data-quality issues.

## Week 3 — Data Cleaning and Preprocessing

**Theory:** Missing values, duplicates, outliers, scaling, categorical encoding, preprocessing pipelines, and `ColumnTransformer`.

**Financial application:** Prepare a credit-risk modelling table without leaking information from the validation or test sample.

**Colab examples:** train/test split, numeric and categorical column lists, `SimpleImputer`, `StandardScaler`, `OneHotEncoder`, `Pipeline`, `ColumnTransformer`, and transformed feature names.

**Weekly exercise:** Build a complete preprocessing pipeline and document the data-quality changes.

## Week 4 — Feature Engineering for Financial Data

**Theory:** Feature construction, financial ratios, interaction terms, nonlinear transformations, feature selection, domain knowledge, and leakage prevention.

**Financial application:** Create features for credit-risk and fraud-risk prediction with an explicit time definition.

**Colab examples:** utilisation ratios, log transformations, rolling variables, lagged values, interactions, date features, target timing, and leakage checks. The grouped credit variables support the Week 6 worked example on binning, WoE and Information Value.

**Weekly exercise:** Design and evaluate six to ten predictive variables.

## Week 5 — Logistic Regression for Credit Risk

**Theory:** Binary classification, odds, log-odds, logistic function, likelihood, maximum likelihood estimation, gradient optimisation, class imbalance, class weighting, L1/L2/Elastic-Net regularisation, coefficient interpretation, calibration, and diagnostics.

**Mathematics:**

$$
p_i=P(Y_i=1\mid\mathbf{x}_i)=\sigma(\eta_i)=\frac{1}{1+e^{-\eta_i}},\qquad \eta_i=\beta_0+\mathbf{x}_i^{\top}\boldsymbol{\beta}.
$$

$$
\ell(\boldsymbol{\beta})=\sum_{i=1}^{n}\left[y_i\log(p_i)+(1-y_i)\log(1-p_i)\right].
$$

**Financial application:** Probability of Default modelling.

**Weekly exercise:** Compare regularised logistic models using cross-validation.

## Week 6 — Decision trees, ensembles and credit-risk metrics

**Theory and case:** Fit a shallow tree to a historical credit-card case using candidate if/else rules, observed class shares, Gini and entropy. Compare WoE and Information Value, then evaluate held-out discrimination, calibration, review volume and cost. Work through bagging, random forests, out-of-bag prediction and introductory gradient boosting.

**Teaching date:** Wednesday, 2 December 2026, 15:00–18:00 Athens time (Europe/Athens).

**Released material:** [Week 6 presentation, notebook, data and assignment](../lectures/week-06/README.md).

## Weeks 7–13: planned topics, laboratories and deliverables

Read the [detailed roadmap](remaining_lecture_plan.md) and [updated timetable](../lectures/README.md).

### Week 7 — Boosting: split gain, leaf updates and regularisation

**Teaching date:** Monday, 7 December 2026, 15:00–18:00 Athens time (Europe/Athens).

AdaBoost reweighting, residual split selection, regularised Newton gains, missing-value routing, histograms, LightGBM and CatBoost. Use random forest only as a benchmark.

[Week 7 outline](../lectures/week-07/README.md).

### Week 8 — Alternative models, stacking and statistical comparison

**Teaching date:** Wednesday, 9 December 2026, 15:00–18:00 Athens time.

Logistic additive splines, k-nearest neighbours, SVM and Naive Bayes. Compare the best pre-specified single model, an equal-weight blend and an out-of-fold stack. Use paired tests and intervals to distinguish sampling uncertainty from a material improvement.

[Week 8 outline](../lectures/week-08/README.md).

### Week 9 — PSI, stability and financial performance

**Teaching date:** Monday, 14 December 2026, 15:00–18:00 Athens time.

Use fixed-bin PSI and monthly mature default rates for stability. Compare review capacity, expected loss and costs, or net return, turnover and drawdown, for the frozen models. Formal model-superiority tests remain in Week 8.

[Week 9 outline](../lectures/week-09/README.md).

### Week 10 — Explainable AI and model explanations

**Teaching date:** Tuesday, 15 December 2026, 15:00–18:00 Athens time.

Use global and local explanations, permutation importance, PDP/ICE or ALE, and SHAP. Check attribution scale, stability, correlations and the limits of interpretation.

[Week 10 outline](../lectures/week-10/README.md).

### Week 11 — Credit Model Validation and Monitoring

Replay an implementation discrepancy, test an adjustment on later mature loans, and compare the effect of a fixed lending cap with stress on the same book. Submit an independent validation memo.

[Open the published Week 11 package](../lectures/week-11/README.md). Teaching date: Wednesday, 16 December 2026, 15:00–18:00 Athens time.

### Week 12 — Neural Networks for Financial Prediction

Follow one borrower through a forward pass, binary cross-entropy, gradient descent and backpropagation. Verify the nine-parameter update in Python. Optionally compare convolutional, recurrent and attention-based architectures and test neural and non-neural baselines on the same financial data.

[Open the published Week 12 materials](../lectures/week-12/README.md). Teaching date: Wednesday, 23 December 2026, 15:00–18:00 Athens time.

### Week 13 — Capstone project presentations

Present a supervised project and defend the validation, results and limitations. Up to five projects present, with 15–30 minutes for each presentation and 15–30 minutes for code Q&A. Submit the reproducible project materials.

[Week 13 presentation program](../lectures/week-13/README.md). In person on Wednesday, 3 February 2027, 15:00–18:00 Athens time. Room and team order to be announced.

## Final examination

**Wednesday, 10 February 2027.** 25 multiple-choice questions in 75 minutes. Bring a calculator. See the [exam details](../README.md#final-examination).

# Lecture 8 — Classification models, stacking and statistical comparison

Machine Learning in Finance · MPhil in Economics · National and Kapodistrian University of Athens  
Dr Ferdinantos Kottas · **Wednesday, 9 December 2026, 15:00–18:00 Athens time (Europe/Athens)**  
Materials published 2 December 2026.

Work through KNN, support vector machines and Bayesian classification from inputs to decisions. Then build a cross-fitted stack and use matched repeated cross-validation to decide which performance differences the data support.

| Material | Open |
|---|---|
| Editable presentation | [Download PowerPoint](https://github.com/fkottas/Teaching-Courses/raw/refs/heads/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-08/slides/Lecture_08_Classification_Models_and_Statistical_Comparison_2026-2027.pptx) · [Slide guide](slides/README.md) |
| Executed Python labs | [Classifier decisions](notebooks/lecture_08_classification_decisions.ipynb) · [Colab](https://colab.research.google.com/github/fkottas/Teaching-Courses/blob/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-08/notebooks/lecture_08_classification_decisions.ipynb) · [Repeated CV and testing](notebooks/lecture_08_repeated_cv_model_comparison.ipynb) · [Colab](https://colab.research.google.com/github/fkottas/Teaching-Courses/blob/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-08/notebooks/lecture_08_repeated_cv_model_comparison.ipynb) |
| Worked mathematics | [Derivations and solved examples](reference/mathematics.md) · [Equations by slide](reference/slide_equations.md) |
| Credit-risk case study | [Data dictionary](data/README.md) · [CSV](data/uci_credit_card_week06.csv) · [Results and how to read them](reference/results.md) |
| Weekly assignment | [Assignment brief](assignment/README.md) |
| Local setup and credits | [Lab instructions](notebooks/README.md) · [Dependencies](requirements.txt) · [Figure sources](reference/figure_sources.md) |

GitHub may not preview PowerPoint files. Download the deck to present or edit it. For browser study, use the slide guide, mathematics notes and executed labs.

| Slides | Worked material |
|---:|---|
| 4–17 | Standardise, rank and vote on four example accounts |
| 18–33 | Derive the margin and hinge loss, then calculate a kernel score and calibrated probability |
| 34–48 | Trace fraud alerts through Bayes' rule, then solve a Gaussian decision boundary |
| 49–60 | Compare additional classifiers and construct a cross-fitted stack |
| 61–89 | Compare ten pipelines on the same 25 splits using 45 paired tests; distinguish significance from useful gain |
| 90 | Weekly assignment, the only unsolved task |

The credit-card data are a single historical snapshot. These comparisons concern the tested pipelines, the primary log-loss metric and this resampling design. They are not an evaluation on a future credit cohort.

[Back to the lecture index](../README.md)

## Optional longitudinal extension

[One portfolio, four modeling decisions](../../case-studies/longitudinal_credit_case.ipynb) uses the Week 9 three-month synthetic case across temporal validation, calibration, economics, explanations, monitoring and a neural benchmark. It is separate from any 12-month case in this lecture. The extension notebook is supplied as runnable source pending execution QA.

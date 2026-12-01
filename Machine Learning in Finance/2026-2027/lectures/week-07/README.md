# Lecture 7 — Boosting: split gain, leaf updates and regularisation

Machine Learning in Finance · MPhil in Economics · National and Kapodistrian University of Athens  
Dr Ferdinantos Kottas · **Wednesday, 9 December 2026, 15:00–18:00 Athens time (Europe/Athens)**  
Materials published 1 December 2026.

The lecture follows the same accounts from their starting forecasts through two AdaBoost rounds, squared-error and quantile leaves, and regularised Newton updates. The final case reconstructs a fitted XGBoost split on historical credit-card data and shows when different boosting families are worth comparing.

| Material | Open |
|---|---|
| Editable presentation | [Download PowerPoint](https://github.com/fkottas/Teaching-Courses/raw/refs/heads/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-07/slides/Lecture_07_Boosting_Split_Gain_and_Leaf_Updates_2026-2027.pptx) · [Slide guide](slides/README.md) |
| Executed Python lab | [View notebook](notebooks/lecture_07_boosting.ipynb) · [Open in Colab](https://colab.research.google.com/github/fkottas/Teaching-Courses/blob/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-07/notebooks/lecture_07_boosting.ipynb) |
| Formula derivations and solved arithmetic | [Mathematics](reference/mathematics.md) · [Model choice and further worked examples](reference/model_choice_and_mathematics.md) |
| Historical credit-card data | [Data dictionary](data/README.md) · [CSV](data/uci_credit_card_week06.csv) |
| Weekly assignment | [Assignment brief](assignment/README.md) |
| Local setup | [Lab instructions](notebooks/README.md) · [Dependencies](requirements.txt) |

GitHub may not preview PowerPoint files. Use **Download PowerPoint** to open and edit the deck locally, or use the slide guide and mathematics notes to study in the browser.

## Worked examples in the lecture

| Slides | Start from |
|---|---|
| 3–20 | Probability and odds, AdaBoost weights, two fitted rounds and a multiclass example |
| 21–33 | Squared-error leaf updates, candidate splits and a recovery quantile |
| 34–43 | Logistic slope, curvature and an exact fixed-leaf update |
| 44–64 | Regularised split gain, shrinkage and the complete route to loan C’s 13.52% PD |
| 65–85 | The fitted credit-risk tree, histogram splits, LightGBM and CatBoost |
| 88–90 | Model choice and fair constrained comparisons |

The historical data are a single account snapshot and the test sample is an account holdout, not a forward-in-time validation. The separate CatBoost simulation demonstrates the effect of seen versus new groups. All in-class examples are solved; the weekly assignment is the unsolved task.

[Back to the lecture index](../README.md)

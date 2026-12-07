# Lecture 10 — Explainable AI for Credit Decisions

Machine Learning in Finance · MPhil in Economics · National and Kapodistrian University of Athens

Dr Ferdinantos Kottas · **Tuesday, 15 December 2026, 15:00–18:00 Athens time (Europe/Athens)** · Materials published 5 December 2026.

Why does fictional loan **R04** go to manual review? Start with two facts: the model predicts **8%** default risk, and the bank sends files at or above **7%** to review. Then ask which inputs account for the score, which the model relies on across loans, and what the decision is worth under different contract terms.

| Material | Open |
|---|---|
| Editable presentation · 90 slides | [Download PowerPoint](https://github.com/fkottas/Teaching-Courses/raw/refs/heads/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-10/slides/Lecture_10_Explainable_AI_for_Credit_Decisions_2026-2027.pptx) · [Slides and notes](slides/README.md) · [Slide index](slides/slide_index.md) |
| Browser reading | [Follow R04 from prediction to decision](reference/lecture_guide.md) · [Mathematics](reference/mathematics.md) · [Copyable formulas by slide](reference/equations_by_slide.md) |
| Core Python lab | [View executed notebook](notebooks/lecture_10_credit_decision_explanations.ipynb) · [Open in Colab](https://colab.research.google.com/github/fkottas/Teaching-Courses/blob/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-10/notebooks/lecture_10_credit_decision_explanations.ipynb) |
| Five Python explainers | [View executed notebook](notebooks/lecture_10_five_python_explainers.ipynb) · [Open in Colab](https://colab.research.google.com/github/fkottas/Teaching-Courses/blob/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-10/notebooks/lecture_10_five_python_explainers.ipynb) · [Worked examples with plots and presenter explanations](reference/worked_explainers.md) |
| Source, figures, data and results | [Python scripts](code/README.md) · [Figure gallery](figures/README.md) · [Data and definitions](data/README.md) · [Numerical outputs](results/README.md) |
| Practice and submission | [Solved exercises](reference/solved_exercises.md) · [Unsolved weekly assignment](assignment/README.md) |

| Slides | Question to answer |
|---:|---|
| 2–10 | How do 70% utilization, the 8% estimated probability, and the 7% policy cutoff give the review route? |
| 11–23 | Why can the exact same 8% score have different SHAP contributions under different reference profiles? |
| 24–44 | How do held-out shuffle losses compare with a fitted tree’s training split gains? What changes if two features carry the same information? |
| 45–51 | How do ICE and partial dependence differ? Are the tested input combinations observed? |
| 52–61 | Why can two loans with the same risk have different expected net value? How does that differ from the review rule? |
| 62–84 | How do KernelSHAP, TreeSHAP, LIME, ALE and Integrated Gradients compute what their plots display? |
| 85–90 | How do archived scores and different payoff terms change a 600-slot ranking? Can you explain two new files without confusing the model and policy? |

The loans, scores, and payoffs in the classroom case are synthetic. The July replay uses the separate [Week 9 simulation](../week-09/README.md), with a different default horizon. In both cases an explanation describes the fitted model or the stated decision rule. It does not show what caused a real default.

[Lecture index](../README.md) · [Course hub](../../README.md) · [Detailed roadmap](../../syllabus/remaining_lecture_plan.md)

## Optional longitudinal extension

[One portfolio, four modeling decisions](../../case-studies/longitudinal_credit_case.ipynb) uses the Week 9 three-month synthetic case across temporal validation, calibration, economics, explanations, monitoring and a neural benchmark. It is separate from any 12-month case in this lecture. The extension notebook is supplied as runnable source pending execution QA.

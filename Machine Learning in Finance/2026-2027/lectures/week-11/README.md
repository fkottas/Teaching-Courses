# Lecture 11 — Credit Model Validation and Monitoring

Machine Learning in Finance · MPhil in Economics · National and Kapodistrian University of Athens

Dr Ferdinantos Kottas · **Wednesday, 16 December 2026, 15:00–18:00 Athens time (Europe/Athens)** · Materials published 6 December 2026.

Why did the live system approve **APP-41028** while the independent replay declined it? The system reported a **9.29%** chance of default, but the correct input produced **15.96%**, above the bank’s **12%** limit. Follow that first error to a wider question: should the bank keep using this model?

| Material | Open |
|---|---|
| Editable presentation · 74 slides | [Download PowerPoint](https://github.com/fkottas/Teaching-Courses/raw/refs/heads/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-11/slides/Lecture_11_Credit_Model_Validation_and_Monitoring.pptx) · [Slide index](slides/slide_index.md) |
| Start here | [Student guide](reference/lecture_guide.md) · [Worked examples](reference/solved_exercises.md) |
| Python lab · 6 worked steps | [Open in Colab](https://colab.research.google.com/github/fkottas/Teaching-Courses/blob/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-11/notebooks/lecture_11_credit_model_validation.ipynb) · [View executed notebook](notebooks/lecture_11_credit_model_validation.ipynb) |
| Mathematics | [Worked mathematics and definitions](reference/mathematics.md) · [Copyable formulas by slide](reference/equations_by_slide.md) |
| Data and reproducibility | [Data and dictionary](data/README.md) · [Python scripts](code/README.md) · [Figure gallery](figures/README.md) · [Numerical results](results/README.md) · [Sources](reference/sources.md) |
| Weekly submission | [Unsolved assignment](assignment/README.md) · [Memo template](reference/validation_memo_template.md) |

| Slides | Question to answer |
|---:|---|
| 2–12 | Did the live system use the right data and lending rule? |
| 13–22 | Which loans have had time to show a 12-month outcome? |
| 23–42 | Do the predicted probabilities agree with what happened? |
| 43–54 | How would new probabilities affect approvals and expected value? |
| 55–60 | What should the bank fix, and what should it test before broader use? |
| 61–74 | Optional mathematics (61–72), one unsolved assignment (73), and the summary (74). |

The loan portfolio is synthetic and separate from the Week 9 and 10 datasets. Later validation uses the same **483** mature July 2025 loans for both forecasts. To set the calibration rule, fit on April–May and choose on June before testing on July. Do not treat the unobserved outcomes of declined applicants as non-defaults.

[Lecture index](../README.md) · [Course hub](../../README.md) · [Detailed roadmap](../../syllabus/remaining_lecture_plan.md)

## Optional longitudinal extension

[One portfolio, four modeling decisions](../../case-studies/longitudinal_credit_case.ipynb) uses the Week 9 three-month synthetic case across temporal validation, calibration, economics, explanations, monitoring and a neural benchmark. It is separate from any 12-month case in this lecture. The extension notebook is supplied as runnable source pending execution QA.

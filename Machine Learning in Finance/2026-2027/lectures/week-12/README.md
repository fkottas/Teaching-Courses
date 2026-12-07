# Lecture 12 — Neural Networks for Financial Prediction

Machine Learning in Finance · MPhil in Economics · National and Kapodistrian University of Athens

Dr. Ferdinantos Kottas · **Wednesday, 23 December 2026, 15:00–18:00 Athens time (Europe/Athens)** · Materials published 7 December 2026.

A borrower has a 60% debt-to-income ratio and 30% credit utilization. A two-neuron network estimates a **26.11%** probability of default. When default is observed, how do we calculate what each of the nine weights and biases should do next? Follow that one borrower from the first prediction to a verified parameter update.

| Material | Open |
|---|---|
| Editable presentation · 87 slides | [Download PowerPoint](https://github.com/fkottas/Teaching-Courses/raw/refs/heads/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-12/slides/Lecture_12_Neural_Networks_for_Financial_Prediction.pptx) · [Slide index](slides/slide_index.md) |
| Python lab · NumPy and PyTorch | [Open in Colab](https://colab.research.google.com/github/fkottas/Teaching-Courses/blob/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-12/notebooks/lecture_12_neural_networks.ipynb) · [View executed notebook](notebooks/lecture_12_neural_networks.ipynb) · [Local setup](notebooks/README.md) |
| Learn by hand | [Worked mathematics](reference/mathematics.md) · [Copyable equations by slide](reference/equations_by_slide.md) · [Solved practice](reference/solved_exercises.md) |
| Optional extensions | [Architecture visual guide](reference/architecture_guide.md) · [Figure gallery](figures/README.md) · [Synthetic lending benchmark](results/README.md) |
| Reproduce the results | [Data and dictionary](data/README.md) · [Python scripts](code/README.md) · [Sources](reference/sources.md) |
| Weekly submission | [Unsolved assignment](assignment/README.md) |

| Slides | Question to answer |
|---:|---|
| 2–5 | What is known at scoring, and when do we learn the outcome? |
| 6–21 | How do two inputs become a probability and a loss? |
| 22–34 | What does the slope tell us, and how far should one parameter move? |
| 35–54 | How does the chain rule give all nine gradients, and what changes after one update? |
| 55–68 | How do batches, Python and validation extend the one-row example? |
| 69–86 | Optional: how do CNNs, RNNs, GRUs, LSTMs and attention represent financial histories? |
| 87 | Summary: prediction, gradients, updates and independent evaluation |

The worked update reduces loss on the training borrower from 1.3427 to 1.1334. That is a calculation check, not an out-of-sample result. The optional benchmark uses a separate 4,800-loan synthetic dataset and holds the test cases and lending capacity fixed.

[Lecture index](../README.md) · [Course hub](../../README.md) · [Next: capstone presentation program](../week-13/README.md)

## Optional longitudinal extension

[One portfolio, four modeling decisions](../../case-studies/longitudinal_credit_case.ipynb) uses the Week 9 three-month synthetic case across temporal validation, calibration, economics, explanations, monitoring and a neural benchmark. It is separate from any 12-month case in this lecture. The extension notebook is supplied as runnable source pending execution QA.

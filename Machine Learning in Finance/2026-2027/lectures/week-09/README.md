# Lecture 9 — Machine Learning and Financial Performance

Machine Learning in Finance · MPhil in Economics · National and Kapodistrian University of Athens  
Dr Ferdinantos Kottas · **Monday, 14 December 2026, 15:00–18:00 Athens time (Europe/Athens)**  
Materials published 3 December 2026.

Why did the simulated bank observe **208 defaults** among its 1,000 November applications when the model forecast about **130**? Start with one loan, follow the evidence into the portfolio, then decide what to change about the forecast and what to change about the lending rule.

| Material | Open |
|---|---|
| Editable presentation | [Download PowerPoint](https://github.com/fkottas/Teaching-Courses/raw/refs/heads/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-09/slides/Lecture_09_Machine_Learning_and_Financial_Performance_2026-2027.pptx) · [Slide guide](slides/README.md) |
| Browser reading | [Follow the worked case](reference/lecture_guide.md) · [Worked mathematics by slide](reference/mathematics.md) |
| Executed Python lab | [View notebook](notebooks/lecture_09_monitoring_and_financial_performance.ipynb) · [Open in Colab](https://colab.research.google.com/github/fkottas/Teaching-Courses/blob/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-09/notebooks/lecture_09_monitoring_and_financial_performance.ipynb) · [Lab instructions](notebooks/README.md) |
| Data and results | [Data dictionary and downloads](data/README.md) · [Monthly monitoring](results/monthly_monitoring.csv) · [Holdout metrics](results/holdout_metrics.csv) · [Policy comparison](results/policy_comparison.csv) |
| Weekly assignment | [Assignment brief](assignment/README.md) |

| Slides | Question the case answers |
|---:|---|
| 2–16 | How do one loan’s expected payoff and 1,000 saved probabilities explain the alert? |
| 17–40 | Did the mix of applicants change, or did default increase within both groups? Use matched periods, fixed bins and mature labels. |
| 41–62 | Can we correct the probability level without changing the order? Fit on earlier cohorts and check the same later applications. |
| 63–81 | Which rule earns more at the same approval volume? Track the cash result and stress the default losses. |
| 82–90 | What should the credit committee test next? Reproduce its evidence and apply it to a new approval quota in the assignment. |

The classroom comparison is solved at 60% approval volume. The separate 50% assignment is unsolved. The bank and credit outcomes are simulated; the Federal Reserve series is historical context with a different denominator.

GitHub may not preview a PowerPoint inline. Use the direct download for PowerPoint and the reading guide, worked mathematics and notebook for browser study.

[Back to the lecture index](../README.md)

## Optional longitudinal extension

[One portfolio, four modeling decisions](../../case-studies/longitudinal_credit_case.ipynb) uses the Week 9 three-month synthetic case across temporal validation, calibration, economics, explanations, monitoring and a neural benchmark. It is separate from any 12-month case in this lecture. The extension notebook is supplied as runnable source pending execution QA.

# Week 5 data

**Lecture date:** 25 November 2026 · 15:00–18:00 Greece time (Europe/Athens)

Download the dataset:

[Download credit_ml_sample.csv](credit_ml_sample.csv)

The file is a synthetic, course-sized borrower snapshot used to demonstrate target definition, class balance, preprocessing, regularised logistic regression, calibration, and threshold policy. It is not a production credit dataset and must not be used for lending decisions.

Related material:

- [Week 5 student page](../README.md)
- [Open the notebook](../notebooks/lecture_05_introduction_to_machine_learning_and_logistic_regression_finance.ipynb)
- [Read the mathematics reference](../reference/mathematics.md)

The notebook expects the file at data/credit_ml_sample.csv when run from the package root. The sample has no external-data access requirement, so students can reproduce the lab offline after downloading the package.

The revised notebook checks for the exact course file locally and otherwise retrieves the [commit-pinned CSV](https://raw.githubusercontent.com/fkottas/Teaching-Courses/64ee479e492e206cf1475f123caca8c5ed9aaa0e/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-05/data/credit_ml_sample.csv). The expected sample has 1,000 rows, 20 columns, and 214 default events. No substitute dataset is generated.

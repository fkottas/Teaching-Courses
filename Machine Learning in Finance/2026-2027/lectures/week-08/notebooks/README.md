# Lecture 8 — Python labs

| Lab | Browse the executed notebook | Run in Colab |
|---|---|---|
| Classification decisions and decision regions on synthetic data | [View notebook](lecture_08_classification_decisions.ipynb) | [Open in Colab](https://colab.research.google.com/github/fkottas/Teaching-Courses/blob/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-08/notebooks/lecture_08_classification_decisions.ipynb) |
| Credit-risk model comparison with 5 repeats of 5-fold CV | [View notebook](lecture_08_repeated_cv_model_comparison.ipynb) | [Open in Colab](https://colab.research.google.com/github/fkottas/Teaching-Courses/blob/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-08/notebooks/lecture_08_repeated_cv_model_comparison.ipynb) |

The first lab covers how individual models make decisions. The second runs the paired comparison. The stored outputs include every section; the repeated CV cell may take several minutes when re-executed.

For local use, download the Week 8 folder, install the pinned [dependencies](../requirements.txt) using `python -m pip install -r requirements.txt` from the week folder, and run in Python 3.12. The comparison lab finds the bundled CSV when run from either the week folder or this notebook folder. In Colab, if no local copy is present, it reads the same [public teaching CSV](../data/uci_credit_card_week06.csv) from the course repository.

[Dataset and field definitions](../data/README.md) · [Results and interpretation](../reference/results.md) · [Back to Week 8](../README.md)

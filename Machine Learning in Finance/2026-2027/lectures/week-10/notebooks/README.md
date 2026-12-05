# Week 10 Colab laboratory

Both notebooks have visible outputs. Start with the credit case; use the other notebook when you reach the five worked methods.

| Lab | View or run | What to reproduce |
|---|---|---|
| Explain a credit decision | [Notebook](lecture_10_credit_decision_explanations.ipynb) · [Colab](https://colab.research.google.com/github/fkottas/Teaching-Courses/blob/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-10/notebooks/lecture_10_credit_decision_explanations.ipynb) | Reconcile R04’s 8% score, calculate permutation losses, compare a tree with a logit, and replay the July portfolio with frozen predictions. |
| Five explainers in Python | [Notebook](lecture_10_five_python_explainers.ipynb) · [Colab](https://colab.research.google.com/github/fkottas/Teaching-Courses/blob/main/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-10/notebooks/lecture_10_five_python_explainers.ipynb) | Check the KernelSHAP objective, trace TreeSHAP’s branches, test LIME’s fidelity, center the ALE steps, and integrate the gradients along a baseline path. |

In Colab select **Runtime → Run all**. The first lab constructs the teaching records in code. The July replay uses the [pinned public snapshot](../data/README.md) and checks its SHA-256. The second lab requires no external data, no production SHAP or LIME package, and no credentials. It implements the small calculations directly.

For local use, make a clean Python environment and install [requirements.txt](requirements.txt). You can also use the [standalone Python scripts](../code/README.md). If running the notebooks from a repository checkout, the July snapshot can be read locally. For the assignment, make a separate Colab copy, keep outputs visible, and use the [assignment brief](../assignment/README.md).

[Back to Week 10](../README.md)

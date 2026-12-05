# Week 10 Python source

Use the [executed notebooks](../notebooks/README.md) if you want to follow the theory and read the outputs one cell at a time. The scripts reproduce the calculations and plots without a notebook.

Install the exact [tested dependencies](../notebooks/requirements.txt) in a clean Python environment. From the Week 10 directory:

~~~bash
python -m pip install -r notebooks/requirements.txt
python code/credit_decision_explanations.py
python code/python_explainers.py
~~~

- [credit_decision_explanations.py](credit_decision_explanations.py) writes classroom plots and JSON under **week10_outputs/**. The July case reads and verifies the [original snapshot](../data/README.md). If necessary, set **WEEK10_CREDIT_SNAPSHOT** to an absolute path for the exact archive.
- [python_explainers.py](python_explainers.py) generates ten PNG and SVG figures under **python_explainer_figures/**; change the directory by setting **LECTURE_FIGURES** before running the script. It also writes the numerical results.

These are synthetic teaching examples, not production lending models. The small explainers spell out the calculations so students can inspect or modify them.

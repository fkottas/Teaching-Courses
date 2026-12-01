# Week 7 assignment: one controlled change to a boosting model

This is the unsolved weekly exercise. The worked notebook examples are solved. Follow the course's Colab and DataCamp submission rules. The usual deadline is the day before the next scheduled session unless the instructor announces otherwise.

## Task

You are comparing two settings of one boosting library. Keep the target, available features, data split and scoring metric unchanged. The model estimates next-month default probability for historical credit-card accounts; the available data are not a time series.

1. Choose either maximum tree depth or learning rate as your only change. Specify the reference setting, two candidate values and validation log loss as the primary metric before fitting. If you change learning rate, state how the shared round limit or common early-stopping rule handles the slower updates.
2. Fit the models on the fit slice and record validation loss at successive rounds. Plot the validation traces with units and identify your selected iteration. Explain whether the validation curves provide evidence of a useful change or whether the difference is negligible.
3. For a separate toy split, start at $p_0=0.40$ with ten rows and four defaults. The left leaf has five rows with one default. The right leaf has five rows with three defaults. With $\lambda=2$, $\gamma=0.08$ and $\eta=0.25$, compute each child’s $G$, $H$, optimal leaf output, split gain, and updated default probability. Repeat the admissibility check with minimum child Hessian sum 1.3. Explain why a positive gain alone is not sufficient.
4. After you lock your setting, report test log loss and ROC-AUC for the reference and selected model on the same rows if the instructor provides a fresh holdout. If you use the common snapshot’s published test rows, call the result a replication and do not claim independent significance. Describe one follow-up study needed before using the result in a current portfolio.

## Submit

An executed notebook, one labelled validation plot, a compact results table, the complete toy arithmetic with named symbols, and a short interpretation. Include every seed, version and source needed to reproduce your comparison.

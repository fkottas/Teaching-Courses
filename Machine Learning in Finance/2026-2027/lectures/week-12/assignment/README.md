# Week 12 assignment

Submit an executed notebook showing the arithmetic for Part A. Part B is an optional extension. For worked examples with different inputs, see [solved practice](../reference/solved_exercises.md). The [usual submission rule](../../../assignments/README.md) is one day before the next course meeting unless the instructor announces otherwise.

## A. Hand calculation

Use the original network on slide 12: hidden weights (1.00, −1.00) and (0.50, 1.00), hidden biases −0.10 and −0.20, output weights (1.20, −0.70), output bias −1.00. The new borrower has `x = (0.48, 0.55)` and `y = 0`.

1. Write both hidden raw scores, the ReLU outputs, the final logit, default probability and binary cross-entropy.
2. Obtain all nine gradients before any changes. Explain which path, if any, did not learn from this borrower.
3. Use a single simultaneous gradient step with `eta = 0.10`. Recalculate the score and loss, then verify the gradients numerically or with autograd. Show the sources of at least two gradient values.

## B. Optional extension: a smaller history-aware baseline

Use the same supplied data and origination splits. Keep the original five snapshot features. For each of the three original history channels, compute its last value, six-month mean and change (last minus first). Add the nine summaries to the five snapshot features and fit an L2 logistic model.

1. Preserve the CSV/NPY row alignment. Verify that every value precedes scoring. Fit transformations and model weights on training data only. Do not adjust the model from the test results.
2. Evaluate the locked configuration once on the same 800 test applications. Report ROC AUC, Brier, O/E, number of defaults among the 200 lowest PDs and simulated realized euro payoff. Cite the same terms as the reference and use application ID for ties.
3. Compare with snapshot logistic, full-history logistic and GRU. Explain which information the summaries preserve, which order effects they may miss and how you would verify the decision beyond these two cohorts. A higher AUC alone is not a sufficient conclusion.

## Assessment

| Evidence | Weight |
|---|---:|
| Forward pass: both hidden sums, probability, label and loss | 30% |
| Backward pass: all nine gradients and a clear trace of each path | 35% |
| Gradient descent: correct simultaneous step and rerun | 25% |
| Independent gradient check and explanation | 10% |

# Weekly assignment: a tighter credit-review queue

**Submit:** one executed notebook and a one-page credit-committee memo. The course rule is one day before the next meeting unless the instructor announces a different deadline.

Use the same [UCI data](../data/README.md) and keep the same fit/validation/test partitions. This exercise is intentionally unsolved.

1. Compare one alternate fit-only cut against the chosen root or child cut. Give the sorted candidate values, child account and default counts, weighted Gini and entropy gains, and whether the cut is admissible. Explain why a constant variable cannot split a node.
2. Propose a different bill-to-limit or credit-limit binning before examining held-out labels. Compute WoE and IV on fit, explain the sign of WoE in one bin, and defend your handling of sparse or empty bins.
3. Compare the small tree with one ensemble under a **15% validation review cap**. State the error cost and tie rule in advance. Use validation to choose a feasible cutoff for each model. Freeze the cutoffs before opening test.
4. On the final test, give the confusion counts, accuracy or balanced accuracy, recall, precision, review rate and cost. Report ROC-AUC, AP, Brier and log loss and show observed versus assigned PD in groups.
5. In the memo, distinguish the model with better ranking, the model with better probabilities, and the more practical queue. They need not be the same model. Explain one limitation of the historical holdout.

Assessment: correct denominators and clearly shown arithmetic, sound handling of the data partitions, reproducible code and an evidence-based recommendation.

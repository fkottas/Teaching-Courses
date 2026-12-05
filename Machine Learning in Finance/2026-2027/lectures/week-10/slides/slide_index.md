# Lecture 10 slide index

| Slide | Topic | Python plot |
|---:|---|---|
| 1 | Explainable AI for Credit Decisions |  |
| 2 | One loan goes to manual review |  |
| 3 | What an 8% predicted risk means |  |
| 4 | What the bank knows at application |  |
| 5 | Convert the loan facts into two inputs |  |
| 6 | Find the score in a four-row rule |  |
| 7 | The policy compares 8% with 7% |  |
| 8 | Change one input and score the file again |  |
| 9 | Find a feasible change on the payment grid |  |
| 10 | Why €150 is the first feasible payment |  |
| 11 | Start with a reference you can name |  |
| 12 | Score four versions of the same comparison |  |
| 13 | Path 1 changes utilization first |  |
| 14 | Path 2 changes the late flag first |  |
| 15 | Two separate removals would count the interaction twice |  |
| 16 | The two inputs create an extra 3 points together |  |
| 17 | SHAP gives each path equal weight |  |
| 18 | Read the score explanation as a bridge |  |
| 19 | A reference can contain several historical loans |  |
| 20 | Reveal one input in all four copies |  |
| 21 | New reference, same 8% prediction |  |
| 22 | Write the same rule as a formula |  |
| 23 | Reproduce the two paths in Python |  |
| 24 | Return to the records after 12 months |  |
| 25 | Measure the prediction error for one loan |  |
| 26 | Average the four errors for a baseline |  |
| 27 | Swap two late flags and leave outcomes alone |  |
| 28 | Score the four rows after the swap |  |
| 29 | Compare loss after the swap with the baseline |  |
| 30 | Which loans account for the added error? |  |
| 31 | One shuffle cannot settle the ranking |  |
| 32 | Compare average loss increases across features |  |
| 33 | The loss function is part of the importance result |  |
| 34 | A single shuffle can break a relationship |  |
| 35 | Choose what information to interrupt |  |
| 36 | Two copied features need a different shuffle |  |
| 37 | Different methods ask different importance questions |  |
| 38 | A trained tree can recover the four scores |  |
| 39 | How the tree chose its first split |  |
| 40 | How split gains become global importance |  |
| 41 | The same inputs can give different risk scores |  |
| 42 | Can a newly trained model cope without an input? |  |
| 43 | Compare reliance of the two frozen models |  |
| 44 | How much does one shuffle result vary? |  |
| 45 | Trace R04 as utilization changes |  |
| 46 | R03 has a smaller jump than R04 |  |
| 47 | Average four predictions at the same trial value |  |
| 48 | The average curve belongs to no single borrower |  |
| 49 | Check whether the model saw those combinations |  |
| 50 | Choose a plot by what it measures |  |
| 51 | Reproduce the 70% PDP point in Python |  |
| 52 | A funded loan has two possible payoffs |  |
| 53 | Weight each payoff by its probability |  |
| 54 | Break-even has its own cutoff |  |
| 55 | The same 8% can lead to different expected euros |  |
| 56 | Same 8% risk, different economic outcomes |  |
| 57 | The financial value of a lower modeled PD |  |
| 58 | Write the explanation a reviewer can check |  |
| 59 | Keep enough evidence to reproduce the answer |  |
| 60 | Solved practice: explain R03 instead |  |
| 61 | Choose the tool that answers the question |  |
| 62 | Worked methods and technical reference |  |
| 63 | Odds, log odds and probabilities |  |
| 64 | The same log-odds change moves two PDs differently |  |
| 65 | Work the shared example on both scales |  |
| 66 | Where the Shapley weights come from |  |
| 67 | Masking decides which profiles are compared |  |
| 68 | KernelSHAP scores four versions of R04 | [Plot](../figures/worked_methods/68_kernelshap_masks.png) |
| 69 | KernelSHAP finds the best split of 6 points | [Plot](../figures/worked_methods/69_kernelshap_objective.png) |
| 70 | TreeSHAP uses counts for hidden splits | [Plot](../figures/worked_methods/70_treeshap_branches.png) |
| 71 | TreeSHAP builds a bridge from 4.25% to 8% | [Plot](../figures/worked_methods/71_treeshap_waterfall.png) |
| 72 | Mean absolute SHAP shows typical attribution size |  |
| 73 | A dependence plot shows who gets which contribution |  |
| 74 | LIME gives closer probes more weight | [Plot](../figures/worked_methods/74_lime_proximity_weights.png) |
| 75 | LIME fits a line, then checks the errors | [Plot](../figures/worked_methods/75_lime_fit_and_residuals.png) |
| 76 | A short rule trades coverage for precision |  |
| 77 | SAGE-style attribution allocates loss improvement |  |
| 78 | SAGE allocates a reduction in prediction loss |  |
| 79 | Centered ICE compares changes from the same start |  |
| 80 | ALE measures small changes inside observed bins | [Plot](../figures/worked_methods/80_ale_loans_and_edges.png) |
| 81 | ALE adds the changes and puts zero at the mean | [Plot](../figures/worked_methods/81_ale_accumulated_and_centered.png) |
| 82 | The additive example checks the two-path rule |  |
| 83 | Integrated Gradients starts with a baseline path | [Plot](../figures/worked_methods/83_ig_input_path_and_score.png) |
| 84 | Integrated Gradients turns an area into a contribution | [Plot](../figures/worked_methods/84_ig_partials_and_area.png) |
| 85 | Bring the same method to the July portfolio |  |
| 86 | The default-loss branch changes the ordering |  |
| 87 | A quota cutoff and break-even are different |  |
| 88 | Keep the three July audit records distinct |  |
| 89 | Weekly assignment: explain two new loan files |  |
| 90 | Explainable AI for credit decisions |  |

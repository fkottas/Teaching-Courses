# Week 10 figures

## Worked Python figures in the PowerPoint

| Slides | Method | First figure | Second figure |
|---|---|---|---|
| 68–69 | KernelSHAP | [PNG](worked_methods/68_kernelshap_masks.png) · [SVG](worked_methods/68_kernelshap_masks.svg) | [PNG](worked_methods/69_kernelshap_objective.png) · [SVG](worked_methods/69_kernelshap_objective.svg) |
| 70–71 | TreeSHAP | [PNG](worked_methods/70_treeshap_branches.png) · [SVG](worked_methods/70_treeshap_branches.svg) | [PNG](worked_methods/71_treeshap_waterfall.png) · [SVG](worked_methods/71_treeshap_waterfall.svg) |
| 74–75 | LIME | [PNG](worked_methods/74_lime_proximity_weights.png) · [SVG](worked_methods/74_lime_proximity_weights.svg) | [PNG](worked_methods/75_lime_fit_and_residuals.png) · [SVG](worked_methods/75_lime_fit_and_residuals.svg) |
| 80–81 | ALE | [PNG](worked_methods/80_ale_loans_and_edges.png) · [SVG](worked_methods/80_ale_loans_and_edges.svg) | [PNG](worked_methods/81_ale_accumulated_and_centered.png) · [SVG](worked_methods/81_ale_accumulated_and_centered.svg) |
| 83–84 | Integrated Gradients | [PNG](worked_methods/83_ig_input_path_and_score.png) · [SVG](worked_methods/83_ig_input_path_and_score.svg) | [PNG](worked_methods/84_ig_partials_and_area.png) · [SVG](worked_methods/84_ig_partials_and_area.svg) |

Regenerate all ten figures with the [five-explainer notebook](../notebooks/lecture_10_five_python_explainers.ipynb)
or [Python script](../code/python_explainers.py). Read the [worked guide](../reference/worked_explainers.md)
for calculations, units, and the teaching interpretation of each plot.

## Core lab figures

Many PowerPoint charts have editable data. The core lab exports the following plots in vector SVG and PNG. Every output uses the synthetic teaching quantities explained on the slides.

| What the figure shows | PNG | SVG |
|---|---|---|
| R04 score waterfall | [PNG](core/01_r04_waterfall.png) | [SVG](core/01_r04_waterfall.svg) |
| Mean permutation loss, four loans | [PNG](core/02_permutation.png) | [SVG](core/02_permutation.svg) |
| Individual and average response curves | [PNG](core/03_ice_pdp.png) | [SVG](core/03_ice_pdp.svg) |
| Two contract-value curves | [PNG](core/04_expected_value.png) | [SVG](core/04_expected_value.svg) |
| Four loans’ signed SHAP values | [PNG](core/05_four_loan_dot_plot.png) | [SVG](core/05_four_loan_dot_plot.svg) |
| Earlier July ranking example | [PNG](core/06_july_quota.png) | [SVG](core/06_july_quota.svg) |
| Added squared error by loan | [PNG](core/07_brier_by_loan.png) | [SVG](core/07_brier_by_loan.svg) |
| Same shuffles, log loss | [PNG](core/08_log_loss.png) | [SVG](core/08_log_loss.svg) |
| Compare dependent-feature shuffles | [PNG](core/09_grouped_permutation.png) | [SVG](core/09_grouped_permutation.svg) |
| Fitted depth-two tree | [PNG](core/10_small_fitted_tree.png) | [SVG](core/10_small_fitted_tree.svg) |
| Tree and logit probabilities | [PNG](core/11_fitted_model_comparison.png) | [SVG](core/11_fitted_model_comparison.svg) |
| Two candidate root splits | [PNG](core/12_candidate_split_gain.png) | [SVG](core/12_candidate_split_gain.svg) |
| Same test set, two models’ permutation estimates | [PNG](core/13_trained_model_pfi.png) | [SVG](core/13_trained_model_pfi.svg) |
| Variability over repeat shuffles | [PNG](core/14_repeat_spread.png) | [SVG](core/14_repeat_spread.svg) |
| KernelSHAP objective and optimum | [PNG](core/15_kernelshap_objective.png) | [SVG](core/15_kernelshap_objective.svg) |
| Local weighted surrogate | [PNG](core/16_lime_weighted_fit.png) | [SVG](core/16_lime_weighted_fit.svg) |
| Mean absolute SHAP | [PNG](core/17_mean_absolute_shap.png) | [SVG](core/17_mean_absolute_shap.svg) |
| Allocation of a loss decrease | [PNG](core/18_sage.png) | [SVG](core/18_sage.svg) |
| ALE with counts 2, 1, 1 | [PNG](core/19_actual_ale.png) | [SVG](core/19_actual_ale.svg) |
| Integrated Gradients as a shaded area | [PNG](core/20_integrated_gradients.png) | [SVG](core/20_integrated_gradients.svg) |

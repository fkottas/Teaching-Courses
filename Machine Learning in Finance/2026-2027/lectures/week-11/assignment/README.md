# Week 11 assignment: independent validation

Submit an executed notebook and a one-page memo **one day before the next course meeting**, unless the instructor announces otherwise. Use the [observed-only synthetic data](../data/README.md), [lab](../notebooks/README.md) and [memo template](../reference/validation_memo_template.md). Do not fill missing outcomes. This assessment is unsolved.

1. **Audit one decision.** Pick an audit fixture other than APP-41028. State what the file lets you verify and what input or queue records are missing. Design one before/after test of the relevant scoring or policy behavior. Label any constructed test input.
2. **Compare July forecasts in new bands.** Keep the lecture’s April–May fit and June selection. Define three fixed bands using original PD: below 4%, 4% to below 8%, and 8% to 12% inclusive. For each, report the number of mature booked loans, expected defaults under both forecasts, observed defaults and a 95% Wilson interval for the observed rate. Explain what you cannot observe outside this population.
3. **Replay a different cap and write the memo.** Apply an **11.5% cap** with at most **600 slots** to both PD scales. Report selected volume and overlap. Recommend one next action, give one limitation and name one test that could change the recommendation.

Optional extension: stress the original July book at **1.40× PD and 62% LGD**. Reconcile its expected net to the fixed baseline. Do not change the loans while stressing the book.

Include a check that a clean runtime can rerun your work. Keep denominators, assumptions, calculations, plots and short interpretations visible. The [solved classroom examples](../reference/solved_exercises.md) show the method without giving the answers to these tasks.

[Back to Week 11](../README.md) · [Weekly exercises index](../../../assignments/README.md)

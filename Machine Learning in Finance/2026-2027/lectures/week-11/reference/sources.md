# Week 11 sources and adaptations

The credit case and examples are educational. They contain no real borrower records or governance requirements for any institution.

| Source | Where used |
|---|---|
| Gemini Lecture 11 teaching package, seed 202611 | Synthetic credit data, audit fixtures, maturity and score-reproduction exhibits, monitoring-card and stress scenarios. Adapted into the student deck and recalculated from observed-only data for this lab. |
| Perplexity Lecture 11 research package | Short illustrative cases on small samples, lending value, review cost and decision gates. The 38-loan Wilson bounds were recalculated; these examples are separate from the 16,000-row loan dataset. |
| [Calibration user guide](https://scikit-learn.org/stable/modules/calibration.html) | Reliability diagrams, probability scores and comparison of calibration methods. |
| [Van Calster et al., 2019, *Calibration: the Achilles heel of predictive analytics*](https://doi.org/10.1186/s12916-019-1466-7) | Why rank discrimination and calibration need different evidence, and why calibration plots should be read with sample limitations in mind. |

For the official case definitions use the [data dictionary](../data/data_dictionary.md). The [notebook](../notebooks/README.md) and [Python source](../code/README.md) recreate the published figures. The fitted comparison uses April–May, June, and July as three separate origination samples. A pooled fit using July labels is included in the teaching explanation only to show why fitting and testing on the same labels is misleading.

[Back to Week 11](../README.md)

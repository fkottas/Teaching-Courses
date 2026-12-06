# Datasets and provenance

Every dataset used in a lecture must be present in this repository or downloaded by a documented API or code cell. Students should not have to guess which file a slide refers to.

## Lecture 0–1 and Week 2 datasets

| Dataset | Use | Access and documentation |
|---|---|---|
| default_of_credit_card_clients.csv.gz | Complete 30,000-row credit-risk dataset used for EDA and later supervised learning | [Course data guide](../lectures/lecture-00-01/data/README.md) · [UCI dataset 350](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients) |
| finance-charts-apple.csv | Apple closing price, volume, descriptive statistics, and plots | [Plotly datasets](https://github.com/plotly/datasets) |

The complete definitions, units, coding, target variable, and licence/provenance notes are in the [Lecture 0–1 data dictionary](../lectures/lecture-00-01/data/data_dictionary.md) and the [Week 2 data guide](../lectures/week-02/data/README.md).

## Week 11 synthetic credit validation

The [Week 11 data guide](../lectures/week-11/data/README.md) links to the 16,000-application synthetic portfolio, the five separate audit fixtures and the definition of the 12-month observed outcome. It documents when the outcome is unavailable and why those rows are excluded from default testing.

## Week 12 synthetic credit snapshots and histories

The [Week 12 data guide](../lectures/week-12/data/README.md) documents a separate 4,800-loan synthetic sample, its six months of pre-application histories, and the alignment and time-split rules for the optional benchmark.

## Student rule

Do not rename variables silently. If you transform a variable, record the transformation in the notebook and explain whether it is a predictor, target, identifier, date, or derived feature.

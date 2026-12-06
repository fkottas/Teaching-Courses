# Week 11 data and provenance

| File | What it contains |
|---|---|
| [credit_monitoring.csv.gz](credit_monitoring.csv.gz) | 16,000 synthetic applications, 1,000 per month from January 2025 through April 2026. Read with `pandas.read_csv` without decompressing manually. |
| [implementation_audit.csv](implementation_audit.csv) | Five separate replay fixtures for testing the production and validation paths. They are selected examples and cannot estimate an error rate. |
| [data_dictionary.md](data_dictionary.md) | Definitions, units, outcome availability, policies and cohort splits. |
| [checksums.txt](checksums.txt) | SHA-256 digests of the two published data files. |

**Use the right rows.** All applicants can inform input-drift analysis. Only the **3,152** historical bookings with complete 12-month follow-up at 31 July 2026 have the label used for default testing. A blank label means unavailable. A zero is an observed non-default. The published file omits latent outcomes and the simulated true default probability.

The case is fictional. It is not a continuation of the earlier credit score datasets, and no real borrower data are included. See [sources and adaptations](../reference/sources.md) and the [Colab lab](../notebooks/README.md).

[Back to Week 11](../README.md)

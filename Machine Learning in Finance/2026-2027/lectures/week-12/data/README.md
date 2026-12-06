# Week 12 data

These are **4,800 synthetic loan applications**, not real borrower records. The course uses them for the optional benchmark after the single-borrower training example.

| File | Contents |
|---|---|
| [Snapshot CSV](synthetic_credit_tabular.csv) | Application ID and cohort, five scoring-time features, split and 12-month outcome |
| [Six-month histories (NumPy file)](synthetic_credit_sequences.npy) | Three pre-application channels for the same 4,800 rows, in the same order |
| [Data dictionary and source](data_dictionary.md) | Units, test/validation periods, row alignment and limitations |

Load the history array with `np.load(path, allow_pickle=False)`. Do not sort the CSV separately from the array. Respect the recorded chronological split and do not infer that the first cohort's full labels were observable at the date of the last applications.

[Executed notebook](../notebooks/README.md) · [Results and assumptions](../results/README.md)

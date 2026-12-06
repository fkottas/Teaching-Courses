# Synthetic loans and monthly history

The two data files came unchanged from the supplied Gemini Lecture 12 teaching package (synthetic generation seed 202612). They are not real borrower records. The course reran the benchmark rather than using the performance values in that package.

## Snapshot file

| Column | Meaning |
|---|---|
| `app_id` | Unique synthetic application key; also the tie-breaker in the lending exercise |
| `orig_month` | Application cohort (YYYY-MM) |
| `split` | `train`, `val` or `test`; keep this split fixed |
| `dti` | Debt-to-income as a fraction |
| `util` | Credit utilization as a fraction at application |
| `bureau_z` | Synthetic bureau score on a z-score-style scale |
| `inq_6m` | Recent credit inquiries in the prior six months |
| `emp_yrs` | Years of employment |
| `default_12m` | Binary outcome: 1 if default occurred within 12 months; 0 otherwise |

## Sequence file

`synthetic_credit_sequences.npy` has axes **borrower × month × channel**, shape `(4800, 6, 3)`. Row order is identical to the CSV; never sort one file without applying the same permutation to the other. The months run from −6 to −1 (oldest to newest). Channels, in order, are utilization fraction, late-payment indicator (0 or 1) and payment ratio. All six months are before scoring. Read with `np.load(path, allow_pickle=False)`.

| Split | Originations | Cases | Observed defaults |
|---|---|---:|---:|
| Train | Jan–Aug 2024 | 3,200 | 734 |
| Validation | Sep–Oct 2024 | 800 | 187 |
| Test | Nov–Dec 2024 | 800 | 179 |

The dates describe origination cohorts. They do not prove that the early cohort's 12-month labels were known by a November 2024 fit date. The experiment is retrospective with complete outcomes. A realistic rolling evaluation would enforce label maturity and actual feature availability at each fit date.

# Presentation improvement review — December 2026

These revisions preserve the approved course structure, covers, slide numbers and assessment. The native PowerPoint revision script changes selected slides only, retaining the notes and other package parts. Figures use editable native shapes and reproduce the supplied result tables. Run from this directory:

    python -m pip install python-pptx
    python tools/revise_presentations.py

The script checks ZIP integrity, exact cover and unchanged-part equality, slide count, and parseability. Desktop PowerPoint visual inspection and clean notebook execution remain outstanding; package verification is not a substitute for either.

## Week 5
Canonical, commit-pinned CSV; no substitute dataset or silent synthetic fallback. Explain the liblinear synthetic-intercept penalty and C normalization, so the existing executed results remain interpretable. The course mathematics reference should distinguish that solver from the unpenalized-intercept objective.

## Week 8
Slides 59–60: explicit outer/inner stacking diagram and executable-code reading. Slide 79: actual pairwise heatmap with Holm significance. Slides 80–81: simultaneous intervals and a separate illustrative practical margin. A single historical UCI snapshot cannot support temporal validation; use the longitudinal case in the accompanying lab, not a random split relabelled as future validation.

## Week 9
Slides 31–33: fixed-bin comparison, smoothing and PSI worked calculation. Slide 70: approval quota and payoff bridge; slide 80: fixed-policy severity sensitivity and break-even. All values come from the supplied case.

## Weeks 10–12
Keep the existing independent synthetic datasets, outcome horizons and teaching examples separate. Add a longitudinal bridge using Week 9's three-month snapshot; do not pretend that the Week 11 twelve-month case or Week 12 sequence sample has the same borrowers. Week 12 slides 35, 36, 44, 48, 49 explicitly trace the computational graph and check gradients. Slides 59–62 map mathematics to NumPy and PyTorch. Slides 69–86 remain optional extensions; the final summary remains last.

## Release verification — 8 December 2026

The GitHub Actions build commit `23f410150efeca38a5e3ea4fbafc7176613a8c1c` contains all three revised native PowerPoint binaries. Comparison of the original and revised ZIP central directories confirms unchanged entry counts, slide counts, cover CRC and size, and changes restricted to the intended slide XML entries:

| Lecture | Slides | Package entries | Changed slides |
|---|---:|---:|---|
| 8 | 90 | 458 | 59, 60, 79, 80, 81 |
| 9 | 90 | 465 | 31, 32, 33, 70, 80 |
| 12 | 87 | 439 | 35, 36, 44, 48, 49, 59, 60, 61, 62 |

The Week 5 data-path correction preserves previous results and explicitly marks the new solver check as unexecuted. The two optional case-study notebooks are structurally valid notebook JSON but have not been run end-to-end. The longitudinal case now enforces a three-month maturity gap before validation scoring. These supplementary exercises do not change the core lab or assessment requirements.

## Outstanding quality checks

- Open the three revised decks in desktop PowerPoint and check each changed slide at projector scale; no desktop rendering was performed in this review.
- Execute the revised Week 5 notebook and the two optional case studies in a clean environment before treating their new cells as validated results.
- Weeks 10 and 11 retain their existing slide decks; their student pages link to the new optional longitudinal extension.
- The instructor authorized publication of the structurally verified revisions; optional, unexecuted material is labeled accordingly. Keep prior versions recoverable through Git history.

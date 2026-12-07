# Presentation improvement review — December 2026

This branch preserves the approved course structure, covers, slide numbers, assessment, and published main branch. The native PowerPoint revision script changes selected slides only, retaining the notes and other package parts. Figures use editable native shapes and reproduce the supplied result tables. Run from this directory:

    python -m pip install python-pptx
    python tools/revise_presentations.py

The script checks ZIP integrity, exact cover and unchanged-part equality, slide count, and parseability. A visual PowerPoint/LibreOffice check and notebook execution remain required before release. It is not a substitute for opening the revised decks.

## Week 5
Canonical, commit-pinned CSV; no substitute dataset or silent synthetic fallback. Explain the liblinear synthetic-intercept penalty and C normalization, so the existing executed results remain interpretable. The course mathematics reference should distinguish that solver from the unpenalized-intercept objective.

## Week 8
Slides 59–60: explicit outer/inner stacking diagram and executable-code reading. Slide 79: actual pairwise heatmap with Holm significance. Slides 80–81: simultaneous intervals and a separate illustrative practical margin. A single historical UCI snapshot cannot support temporal validation; use the longitudinal case in the accompanying lab, not a random split relabelled as future validation.

## Week 9
Slides 31–33: fixed-bin comparison, smoothing and PSI worked calculation. Slide 70: approval quota and payoff bridge; slide 80: fixed-policy severity sensitivity and break-even. All values come from the supplied case.

## Weeks 10–12
Keep the existing independent synthetic datasets, outcome horizons and teaching examples separate. Add a longitudinal bridge using Week 9's three-month snapshot; do not pretend that the Week 11 twelve-month case or Week 12 sequence sample has the same borrowers. Week 12 slides 35, 36, 44, 48, 49 explicitly trace the computational graph and check gradients. Slides 59–62 map mathematics to NumPy and PyTorch. Slides 69–86 remain optional extensions; the final summary remains last.

## Release gate
Open the three revised presentations in desktop PowerPoint; check all changed slides at projector scale, equations and code, text fit, color contrast, and notes. Run the Week 5 notebook from a clean Colab environment and validate outputs against the original sample. Run the longitudinal and investment labs, report outcomes and retain reproducible code. Do not merge until these gates pass.

## Verified branch status

- Week 9 binary revision committed. The archived package has 465 entries; 460 compressed parts are byte-for-byte identical, and the five updated slide parts have verified CRCs. The 90-slide count and original cover are preserved. No desktop rendering check has been performed.
- Week 8 and Week 12 source revisions are prepared; the large binary uploads failed. No successful GitHub Actions run was observed. Their original PPTX files are still unchanged on this branch.
- Week 5 data-path correction and solver notes are committed; the two supplementary notebooks are present but not executed.
- Do not merge this review branch until the binary build and visual/execute QA complete.

# Lecture 11: start here

[Back to Week 11](../README.md) · [Open the lab](../notebooks/README.md) · [Worked examples](solved_exercises.md)

**One question:** Should the bank keep using this credit model for lending decisions? Follow one model. Keep the prediction, the lending rule and the eventual outcome separate.

## First pass through the slides

| Stop | What to see | Work it out by hand |
|---|---|---|
| 2, 6–9 | The same borrower went from 9.29% estimated default risk in production to 15.96% in replay. | The bureau term changed from +0.0950 to −0.5225 in the live score. The difference is −0.6175 log-odds units. |
| 13–17, 21 | A loan needs 12 months of follow-up. The bank sees default outcomes only on mature booked loans. | 6,468 booked − 3,152 mature booked = 3,316 booked loans too young to use for this test. |
| 23–31 | Calibration asks whether the number reported as a probability matches observed frequencies. | Four predictions of 5%, 10%, 15%, 20% sum to 0.50 expected defaults. One actual default does not invalidate the model on only four loans. |
| 34–41 | Fit, choose and test on different groups. | July: 49 ÷ 31.11 = 1.58 before the change, and 49 ÷ 38.12 = 1.29 after. The model still predicts too few defaults. |
| 43–51 | Changing a cutoff changes who enters the book. Stress changes assumptions while keeping the book fixed. | At 10% risk: 90% × €1,140 − 10% × €5,400 = €486 expected net. |
| 55–59 | A production repair and a statistical model change have different evidence. | A score mismatch can be checked now. An improvement in 12-month calibration requires mature outcomes that were not used to fit or choose the map. |

Slides 61–72 are an optional reference. Slide 73 is the only unsolved assignment. Slide 74 summarizes the lecture.

## Words you will see

- **PD:** Estimated probability of default during the stated horizon, 12 months here.
- **DTI:** Debt-to-income ratio, a model input. A shift in the applicant mix does not alone identify change in risk at the same DTI.
- **Replay:** Run saved application-time inputs through the approved model and rule to reproduce the original decision.
- **Booked:** The loan was actually made. The simulation treats approvals as bookings.
- **Mature:** Enough time has elapsed to evaluate the full 12-month outcome. A declined applicant still has no loan outcome.
- **O/E:** Observed defaults divided by the sum of predicted default probabilities on the same loans.
- **Calibration:** How well predicted probabilities match frequencies. **AUC** instead measures ranking by comparing scores on defaulters and non-defaulters.
- **LGD:** Loss given default, the fraction of the outstanding amount assumed lost if a loan defaults.

## Match the Python output to the lesson

| Lab step after setup | Slides | What a correct output should show |
|---:|---|---|
| 1 | 2, 7–9, 15, 22 | The reproduced score is −1.6615 and 3,152 rows are eligible for outcome analysis. |
| 2 | 17–21, 62 | A February DTI shift appears before the newest loans have complete outcome windows. |
| 3 | 34–42, 68 | June selects the intercept adjustment. July uses the same 483 loans before and after the change. |
| 4 | 43, 46–47 | Under the unchanged numerical 12% cap, 483 selections become 403. |
| 5 | 48–50 | The original 483 bookings stay fixed. Modeled net value falls from €347,162 to €105,626 in the severe scenario. |
| 6 | 52–54, 64 | Group estimates have uncertainty. The ranges do not test differences between groups. |

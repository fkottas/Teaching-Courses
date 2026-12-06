# Lecture 11 slide index

| Slide | Topic |
|---:|---|
| 1 | Credit Model Validation and Monitoring |
| 2 | Would you approve this loan? |
| 3 | Five questions for the model review |
| 4 | What does an 8% chance of default mean? |
| 5 | The score and the decision are different |
| 6 | The model received the wrong bureau value |
| 7 | How the five inputs turn into one score |
| 8 | Convert the score to a probability |
| 9 | Which bureau record should the model use? |
| 10 | A favorable loan can still fail the risk limit |
| 11 | Solved check: two mismatches, two repairs |
| 12 | The audit mistake also changes expected value |
| 13 | A 12-month label takes 12 months to finish |
| 14 | Use the same clock for each group of loans |
| 15 | Only 3,152 loans can answer the outcome question |
| 16 | A blank label is not a zero |
| 17 | Before labels arrive, check who is applying |
| 18 | When did the input mix start to change? |
| 19 | Early late payments are a warning signal |
| 20 | Three changes can look like model drift |
| 21 | Solved check: should February force a rollback? |
| 22 | Python: keep only loans with known outcomes |
| 23 | Expected defaults are probabilities added up |
| 24 | The portfolio has more defaults than forecast |
| 25 | Build one point on a reliability plot |
| 26 | Above the diagonal means underprediction |
| 27 | Three defaults can make a small sample look risky |
| 28 | The 5% forecast is inside a wide interval |
| 29 | A model can rank well and understate risk |
| 30 | What does recalibration change? |
| 31 | Work the 8% forecast through the adjustment |
| 32 | Three ways to change the probability scale |
| 33 | See how the fitted maps change a forecast |
| 34 | Use three different sets of loans |
| 35 | Log loss penalizes confident mistakes |
| 36 | June narrowly selects the simple correction |
| 37 | July: expected defaults rise from 31 to 38 |
| 38 | The higher-risk group still shows a gap |
| 39 | Same ranking, better probability scores |
| 40 | A perfect fit on old data is not a new test |
| 41 | Solved check: may we deploy the adjustment now? |
| 42 | Python: check before and after on the same loans |
| 43 | The same 12% rule can give a new decision |
| 44 | Expected value weighs two possible outcomes |
| 45 | Break-even and the risk limit are different |
| 46 | The 12% cap selects 80 fewer July loans |
| 47 | Why expected value fell in the cap replay |
| 48 | Stress one loan before stressing the portfolio |
| 49 | Stress the same 483 loans, without picking new ones |
| 50 | Where did the €242k drop come from? |
| 51 | Solved check: what is a four-point PD error worth? |
| 52 | Check who bears the calibration error |
| 53 | Use intervals before ranking the subgroups |
| 54 | What can we say about declined borrowers? |
| 55 | Make two decisions, not one |
| 56 | A monitoring alert should say who acts |
| 57 | Match the action to the evidence |
| 58 | Write a decision the committee can check |
| 59 | What must happen before broader use? |
| 60 | Python: reproduce the lending and stress checks |
| 61 | Optional mathematics and worked calculations |
| 62 | Calculate one part of PSI by hand |
| 63 | Calculate the interval for 3 defaults out of 38 |
| 64 | An O/E interval has a different denominator |
| 65 | A smaller slope brings extremes closer together |
| 66 | Isotonic regression can combine neighbors |
| 67 | Why the fit-sample ratio can equal one |
| 68 | Compare errors loan by loan |
| 69 | Reconcile the €436.11 error from slide 12 |
| 70 | Solved check: when would manual review pay? |
| 71 | Brier loss squares the error for each loan |
| 72 | Where the examples and plots come from |
| 73 | Weekly assignment: write the independent review |
| 74 | Independent validation of a credit decision |

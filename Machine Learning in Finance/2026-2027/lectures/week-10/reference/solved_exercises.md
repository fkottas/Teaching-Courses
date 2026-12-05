# Fully solved class exercises

## A. Hand-score the application (slides 4–9)

The existing line has €700 drawn and a €1,000 limit. Utilization is €700/€1,000 = 70%. The past late flag equals 1. The row with at least 60% use and a late flag scores 8%. That is at or above 7%, so the policy assigns **manual review**. A €100 payment leaves €600 drawn, which is exactly 60% and still scores 8%. The first allowed €50-step amount that changes the band is €150. The €550 balance is 55%, and with late unchanged the loan scores 3% and goes to ordinary checks. This is a hypothetical replay, not an instruction to an actual borrower.

## B. Explain 8% relative to D01 (slides 11–18)

| Order | Start | First score | Final | Utilization increment | History increment |
|---|---:|---:|---:|---:|---:|
| Utilization, then history | 2% | 4% | 8% | 4 − 2 = 2 pp | 8 − 4 = 4 pp |
| History, then utilization | 2% | 3% | 8% | 8 − 3 = 5 pp | 3 − 2 = 1 pp |

Average the increments **for each feature**. Utilization: (2 + 5)/2 = 3.5 pp. History: (4 + 1)/2 = 2.5 pp. Check 2% + 3.5 pp + 2.5 pp = 8%. The two separate removals from the full model score would change the score by 5 and 4 pp. They count the same extra 3 pp interaction twice and therefore cannot be added as shares of the 6 pp gap.

For four historical donors, the empty/reference, utilization-only, late-only and both means are 4.25%, 6%, 5.50% and 8%. Utilization averages (6−4.25) and (8−5.5) to give 2.125 pp. History averages (5.5−4.25) and (8−6) to give 1.625 pp. Check 4.25% + 2.125 pp + 1.625 pp = 8%.

## C. Why did the audit loss change? (slides 24–32)

Using original predictions 0.02, 0.03, 0.04, 0.08 and later labels 0, 0, 0, 1 gives four squared errors 0.0004, 0.0009, 0.0016 and 0.8464. Their mean is 0.212325.

Move the late flag from R04 to R03 and R03’s flag to R04. The last two PDs become 0.08 and 0.04. The outcomes do not move. The last two errors become 0.0064 and 0.9216. The mean is 0.232325. The added loss is **0.020000**. This is one order. Enumerating all 24 row orders yields the average loss increase **0.010000** for past late status and **0.012500** for utilization. The small synthetic example teaches arithmetic, not population performance.

## D. Find an ICE value and a PDP value (slides 45–48)

At trial utilization 70%, R04’s own late flag, 1, gives an 8% prediction. At 50%, that same borrower’s prediction is 3%. Those are two points on one ICE curve. For the PDP at 70%, the four rows keep their own late flags 0, 1, 0, 1. They return 4%, 8%, 4%, 8%. The **PDP** point is 6%, the average of those four scores. It is not the prediction for a particular borrower.

## E. Price the file, then apply the review rule (slides 52–60)

With 8% PD, gain €120 and loss magnitude €880, expected net is 0.92 €120 − 0.08 €880 = €110.40 − €70.40 = **€40**. Break-even is €120/(€120+€880) = **12%**, while manual review still starts at **7%**. With the larger loss of €1,680 the same score gives €110.40 − €134.40 = **−€24**.

R03 at 65% utilization has no late flag and scores **4%**. Its utilization contribution relative to D01 is +2 pp in both orders; the late flag contribution is zero. It goes to ordinary checks because 4% < 7%. With gain €120 and loss €1,680 its expected net is 0.96 €120 − 0.04 €1,680 = **€48**.

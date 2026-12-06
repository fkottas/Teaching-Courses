# Week 11 solved classroom examples

These are practice solutions. The [weekly assignment](../assignment/README.md) uses new choices and is separate.

## 1. Which test would have caught the disputed score? (slides 6–11)

**Question.** Could the 9.29% versus 15.96% difference be explained by changing the 12% cap?

**Solution.** The cap acts after scoring. In this example both paths use the same coefficient for the bureau record, −0.95. Swapping the correct −0.10 for stale +0.55 changes the contribution by `−0.95 × (0.55 − (−0.10)) = −0.6175` log-odds units, producing 9.29% instead of 15.96%. Replay the two timestamped records and assert the live system selects the record that was available at application time. Then separately assert the rule declines a 15.96% score. An unchanged score with a different action would need a separate policy check.

## 2. Can we use all booked loans in July? (slides 13–16, 21)

**Question.** There were 6,468 booked loans, but only 3,152 have 12-month outcomes at the snapshot. What happens to the rest?

**Solution.** `6,468 − 3,152 = 3,316` booked loans have too little follow-up. For example, October 2025 bookings are nine months old at July 2026 month-end, so they cannot supply a full 12-month label. Leave unavailable labels blank. Filling them with zero would inflate the denominator and count unknown outcomes as repaid.

## 3. Is a 7.89% observed rate enough to reject a 5% forecast? (slides 27–28)

**Question.** The group contains 38 mature loans and three defaults.

**Solution.** The model expects `38 × 0.05 = 1.90` defaults; the observed rate is `3 / 38 = 7.89%` and O/E is `3 / 1.90 = 1.58`. The 95% Wilson interval for the observed rate is approximately 2.72%–20.80%, containing 5%. The point estimate is higher, but one sample does not make the error clear. Monitor further mature loans rather than treating this alone as a reason to roll back.

## 4. Which calibration result belongs in the memo? (slides 34–41)

**Question.** Suppose a map is fitted on July alone to match its 49 observed defaults. Another uses April–May to fit, June to select, and predicts 38.12 in July. Which is evidence for later performance?

**Solution.** Use the second comparison. The first map used July to learn the adjustment, so matching the count is evidence of fitting, not a held-out test. Under the locked comparison, the same 483 loans produce 31.11 original expected defaults, 38.12 adjusted expected defaults and 49 observed. Adjustment helps but leaves a count discrepancy. A clean replay and more mature cohorts are separate requirements before broader use.

## 5. What is the value of one loan under stress? (slides 44–49)

**Question.** The original PD is 10%. Gain on repayment is €1,140; exposure is €12,000 and LGD is 45%. Recompute expected net with 1.60× PD and 65% LGD.

**Solution.** Initially the loss on default is `€12,000 × 0.45 = €5,400`, and the net is `0.90 × €1,140 − 0.10 × €5,400 = €486`. Under stress, PD is 16% and loss on default is €7,800. The expected net is `0.84 × €1,140 − 0.16 × €7,800 = −€290.40`. We tested the same loan. We did not change the cap or approve a new one.

## 6. Why can approvals change while AUC stays the same? (slides 29–31, 43–47)

**Question.** Three borrowers have 3%, 8%, and 12% original PD. The adjustment yields 3.72%, 9.80%, and 14.55%.

**Solution.** The order is unchanged, so the transformation does not change AUC in a matched sample. At the 12% inclusive cap, all three clear the original risk screen, but the third now fails. At the portfolio level, the fixed 12% cap changes 483 selections to 403. The rank statistic alone cannot measure lending volume or economic value.

[Back to Week 11](../README.md) · [Worked mathematics](mathematics.md)

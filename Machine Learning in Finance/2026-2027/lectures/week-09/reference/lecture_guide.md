# Lecture 09 — Why did the bank miss November?

Machine Learning in Finance · National and Kapodistrian University of Athens

It is the end of February 2024. The simulated bank expected about **130 defaults** from its 1,000 November applications. It counted **208** after completing three months of follow-up. The committee wants two answers: why did the forecast miss, and what should change about approval decisions?

## 1. Reconstruct the alert (slides 2–16)

Start with application **22125**, one row in the November file. At application the model predicted **6.20%** default risk. On approval, the bank gains **€463.52** if the loan is repaid and loses **€4,405.29** if it defaults. The original prediction gives about **€162** of expected net. The loan actually defaults. This is possible even with a well-calibrated probability, so it is not evidence on its own that the forecast is poor.

The deal breaks even at **9.52%** because the gain divided by gain plus loss gives the probability at which expected net is zero. Keep that threshold in mind. A higher probability can cross it even if the borrower’s position in the risk ranking does not change.

Add the same frozen probabilities across all November rows to obtain **129.9 expected defaults**. Count the observed outcomes only once their windows are complete: November’s result is ready at February close. January’s report cannot treat its incomplete labels as zero.

## 2. Ask whether the applicants changed (slides 17–40)

Use the model-free group-rate calculation to diagnose **76 additional defaults relative to October**, separately from the **78.1-default forecast gap** on November’s rows.

| Test | What was held fixed? | What happened? |
|---|---|---|
| April → May | Apply April group default rates to May group sizes. | Group B grew from 239 to 509. Changing sizes predicts 120.7 defaults rather than April’s 95; May actually had 124. |
| October → November | Apply October’s group rates to November’s group sizes. | Group B grew by just one. Changing sizes predicts 132.13 defaults rather than October’s 132; November actually had 208. |

Calculate the second counterfactual directly: **458 × (29 ÷ 459) + 542 × (103 ÷ 541) = 132.13**. The first term asks what would happen among November’s group A applicants if they retained the October group A rate. The second does the same for B. The difference from 132 is about **0.13** defaults; the remaining **75.87** is the contribution of the higher rates *within* the two measured groups. This checks an explanation; it does not identify a real-world cause.

Use fixed bins for monitoring. For example, the lowest utilization bin had 1,099 applicants out of 4,000 in the reference and 180 out of 1,000 in May. After adding **0.5** to each of five counts in each window, compute the share difference and the log of the share ratio. That bin contributes about **0.0400** to May’s total PSI of **0.1197**. Read the underlying shares to see the direction. Monitor the mature target as a monthly default rate with its denominator; PSI on the two outcomes summarizes magnitude but does not explain the shift.

## 3. Test the probabilities and the ordering separately (slides 41–62)

Start with November’s observed-to-expected ratio: **208 ÷ 129.9 ≈ 1.60**. Then ask which parts of the score range underpredict. One calibration dot comes from the 334 cases below 5% predicted risk: their mean forecast is **3.21%** and the actual fraction is **27 ÷ 334 = 8.08%**. The other dots are built the same way.

Read the four worked November rows. Brier and log loss ask how close the actual probabilities are to the outcomes. AUC and average precision use how the model orders the rows. A common shift to log-odds can improve the probabilities without improving the ordering. In June, fit that shift using the **already mature November–March cohorts only**. On the untouched July–September applications, the adjustment moves expected defaults from about **382 to 643** with **636** observed. AUC remains **0.7567**. For application 22125, the June adjustment would move the same terms to about **−€134** in expected net. That last comparison is retrospective: the adjustment was not available at the time of application.

## 4. Compare approvals at equal volume (slides 63–81)

Give each rule the same 600 monthly slots across the later 3,000 applicants. The first rule approves the lowest PDs. The second ranks applications by expected euros using the adjusted probabilities and the application-specific gain and loss. Report realized euros using each approved application’s actual simulated outcome, not its estimated probability.

At 60% volume the value rule earns **€30.84 per eligible applicant**, compared with **−€4.09** for lowest frozen PD. Lower losses outweigh the reduction in gains from repaid loans. Next keep approvals and outcomes fixed and raise losses by 10%: the value rule falls to **−€1.16 per eligible applicant**. The committee can test the altered rule, but the result is sensitive to recovery assumptions. The simulation also supplies outcomes that are normally missing for applicants declined in practice.

## 5. Reproduce the decision (slides 82–90)

Run the [notebook](../notebooks/lecture_09_monitoring_and_financial_performance.ipynb) or use `python case_numbers.py` from the lecture folder to trace the specific exhibits. The [mathematical reference](mathematics.md) lists the notation and the worked numbers by slide. The classroom case is solved at 60%; only the [weekly assignment](../assignment/README.md) asks you to compare the rules at a new quota and loss stress.

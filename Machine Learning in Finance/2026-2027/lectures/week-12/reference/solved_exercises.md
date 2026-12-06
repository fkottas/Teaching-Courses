# Worked practice — with solutions

## 1. How does the bias move if the borrower does not default?

Keep the original inputs and parameters, so that the initial probability is still 0.261150. For y = 0 the loss is −ln(1−0.261150) ≈ 0.302660. The logit gradient is p−y = +0.261150. Because the bias adds to the logit one for one, its gradient is also +0.261150. With the other eight parameters fixed, the update is −0.10×0.261150 = −0.026115, so c changes from −1.000000 to −1.026115.

The new logit is −1.066115. Sigmoid gives a lower default probability of 0.256143. The loss is now −ln(1−0.256143) ≈ 0.295906. Compare the direction with the defaulted case: the same old probability gives a different training signal when y changes.

## 2. Why can a correct gradient direction still increase loss?

For Q(w)=(w−3)² at w=1, the slope is −4 and loss is 4. With η=0.25, the step is +1 and loss at w=2 is 1. With η=1.25, the step is +5 and loss at w=6 is 9. Both moves are rightward because the slope at w=1 is negative. The larger one crosses the minimum and travels far enough to end at a worse point.

## 3. What happens when a different borrower activates only one hidden neuron?

Use the original network with `x=(0.10, 0.60)` and `y=1`. The first hidden score is `0.10−0.60−0.10=−0.60`, which becomes zero. The second score is `0.05+0.60−0.20=0.45`, which stays positive. Thus the logit is `1.20×0−0.70×0.45−1.00=−1.315`. Sigmoid produces `0.21165`, and loss is `1.55281`.

On the backward pass, `p−y=−0.78835`. The first hidden-score gradient is zero: multiply `−0.78835` by the outgoing weight `+1.20` and the ReLU slope of zero. The second is `−0.78835×(−0.70)×1=+0.55184`. For the utilization-to-neuron-2 weight, multiply by utilization `0.60` to get `+0.33111`. The output weight from neuron 1 gets zero as well, because its input activation was zero. One inactive row does not imply the neuron is useless.

## Optional 1. Why is the next CNN response smaller than the first?

For the first window `(0.20, 0.35, 0.40)` the response is `−0.10+0.07+0.32−0.10=0.190`. The next window is `(0.35, 0.40, 0.40)`: response `−0.175+0.080+0.320−0.10=0.125`. The newest value is unchanged, so its contribution stays at `0.32`. The oldest value is now higher and receives the negative weight, reducing the response by more than the middle observation increases it.

## Optional 2. How does one future month change the attention result?

At query time 2, exponentiate scores `0.80` and `1.40` and divide by their total. You get weights `(0.35434, 0.64566, 0)` and context `0.52283`. Adding the future score `2.10` to that denominator gives it weight `0.56525`. The unmasked context would be `0.76429`. The difference is not a performance improvement: it came from information unavailable at the prediction time.

## Optional 3. Is a small AUC lead enough to switch?

Full-history logistic AUC is 0.77556 and GRU AUC is 0.77911. Under the fixed approval policy each selected set has 14 defaults. Hence both have `186×€1,140 − 14×€5,400 = €136,440` in simulated realized payoff. The paired AUC difference interval includes zero and there are only two synthetic test cohorts. Keep history logistic as a candidate. Advance the GRU only if independent, matured vintages show a meaningful, stable decision benefit after accounting for operational costs.

## Optional 4. Where could data timing invalidate a good result?

Suppose a data extract marked a payment as late using an update posted two days after the borrower was scored, even though its payment due date was in the prior month. A model trained with that extract would appear to use pre-application history, but the updated flag was not known at scoring time. Rebuild the input as it was actually available at the cutoff and repeat the validation. A sequence mask cannot correct the original timestamp error.

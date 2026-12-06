# Train one neural network by hand

Machine Learning in Finance · Lecture 12 · Dr. Ferdinantos Kottas

Work in order. **Forward propagation** computes a prediction and its loss. **Backpropagation** computes a derivative for each weight and bias. **Gradient descent** uses those derivatives to update the parameters. The network stays fixed during both propagation passes.

All numbers are about a synthetic borrower. Keep full precision in your code and round only when presenting.

## 1. Forward propagation: old weights to a prediction

At scoring, debt-to-income is 0.60 and revolving credit utilization is 0.30. Those are `x₁` and `x₂`. We later observe default within 12 months, so `y = 1`. The label is used in the loss, never as an input to the network.

| Neuron | Weight on its first input | Weight on its second input | Bias |
|---|---:|---:|---:|
| Hidden 1 | 1.00 | −1.00 | −0.10 |
| Hidden 2 | 0.50 | 1.00 | −0.20 |
| Output | 1.20 | −0.70 | −1.00 |

1. **Hidden score 1**: `z₁ = 1.00×0.60 − 1.00×0.30 − 0.10 = 0.20`. ReLU is the maximum of zero and its input, so `h₁ = 0.20`.
2. **Hidden score 2**: `z₂ = 0.50×0.60 + 1.00×0.30 − 0.20 = 0.40`. ReLU leaves `h₂ = 0.40`.
3. **Output logit**: `s = 1.20×0.20 − 0.70×0.40 − 1.00 = −1.04`. Sigmoid gives `p = 1/(1+exp(1.04)) = 0.26114999`.
4. **Loss**: default occurred, so we take minus the natural logarithm of the probability of default: `−ln(0.26114999) = 1.34266035`. If the same score had label 0, the loss would be `−ln(1−0.26114999) = 0.30266035`.

## 2. Gradient descent with only one adjustable bias

First perform a separate experiment that freezes eight of the nine parameters. The two hidden contributions add to `0.24−0.28 = −0.04`. Any value of the output bias `c` therefore gives a logit of `−0.04 + c`. Try a temporary move that changes c but nothing else.

| Bias c | Logit | Predicted default probability | Loss, y = 1 |
|---:|---:|---:|---:|
| −1.10 | −1.14 | 0.242320 | 1.417495 |
| −1.00 | −1.04 | 0.261150 | 1.342660 |
| −0.90 | −0.94 | 0.280900 | 1.269755 |

The average slope over the increase from −1.00 to −0.90 is `(1.269755−1.342660)/0.10 ≈ −0.72905`. A centered trial compares both sides. With steps of 0.001 around −1.00, the centered estimate is close to `−0.738850`. **The negative sign means a small increase in c lowers loss.**

The learning rate `η` determines distance. With η = 0.10 and the local gradient −0.738850, the change is `−η×gradient = +0.073885`. The new bias is `−0.926115`. That gives logit `−0.966115`, probability `0.275656` and loss `1.288603`. Only one parameter changed.

![Bias-only loss and the effect of learning rate on a simple loss](../figures/05_slopes_and_updates.png)

A different exercise isolates step size: for `Q(w)=(w−3)²` at `w=1`, loss is 4 and slope is −4. With η = 0.25 the new w is 2 and loss is 1. With η = 1.25 the new w is 6 and loss is 9. Both moves followed the correct local direction, but the second went too far.

## 3. Backpropagation: compute the derivatives, with old weights

**Reset** to the old parameter vector before continuing. In particular, `c = −1.00` again.

### Start at the loss

For y = 1, `dL/dp = −1/p ≈ −3.829217`. Sigmoid gives `dp/ds = p(1−p) ≈ 0.192951`. Multiply along the path from the loss back to the logit:

```math
\frac{\partial L}{\partial s}
=\frac{\partial L}{\partial p}\frac{\partial p}{\partial s}
=\left(-\frac{1}{p}\right)p(1-p)=p-1=-0.738850.
```

For y = 0, use `dL/dp = 1/(1−p)` instead. Multiplication by `p(1−p)` leaves `p`. Both cases give `p−y`. This represents a slope of **loss against logit**, not a prediction error in percentage points.

### Find the output gradients

- For `v₁`, the local slope of s is its input `h₁=0.20`, so the loss gradient is `−0.738850×0.20 = −0.147770`.
- For `v₂`, the input is `h₂=0.40`, so the gradient is `−0.295540`.
- For `c`, adding one unit of bias adds one unit to s, so the gradient is `−0.738850`.

### Reach both hidden neurons

The loss slope at a raw hidden score equals the output slope × its old output weight × its ReLU slope. Both original z values are positive so both ReLU slopes equal 1.

- `δ₁ = −0.738850×1.20×1 = −0.886620`.
- `δ₂ = −0.738850×(−0.70)×1 = +0.517195`.

Now multiply the destination slope by the number on each incoming link. For `w₁₁` this is `δ₁×x₁ = −0.886620×0.60 ≈ −0.531972`. For `w₁₂` use `x₂=0.30` instead. For each hidden bias the multiplying value is 1. The signs differ between the two hidden neurons because their old output weights have opposite signs.

**If two paths share a variable, add the path contributions.** For example, the input x₁ reaches both hidden scores. Its two contributions are `−0.886620×1.00` and `0.517195×0.50`, and their sum is about −0.628023. We do not change x₁ in training: it is data, not a parameter.

**Numerical check of one weight:** At w₁₁ = 0.999900, loss is 1.3427135451. At w₁₁ = 1.000100, loss is 1.3426071507. Their difference divided by 0.000200 is about −0.531972, which matches the chain rule. The notebook verifies all nine gradients.

## 4. Use the complete old gradient for a simultaneous update

In each row, subtract η × gradient with η = 0.10. Do not recalculate hidden activations while changing one parameter at a time.

| Parameter | Original value | Loss gradient | Signed step | Updated value |
|---|---:|---:|---:|---:|
| w11 | 1.000000 | −0.531972 | +0.053197 | 1.053197 |
| w12 | −1.000000 | −0.265986 | +0.026599 | −0.973401 |
| w21 | 0.500000 | +0.310317 | −0.031032 | 0.468968 |
| w22 | 1.000000 | +0.155159 | −0.015516 | 0.984484 |
| b1 | −0.100000 | −0.886620 | +0.088662 | −0.011338 |
| b2 | −0.200000 | +0.517195 | −0.051720 | −0.251720 |
| v1 | 1.200000 | −0.147770 | +0.014777 | 1.214777 |
| v2 | −0.700000 | −0.295540 | +0.029554 | −0.670446 |
| c | −1.000000 | −0.738850 | +0.073885 | −0.926115 |

Recompute both hidden values:

- `h₁ = ReLU(1.053197×0.60 − 0.973401×0.30 − 0.011338) ≈ 0.328560`.
- `h₂ = ReLU(0.468968×0.60 + 0.984484×0.30 − 0.251720) ≈ 0.325007`.

The new output is `s ≈ 1.214777×0.328560 − 0.670446×0.325007 − 0.926115 = −0.744887`. Sigmoid gives `p ≈ 0.321936` and the loss for this defaulted borrower is now `1.133402`.

| Experimental condition | Probability p | Loss for y = 1 |
|---|---:|---:|
| Before any update | 0.261150 | 1.342660 |
| Change only the output bias | 0.275656 | 1.288603 |
| Reset and update all nine parameters | 0.321936 | 1.133402 |

This is a before-and-after check on the **training example**. It does not measure test performance.

## 5. From a single example to a batch

A second borrower is assumed to have p = 0.20 and y = 0, so its loss is `−ln(0.80) ≈ 0.223144`. The mean loss for these two rows is `(1.342660 + 0.223144)/2 ≈ 0.782902`. The same output bias moves both logits one for one, so its mean gradient is `(−0.738850+0.200000)/2 ≈ −0.269425`. The bias step would be +0.026943 at η = 0.10.

The [notebook](../notebooks/lecture_12_neural_networks.ipynb) reproduces these arithmetic steps. Work the [solved practice](solved_exercises.md) before the [assignment](../assignment/README.md). The [architecture guide](architecture_guide.md) is optional after these foundations.

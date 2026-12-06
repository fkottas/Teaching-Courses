# Week 12 equations by slide

Use the [worked mathematics](mathematics.md) for variable definitions, numerical substitutions and interpretations. Numbers below match the [slide index](../slides/slide_index.md).

## Slide 7 — Multiply the inputs, then add the bias

```math
z_1=w_{11}x_1+w_{12}x_2+b_1
```

## Slide 13 — Forward pass: hidden neuron 1

```math
h_1=\max(0,z_1),\qquad z_1=1.00x_1-1.00x_2-0.10
```

## Slide 14 — Forward pass: hidden neuron 2

```math
h_2=\max(0,z_2),\qquad z_2=0.50x_1+1.00x_2-0.20
```

## Slide 15 — Forward pass: combine the hidden values

```math
s=v_1h_1+v_2h_2+c
```

## Slide 17 — Forward pass: the probability is 26.11%

```math
p=\sigma(s)=\frac{1}{1+e^{-s}}
  =\frac{1}{1+e^{1.04}}
```

## Slide 19 — Binary cross-entropy scores the prediction

```math
L=-\big[y\ln(p)+(1-y)\ln(1-p)\big]
```

## Slide 25 — Estimate the slope by changing the bias

```math
\text{slope over the step}=\frac{L(c+\varepsilon)-L(c)}{\varepsilon}
```

## Slide 29 — Gradient descent: update c once

```math
c_{\mathrm{new}}=c_{\mathrm{old}}-\eta \frac{\partial L}{\partial c}
```

## Slide 31 — Learn why step size matters using one parameter

```math
\left.\frac{dQ}{dw}\right|_{w=1}=2(1-3)=-4,\qquad
  w_{\mathrm{new}}=1+4\eta
```

## Slide 37 — First local slope: how loss changes with p

```math
\frac{\partial L}{\partial p}=-\frac{1}{p}
```

## Slide 38 — Second local slope: how p changes with s

```math
\frac{\partial p}{\partial s}=\sigma(s)\big(1-\sigma(s)\big)=p(1-p)
```

## Slide 39 — Multiply the two slopes to get ∂L/∂s

```math
\frac{\partial L}{\partial s}
  =\frac{\partial L}{\partial p}\frac{\partial p}{\partial s}
  =\left(-\frac{1}{p}\right)p(1-p)=p-1
```

## Slide 41 — Find an output weight gradient

```math
\frac{\partial L}{\partial v_1}
  =\frac{\partial L}{\partial s}\frac{\partial s}{\partial v_1}
  =(p-y)h_1
```

## Slide 44 — Trace the loss to hidden neuron 1

```math
\delta_1=\frac{\partial L}{\partial z_1}
  =\underbrace{(p-y)}_{\text{loss to }s}
   \underbrace{v_1}_{s\text{ to }h_1}
   \underbrace{\operatorname{ReLU}'(z_1)}_{h_1\text{ to }z_1}
```

## Slide 45 — Trace the loss to hidden neuron 2

```math
\delta_2=(p-y)\,v_2\,\operatorname{ReLU}'(z_2)
```

## Slide 48 — When paths meet, add their contributions

```math
\frac{\partial L}{\partial x_1}=\delta_1\,w_{11}+\delta_2\,w_{21}
```

## Slide 50 — Reset before making the full update

```math
\theta_{\mathrm{new}}=\theta_{\mathrm{old}}-\eta\,\nabla_\theta L(\theta_{\mathrm{old}})
```

## Slide 52 — New forward pass: recompute both hidden values

```math
z_1^{\mathrm{new}}=w_{11}^{\mathrm{new}}x_1+w_{12}^{\mathrm{new}}x_2+b_1^{\mathrm{new}}
```

## Slide 53 — New forward pass: recompute the logit and loss

```math
s_{\mathrm{new}}=v_1^{\mathrm{new}}h_1^{\mathrm{new}}+
  v_2^{\mathrm{new}}h_2^{\mathrm{new}}+c^{\mathrm{new}}
```

## Slide 56 — Average the gradients before applying the step

```math
\frac{\partial L_{\mathrm{batch}}}{\partial c}
 =\frac{(p_1-y_1)+(p_2-y_2)}{2}
```

## Slide 71 — CNN: calculate a response from three months

```math
-0.50(0.40)+0.20(0.55)+0.80(0.80)-0.10=0.45
```

## Slide 74 — RNN: compute one state update

```math
h_t=\tanh(0.50x_t+0.80h_{t-1})
```

## Slide 76 — GRU: calculate one component of the state

```math
h_t=(1-u_t)h_{t-1}+u_t\widetilde h_t
```

## Slide 80 — Attention: exclude a month that is not yet known

```math
\mathrm{softmax}(0.80,1.40,-\infty)\approx(0.35434,0.64566,0)
```

## Slide 84 — A small ranking gain need not improve lending value

```math
V=(200-d)\times1{,}140-d\times5{,}400
```

# Lecture 11 equations

[Worked mathematics](mathematics.md) · [Back to Week 11](../README.md)

Copyable LaTeX for the typeset equations. Each slide defines its notation and works a numerical example.

## Slide 8: Convert the score to a probability

```math
p=\frac{1}{1+\exp(-z)}
```

## Slide 24: The portfolio has more defaults than forecast

```math
E=\sum_{i=1}^{N}p_i,\qquad O=\sum_{i=1}^{N}y_i,\qquad \mathrm{O/E}=\frac{O}{E}
```

## Slide 31: Work the 8% forecast through the adjustment

```math
\mathrm{odds}_{\mathrm{new}}=\frac{p}{1-p}\exp(a),\qquad q=\frac{\mathrm{odds}_{\mathrm{new}}}{1+\mathrm{odds}_{\mathrm{new}}}
```

## Slide 45: Break-even and the risk limit are different

```math
V=(1-p)G-pL=G-p(G+L),\qquad p^*=\frac{G}{G+L}
```

## Slide 62: Calculate one part of PSI by hand

```math
\mathrm{PSI}=\sum_{k=1}^{6}(s_k-r_k)\ln\!\left(\frac{s_k}{r_k}\right)
```

## Slide 63: Calculate the interval for 3 defaults out of 38

```math
\frac{r+\frac{z^2}{2N}\ \pm\ z\sqrt{\frac{r(1-r)}{N}+\frac{z^2}{4N^2}}}{1+\frac{z^2}{N}}
```

## Slide 64: An O/E interval has a different denominator

```math
\left[\frac{Q_{\chi^2}(0.025;2O)}{2E},\,\frac{Q_{\chi^2}(0.975;2O+2)}{2E}\right]
```

## Slide 65: A smaller slope brings extremes closer together

```math
\mathrm{logit}(q)=z_0+b\,[\mathrm{logit}(p)-z_0]
```

## Slide 67: Why the fit-sample ratio can equal one

```math
\frac{\partial\mathcal L}{\partial a}=\sum_{i=1}^{N}(y_i-q_i)=0\quad\Longrightarrow\quad\sum_i q_i=\sum_i y_i
```

## Slide 68: Compare errors loan by loan

```math
d_i=\ell(y_i,q_i)-\ell(y_i,p_i),\qquad \bar d=\frac{1}{N}\sum_{i=1}^{N}d_i
```

## Slide 69: Reconcile the €436.11 error from slide 12

```math
V_{\mathrm{live}}-V_{\mathrm{replay}}=(p_{\mathrm{replay}}-p_{\mathrm{live}})(G+L)
```

## Slide 71: Brier loss squares the error for each loan

```math
\mathrm{Brier}=\frac{1}{N}\sum_{i=1}^{N}(y_i-p_i)^2
```

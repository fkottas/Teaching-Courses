# Equations as they appear in the PowerPoint

Copyable LaTeX is provided here. For symbol definitions and complete calculations for the five Python examples, see [Teaching guide](worked_explainers.md).

## Slide 5 — Convert the loan facts into two inputs

$$
\mathrm{Utilization}=\frac{\text{balance used}}{\text{credit limit}}=\frac{700}{1000}=0.70
$$

## Slide 10 — Why €150 is the first feasible payment

$$
a^*=\min\{a\in\{0,50,100,150,200\}:\ p((700-a)/1000,1)<0.07\}
$$

## Slide 16 — The two inputs create an extra 3 points together

$$
\Delta_{UL}=[r(1,1)-r(0,1)]-[r(1,0)-r(0,0)]=(8-3)-(4-2)=3\,\mathrm{pp}
$$

## Slide 17 — SHAP gives each path equal weight

$$
\phi_U=\tfrac12[(4-2)+(8-3)]=3.5\,\mathrm{pp},\qquad\phi_L=\tfrac12[(3-2)+(8-4)]=2.5\,\mathrm{pp}
$$

## Slide 22 — Write the same rule as a formula

$$
r(u,l)=2+2u+l+3ul
$$

## Slide 25 — Measure the prediction error for one loan

$$
e_i=(y_i-p_i)^2
$$

## Slide 30 — Which loans account for the added error?

$$
\Delta B=\frac1n\sum_{i=1}^{n}\big[(y_i-\widetilde p_i)^2-(y_i-p_i)^2\big]
$$

## Slide 33 — The loss function is part of the importance result

$$
\ell_i=-\big[y_i\log p_i+(1-y_i)\log(1-p_i)\big],\qquad L=\frac1n\sum_i\ell_i
$$

## Slide 36 — Two copied features need a different shuffle

$$
\Delta B=B_{\text{after shuffle}}-B_0
$$

## Slide 38 — A trained tree can recover the four scores

$$
\widehat p_{\mathrm{leaf}}=\frac{\text{defaults in leaf}}{\text{loans in leaf}}
$$

## Slide 39 — How the tree chose its first split

$$
G(q)=1-q^2-(1-q)^2,\qquad \Delta G=G(q)-\frac{n_L}{n}G(q_L)-\frac{n_R}{n}G(q_R)
$$

## Slide 40 — How split gains become global importance

$$
g_j=\sum_{s:\,j(s)=j}\frac{n_s}{N}\Delta G_s,\qquad \mathrm{MDI}_j=\frac{g_j}{\sum_k g_k}
$$

## Slide 41 — The same inputs can give different risk scores

$$
\widehat p(x)=\sigma(\widehat\beta_0+\widehat\beta_Uu+\widehat\beta_Ll),\qquad \sigma(z)=\frac1{1+e^{-z}}
$$

## Slide 42 — Can a newly trained model cope without an input?

$$
\Delta B_{-j}=B(\widehat f_{-j};X_{-j},y)-B(\widehat f;X,y)
$$

## Slide 43 — Compare reliance of the two frozen models

$$
\widehat I_j=\frac1R\sum_{b=1}^{R}\Big[B(\widehat f;\widetilde X_j^{(b)},y)-B(\widehat f;X,y)\Big]
$$

## Slide 44 — How much does one shuffle result vary?

$$
\text{Central 90\% of shuffle draws: }[Q_{0.05}(\Delta B),\ Q_{0.95}(\Delta B)]
$$

## Slide 45 — Trace R04 as utilization changes

$$
\mathrm{ICE}_{i}(u)=f(u,\ell_i)
$$

## Slide 48 — The average curve belongs to no single borrower

$$
\mathrm{PDP}(u)=\frac1n\sum_{i=1}^{n} f(u,\ell_i)
$$

## Slide 54 — Break-even has its own cutoff

$$
V(p)=(1-p)G-pL=G-p(G+L)
$$

## Slide 56 — Same 8% risk, different economic outcomes

$$
V_1(p)=120-1000p,\qquad V_2(p)=120-1800p
$$

## Slide 63 — Odds, log odds and probabilities

$$
z=\log\!\left(\frac{p}{1-p}\right),\qquad p=\sigma(z)=\frac{1}{1+\exp(-z)}
$$

## Slide 64 — The same log-odds change moves two PDs differently

$$
\frac{dp}{dz}=p(1-p),\qquad \Delta p=\sigma(z+0.4)-\sigma(z)
$$

## Slide 66 — Where the Shapley weights come from

$$
\phi_j=\sum_{S\subseteq M\setminus\{j\}}\frac{|S|!\,(m-|S|-1)!}{m!}\,\bigl[v(S\cup\{j\})-v(S)\bigr]
$$

## Slide 68 — KernelSHAP scores four versions of R04

$$
g(z)=\phi_0+\phi_U z_U+\phi_L z_L,\qquad w(k)=\frac{m-1}{\binom{m}{k}\,k(m-k)},\quad 0<k<m
$$

## Slide 69 — KernelSHAP finds the best split of 6 points

$$
J(a)=\tfrac12(a-2)^2+\tfrac12(5-a)^2,\qquad J'(a)=2a-7
$$

## Slide 70 — TreeSHAP uses counts for hidden splits

$$
v_s=\frac{n_L}{n_s}v_L+\frac{n_R}{n_s}v_R\qquad\text{when the split feature is hidden}
$$

## Slide 71 — TreeSHAP builds a bridge from 4.25% to 8%

$$
\begin{aligned}\phi_U&=\tfrac12[(6.00-4.25)+(8.00-5.50)]=2.125\ \mathrm{pp}\\[2pt]\phi_L&=\tfrac12[(5.50-4.25)+(8.00-6.00)]=1.625\ \mathrm{pp}\end{aligned}
$$

## Slide 72 — Mean absolute SHAP shows typical attribution size

$$
A_j=\frac1n\sum_{i=1}^{n}|\phi_{ij}|,\qquad A_U=\frac{1.375+2.125+1.375+2.125}{4}=1.750\,\mathrm{pp}
$$

## Slide 74 — LIME gives closer probes more weight

$$
w_k=\exp\!\left[-\frac{(u_k-u_0)^2}{2\sigma^2}\right],\qquad u_0=60,\quad \sigma=3
$$

## Slide 75 — LIME fits a line, then checks the errors

$$
g(u)=a+b(u-u_0),\qquad\min_{a,b}\sum_{k=1}^{4}w_k\big[r_k-g(u_k)\big]^2
$$

## Slide 76 — A short rule trades coverage for precision

$$
\mathrm{Precision}(A)=\frac{n(A\cap\mathrm{review})}{n(A)},\qquad \mathrm{Coverage}(A)=\frac{n(A)}{n}
$$

## Slide 78 — SAGE allocates a reduction in prediction loss

$$
\Phi_U=\tfrac12\{[B(\emptyset)-B(U)]+[B(L)-B(U,L)]\}
$$

## Slide 80 — ALE measures small changes inside observed bins

$$
d_k=\frac{1}{n_k}\sum_{i\,\in\,I_k}\big[r(e_k,\ell_i)-r(e_{k-1},\ell_i)\big]
$$

## Slide 81 — ALE adds the changes and puts zero at the mean

$$
a_k=\sum_{j=1}^{k}d_j,\qquad \bar a=\frac{\sum_j n_j a_j}{\sum_j n_j},\qquad \mathrm{ALE}_k=a_k-\bar a
$$

## Slide 83 — Integrated Gradients starts with a baseline path

$$
r(x)=2+6\max(0,x_1+x_2-1),\qquad x(\alpha)=(\alpha,\alpha)
$$

## Slide 84 — Integrated Gradients turns an area into a contribution

$$
\mathrm{IG}_j=(x_j-x_j^0)\int_0^1 [\partial_j r]\big(x(\alpha)\big)\,d\alpha
$$

# Key: Lesson 00 (Recap), Your turn

Problem: a coin with heads prob θ gives 7 heads and 3 tails in 10 independent flips.

(a) Independence makes the likelihood a product: \(L(\theta) = \theta^7 (1 - \theta)^3\).
Take ln: \(l(\theta) = 7 \ln \theta + 3 \ln(1 - \theta)\).
\(l(0.5) = 10 \ln 0.5 = -10 \ln 2 =\) **−6.9315**.

(b) \(l'(\theta) = \frac{7}{\theta} - \frac{3}{1 - \theta}\) (chain rule on \(\ln(1 - \theta)\) gives the minus sign).
Set to 0: \(7(1 - \theta) = 3\theta\), so **θ̂ = 7/10 = 0.7**.
\(l''(\theta) = -\frac{7}{\theta^2} - \frac{3}{(1 - \theta)^2}\). At 0.7: \(-7/0.49 - 3/0.09 = -14.286 - 33.333 =\) **−47.619 < 0**, so θ̂ is a max.

(c) \(H(0.7) = -0.7 \log_2 0.7 - 0.3 \log_2 0.3 = 0.7 \cdot 0.5146 + 0.3 \cdot 1.7370 =\) **0.8813 bits**.

(d) Likelihood under each coin:
- fair: \(0.5^{10} = 0.0009766\)
- biased: \(0.7^7 \cdot 0.3^3 = 0.0022236\)

Bayes: $$P(\text{biased} \mid \text{data}) = \frac{0.2 \cdot 0.0022236}{0.2 \cdot 0.0022236 + 0.8 \cdot 0.0009766} = \frac{0.00044471}{0.00122596} = \mathbf{0.3627}$$
Up from the prior 0.2, because 7 heads in 10 favour θ = 0.7.

Checked in Python (math module): every value above was recomputed.

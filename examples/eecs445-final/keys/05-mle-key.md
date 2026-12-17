# Key: Lesson 05 (MLE), Your turn

(a) \(\ln p(x; \theta) = \ln x - \ln \theta - \frac{x^2}{2\theta}\). Sum over i:
$$l(S_n; \theta) = \sum_i \ln x^{(i)} - n \ln \theta - \frac{\sum_i (x^{(i)})^2}{2\theta}$$

(b)
$$\frac{dl}{d\theta} = -\frac{n}{\theta} + \frac{\sum_i (x^{(i)})^2}{2\theta^2} = 0$$
Multiply by θ²: \(-n\theta + \frac{\sum_{i=1}^{n} (x^{(i)})^2}{2} = 0\).
$$\theta_{\text{MLE}} = \frac{\sum_i (x^{(i)})^2}{2n}$$

(c)
$$\frac{d^2 l}{d\theta^2} = \frac{n}{\theta^2} - \frac{\sum_{i=1}^{n} (x^{(i)})^2}{\theta^3}$$
At \(\hat{\theta}\), \(\sum_{i=1}^{n} (x^{(i)})^2 = 2n\hat{\theta}\), so this is \(\frac{n}{\hat{\theta}^2} - \frac{2n}{\hat{\theta}^2} = -\frac{n}{\hat{\theta}^2} < 0\). Max.
(Also: l → −∞ as θ → 0⁺ and as θ → ∞, so the single critical point is the global max.)

(d) \(\sum_{i=1}^{n} (x^{(i)})^2\) = 1 + 4 + 9 = 14, n = 3. **θ_MLE = 14/6 = 7/3 ≈ 2.333.**
Second derivative there: \(-\frac{3}{(7/3)^2} = -\frac{27}{49} \approx -0.551 < 0\).

(e) μ_MLE = (1+2+3+6)/4 = **3**.
\(\sigma^2_{\text{MLE}} = \frac{(1-3)^2 + (2-3)^2 + (3-3)^2 + (6-3)^2}{4} = \frac{4+1+0+9}{4} = \frac{14}{4}\) = **7/2 = 3.5** (divide by n, not n−1).

(f) θ_MLE = 12/40 = 3/10.
\(\theta' = \frac{1}{3}\cdot\frac{1}{2} + \frac{2}{3}\cdot\frac{3}{10} = \frac{1}{6} + \frac{1}{5} = \frac{11}{30}\).
Heads = N·θ' = 600 · 11/30 = **220**.

Checked in Python: grid search of l(θ) peaks at 2.3333; the pdf integrates to 1; numpy var (ddof=0) = 3.5; fractions give 11/30 and 220.

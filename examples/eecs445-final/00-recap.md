# Lesson 00: Recap of the background you need

Every rule below is used somewhere in lessons 01 to 09. The lesson numbers say where.

## Log and exp rules (used in lessons 02, 03, 05, 06, 07, 08)
- \(\ln(ab) = \ln a + \ln b\). \(\ln(a/b) = \ln a - \ln b\). \(\ln(a^b) = b \ln a\). ln 1 = 0.
- \(e^{\ln x} = x\). \(e^a \cdot e^b = e^{a+b}\). \(\ln(e^a) = a\).
- There is no rule for \(\ln(a + b)\).
- Example: \(\ln\left(\theta^2 (1-\theta)^x\right) = 2 \ln \theta + x \ln(1-\theta)\).

## log base 2 vs ln (used in lessons 02, 03, 05, 06, 07, 08)
- \(\log_2 x = \ln x / \ln 2\). Entropy in decision trees uses log2 (bits).
- AdaBoost α, MLE, EM, the VAE ELBO and BIC use ln.
- Convention: \(0 \cdot \log 0 = 0\), so a pure node has entropy 0.
- Example: \(\log_2 8 = \ln 8 / \ln 2 = 3\). \(H(1/4) = 0.25 \cdot 2 + 0.75 \cdot 0.415 = 0.811\) bits.

## Sums and products (used in lessons 02, 05, 06, 08)
- \(\sum_i c \cdot x^{(i)} = c \sum_i x^{(i)}\). \(\sum_{i=1}^{n} c = n c\).
- i.i.d. data: the likelihood is a product, and ln turns it into a sum: \(\ln \prod_i p(x^{(i)}) = \sum_i \ln p(x^{(i)})\).
- Example: \(\ln \prod_i \theta e^{-\theta x^{(i)}} = n \ln \theta - \theta \sum_i x^{(i)}\).

## Weighted averages and normalising (used in lessons 02, 03, 06, 08)
- Weighted average: \(\sum_i w_i v_i / \sum_i w_i\).
- Normalise: divide each weight by the sum Z, so the weights add to 1.
- Example: \(H(Y \mid X) = (5/8) \cdot 0.722 + (3/8) \cdot 0.918 = 0.796\).

## Derivatives and the chain rule (used in lessons 03, 05)
- \(\frac{d}{d\theta} \ln \theta = 1/\theta\). \(\frac{d}{d\theta} \theta^k = k \theta^{k-1}\). \(\frac{d}{d\theta} e^{a\theta} = a e^{a\theta}\).
- Chain rule: \(\frac{d f(g(\theta))}{d\theta} = f'(g(\theta)) \cdot g'(\theta)\).
- Example: \(\frac{d}{d\theta} \ln(1-\theta) = -1/(1-\theta)\). \(\frac{d}{d\hat{y}} \frac{1}{2}(y - \hat{y})^2 = -(y - \hat{y})\).

## Setting a derivative to zero (used in lessons 05, 06)
- Max or min: solve f′(θ) = 0. If f″(θ) < 0 there, it is a max.
- Concave (f″ < 0 everywhere): the one critical point is the global max.
- Pattern: \(a \ln \theta + b \ln(1-\theta)\) peaks at \(\theta = a/(a + b)\).
- Example: \(7 \ln \theta + 3 \ln(1-\theta)\) gives θ = 0.7.

## argmin and argmax (used in lessons 02, 03, 04, 05, 06, 09)
- \(\operatorname{argmax}_\theta f(\theta)\) is the θ that wins. \(\max_\theta f(\theta)\) is the value it reaches.
- An increasing function (like ln) keeps the argmax. \(\operatorname{argmax} f = \operatorname{argmin} (-f)\).
- Ties: the lessons say how to break them (smaller index first).
- Example: \(\operatorname{argmin}_j\) of (4, 1, 1, 7) with ties to the smaller j is j = 2.

## Square roots (used in lessons 01, 03)
- \(\sqrt{ab} = \sqrt{a} \sqrt{b}\). \(\sqrt{c^2} = c\) when c ≥ 0.
- Example: \(\sqrt{5c^4} = \sqrt{5} \cdot c^2\). \(e^\alpha = \sqrt{(1-\varepsilon)/\varepsilon}\).

## Conditional probability and the product rule (used in lessons 06, 07, 08)
- \(P(a \mid b) = P(a, b) / P(b)\).
- Product rule: \(P(a, b) = P(a) P(b \mid a)\). Chain: \(P(a, b, c) = P(a) P(b \mid a) P(c \mid a,b)\).
- Example: P(A) = 0.4, \(P(\text{red} \mid A) = 0.5\) gives \(P(A, \text{red}) = 0.2\).

## Marginalising (summing out) (used in lessons 06, 07, 08)
- \(P(b) = \sum_a P(a, b) = \sum_a P(a) P(b \mid a)\).
- Probabilities over all values sum to 1, so a table you sum over fully drops out.
- Example: \(P(\text{red}) = 0.4 \cdot 0.5 + 0.6 \cdot 0.25 = 0.35\).

## Bayes' rule (used in lessons 06, 07, 08)
- $$P(a \mid b) = \frac{P(a) P(b \mid a)}{\sum_{a'} P(a') P(b \mid a')}$$
- Same shape as the EM E-step \(p(j \mid i)\), the VAE posterior \(p(z \mid x)\) and Bayes-net queries.
- Example: \(P(A \mid \text{red}) = 0.2 / 0.35 = 4/7 \approx 0.571\).

## Independence (used in lessons 02, 05, 08)
- A ⊥ B: \(P(a, b) = P(a) P(b)\), so \(P(a \mid b) = P(a)\).
- Conditional: \(A \perp B \mid C\) means \(P(a, b \mid c) = P(a \mid c) P(b \mid c)\).
- i.i.d. = independent and identically distributed.
- Example: if X ⊥ Y then \(H(Y \mid X) = H(Y)\), so IG = 0.

## Expectation (used in lessons 06, 07, 09)
- \(\mathbb{E}[f(X)] = \sum_x p(x) f(x)\). It is linear: \(\mathbb{E}[aX + b] = a \mathbb{E}[X] + b\).
- Example: q = (0.75, 0.25), values (2, 6): E = 1.5 + 1.5 = 3.

## Bernoulli and categorical (used in lessons 02, 05, 06, 07, 08)
- Bernoulli: \(P(x) = p^x (1-p)^{1-x}\), x ∈ {0, 1}.
- Categorical: \(P(x = k) = \pi_k\) with \(\sum_k \pi_k = 1\). A k-valued variable has k − 1 free numbers.
- Example: 7 heads in 10 flips: likelihood \(\theta^7 (1-\theta)^3\).

## Gaussian density (used in lessons 05, 06, 07)
- 1D: $$\mathcal{N}(x \mid \mu, \sigma^2) = (2\pi\sigma^2)^{-1/2} \exp\left(-\frac{(x - \mu)^2}{2\sigma^2}\right)$$
- Spherical in \(\mathbb{R}^d\): \((2\pi\sigma^2)^{-d/2} \exp\left(-\lVert \bar{x} - \bar{\mu} \rVert^2 / (2\sigma^2)\right)\).
- If \(\varepsilon \sim \mathcal{N}(0, 1)\), then \(\mu + \sigma \varepsilon \sim \mathcal{N}(\mu, \sigma^2)\).
- Example: \(\mathcal{N}(2 \mid 0, 4) = e^{-0.5} / \sqrt{8\pi} \approx 0.121\).

## Vectors: dot product, norm, squared distance, mean (used in lessons 01, 04, 05, 06)
- \(\bar{x} \cdot \bar{z} = \sum_j x_j z_j\). \(\lVert \bar{x} \rVert^2 = \bar{x} \cdot \bar{x}\).
- \(\lVert \bar{x} - \bar{z} \rVert^2 = \sum_j (x_j - z_j)^2 = \lVert \bar{x} \rVert^2 - 2 \bar{x} \cdot \bar{z} + \lVert \bar{z} \rVert^2\). Compare squared distances; no square root needed.
- Mean of n points = coordinate-wise average. It minimises the sum of squared distances.
- \((a + b)^2 = a^2 + 2ab + b^2\), used to fold kernels into \((1 + \bar{x} \cdot \bar{z})^2\).
- Example: x̄ = (1, 2), z̄ = (3, −1): \(\bar{x} \cdot \bar{z} = 1\), \(\lVert \bar{x} - \bar{z} \rVert^2 = 13\), mean = (2, 0.5).

## Geometric series and linear equations (used in lesson 09)
- \(\sum_{t=0}^{\infty} \gamma^t = \frac{1}{1 - \gamma}\) for 0 < γ < 1. Tail from step m: \(\sum_{t \ge m} c \gamma^t = \frac{c \gamma^m}{1 - \gamma}\).
- V = a + bV (self-loop) gives \(V = a / (1 - b)\).
- Multiplying an inequality by a positive number keeps its direction.
- Example: γ = 0.5: 1 + 0.5 + 0.25 + ... = 2.

## Convexity and Jensen (used in lessons 04, 05, 07)
- ln is concave, so \(\mathbb{E}[\ln X] \le \ln \mathbb{E}[X]\). Equal only if X is constant.
- \(\mathrm{KL}(q \,\lVert\, p) = \sum_{z} q(z) \ln(q(z)/p(z)) \ge 0\), where \(z\) runs over the outcomes, because \(-\mathrm{KL} = \mathbb{E}_q[\ln(p/q)] \le \ln \sum_{z} p(z) = \ln 1 = 0\).
- Non-convex objectives (k-means J, GMM likelihood) can have many local optima.
- Example: X ∈ {1, 4} each with prob ½: \(\mathbb{E}[\ln X] = 0.693 \le \ln 2.5 = 0.916\).

## Counting settings (used in lessons 03, 08)
- Joint settings of several variables = product of their numbers of values.
- Example: parents with 3 and 2 values give 6 parent settings. m words × 2 labels = 2m stumps.

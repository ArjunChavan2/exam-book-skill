## Probability rules

**Conditional:** \(P(A \mid B) = \dfrac{P(A, B)}{P(B)}\)

**Product / chain rule:** \(P(A, B) = P(A \mid B)\,P(B)\), and in general \(P(X_1, \dots, X_n) = \prod_{i} P(X_i \mid X_1, \dots, X_{i-1})\)

**Sum out (marginalize):** \(P(A) = \sum_{b} P(A, B = b) = \sum_{b} P(A \mid b)\,P(b)\)
Here \(b\) is a loop variable over every value of \(B\); no single value is fixed.

**Bayes:**
$$P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)} = \frac{P(B \mid A)\,P(A)}{\sum_{a'} P(B \mid a')\,P(a')}$$
Use the first form when \(P(B)\) is given; use the second when you must build \(P(B)\) by summing out \(A\).
posterior = likelihood × prior / (sum of likelihood × prior over all options).
\(A\) in the numerator is the one value you're asking about; \(a'\) loops over every value of \(A\), so the denominator equals \(P(B)\).
Shortcut: compute \(P(B \mid a)\,P(a)\) for every \(a\), then divide each by their sum.

**Complement / normalize:** \(P(\neg A \mid B) = 1 - P(A \mid B)\); \(\sum_{a} P(a \mid B) = 1\) (it's the conditional that sums to 1, not the likelihood)

**Independence:** \(A \perp B \iff P(A, B) = P(A)\,P(B) \iff P(A \mid B) = P(A)\)

**Conditional independence:** \(A \perp B \mid C \iff P(A, B \mid C) = P(A \mid C)\,P(B \mid C) \iff P(A \mid B, C) = P(A \mid C)\)

Neither one implies the other: independent causes become dependent once you observe a common effect (explaining away).

## Gaussian

**Density:** \(\mathcal{N}(x; \mu, \sigma^2) = \mathcal{N}(x \mid \mu, \sigma^2) = \dfrac{1}{\sqrt{2\pi\sigma^2}} \exp\left(-\dfrac{(x-\mu)^2}{2\sigma^2}\right)\) (also appendix 4, \(d = 1\)). The second parameter is the **variance**, so \(\mathcal{N}(x; 2, 4)\) has \(\sigma = 2\). It is a height, not a probability.

**E-step = Bayes** (formula: appendix 10): prior \(\gamma_j\) × likelihood \(\mathcal{N}\), divided by the sum over clusters. Equal variances: the \(\frac{1}{\sqrt{2\pi\sigma^2}}\) cancels, keep only the exp terms.

**Two-cluster ratio** (\(w_j = \gamma_j \mathcal{N}(x; \mu_j, \sigma_j^2)\), \(d_j = \lVert x - \mu_j \rVert\), dimension \(d\)): \(\dfrac{w_2}{w_1} = \dfrac{\gamma_2}{\gamma_1} \left(\dfrac{\sigma_1^2}{\sigma_2^2}\right)^{d/2} \exp\left(\dfrac{d_1^2}{2\sigma_1^2} - \dfrac{d_2^2}{2\sigma_2^2}\right)\), then \(p(1 \mid x) = \dfrac{1}{1 + w_2/w_1}\). Equal \(\sigma\): the middle factor is 1.

## BIC #param (formula: appendix 5; log = ln, larger BIC wins)

**Spherical GMM,** \(k\) clusters in \(d\) dims: \((k-1)\) weights \(+\ kd\) means \(+\ k\) variances (own \(\sigma_j^2\)); shared \(\sigma^2\): \((k-1) + kd + 1\).

**Bayes net:** for each node, (how many values it can take − 1, e.g. binary: 1) × (number of parent value combos), then add up the nodes. Binary: a node with \(m\) parents costs \(2^m\). E.g. \(A \to C \leftarrow B\): \(1 + 1 + 4 = 6\).

## VAE (none of this is in the appendix; log = ln)

**Reconstruction:** \(\sum_{z} q(z) \ln p(x \mid z)\) (continuous: \(\int q(z \mid x) \ln p(x \mid z)\,dz\)), where \(z\) runs over the codes. Closer to 0 is better.

**KL:** \(\mathrm{KL}(q \parallel p) = \sum_{z} q(z) \ln \dfrac{q(z)}{p(z)} \ge 0\); \(= 0\) iff \(q = p\); not symmetric. Penalty for straying from the prior \(p(z)\).

**ELBO** \(=\) reconstruction \(- \beta\,\mathrm{KL}(q(z \mid x) \parallel p(z))\). Maximize. \(\mathrm{ELBO} \le \ln p(x)\), gap \(= \mathrm{KL}(q(z) \parallel p(z \mid x))\).

## RL: Q and V (\(V^\pi\), \(Q^\pi\) Bellman: appendix 6, 7)

**Q-value iteration:** \(Q_{k+1}(s,a) = R(s,a) + \gamma \sum_{s'} \Pr(s' \mid s,a) \max_{a'} Q_k(s',a')\) \(=\) reward now \(+\ \gamma\,\mathbb{E}[V_k(s')]\). Max goes inside the sum.

**Links:** \(V_k(s) = \max_a Q_k(s,a)\), \(\pi^*(s) = \operatorname{argmax}_a Q^*(s,a)\), \(V^\pi(s) = Q^\pi(s, \pi(s))\).

**Stochastic \(\pi\):** \(V^\pi(s) = \sum_a \pi(a \mid s)\left[R(s,a) + \gamma \sum_{s'} \Pr(s' \mid s,a)\, V^\pi(s')\right]\).

**Geometric sum:** \(\sum_{t=0}^{\infty} c\gamma^t = \dfrac{c}{1-\gamma}\); reward \(c\) from step \(m\) on: \(\dfrac{c\gamma^m}{1-\gamma}\).

## Kernels / SVM (midterm problem)

**Valid** \(K(\bar{x},\bar{z}) = \phi(\bar{x}) \cdot \phi(\bar{z})\) iff symmetric and every Gram matrix is PSD. Closed under \(aK\) (\(a \ge 0\)), \(K_a + K_b\), \(K_a K_b\), \(f(\bar{x})K f(\bar{z})\). Not: \(-K\), \(K_a - K_b\), asymmetric.
\((\bar{x} \cdot \bar{z})^2\) in \(\mathbb{R}^2\): \(\phi = [x_1^2, x_2^2, \sqrt{2}x_1x_2]\). \((1 + \bar{x} \cdot \bar{z})^2\): \(\phi = [1, \sqrt{2}x_1, \sqrt{2}x_2, x_1^2, x_2^2, \sqrt{2}x_1x_2]\). RBF: infinite \(\phi\), \(K(\bar{x},\bar{x}) = 1\).
**Perceptron:** mistake if \(y\,\bar{\theta} \cdot \bar{x} \le 0\), then \(\bar{\theta} \mathrel{+}= y\bar{x}\); converges iff separable.
**SVM:** \(\frac{1}{2}\lVert \bar{\theta} \rVert^2 + C \sum_i \max(0, 1 - y^{(i)}\bar{\theta} \cdot \bar{x}^{(i)})\). Big \(C\), big \(\gamma\), high degree: wiggly, narrow margin, overfits.

## Trees / forests

\(H(Y) = -\sum_y P(y)\log_2 P(y)\): mix before splitting. \(H(Y \mid X) = \sum_x P(x)\, H(Y \mid X{=}x)\): entropy inside each branch, weighted by branch size (appendix 2). \(\mathrm{IG} = H(Y) - H(Y \mid X)\); max IG = min \(H(Y \mid X)\). \(H(\frac{1}{2}) = 1\), \(H(\frac{1}{3}) = 0.918\), \(H(\frac{1}{4}) = 0.811\), \(H(\frac{1}{5}) = 0.722\), \(H(\frac{2}{5}) = 0.971\); \(H(p) = H(1-p)\).
**Bagging:** \(B\) bootstrap sets (\(n\) draws with replacement), \(\hat{y} = \operatorname{sign}\sum_{b=1}^{B} f_b(x)\) (vote) or \(\frac{1}{B}\sum_{b} f_b(x)\) (regression); cuts variance, not bias. Left out of one sample w.p. \((1-\frac{1}{n})^n \approx 0.37\). **Random forest:** bagging + best split among \(k < d\) random features per node.

## AdaBoost shortcuts / GBRT

\(e^{\alpha} = \sqrt{\frac{1-\epsilon}{\epsilon}}\). After normalizing, wrong total \(= \frac{1}{2}\): new \(w = \frac{w}{2\epsilon}\) if wrong, \(\frac{w}{2(1-\epsilon)}\) if right. #stumps \(= 2 \times\) dictionary size. Predict \(\operatorname{sign}\sum_m \alpha_m h_m\).
**GBRT:** \(h^{(0)} = \bar{y}\); residual \(r^{(i)} = y^{(i)} - \hat{y}^{(i)}\); leaf = mean residual; \(\hat{y} \leftarrow \hat{y} + \eta\,h\).

## k-means

Assign \(c_i = \operatorname{argmin}_j \lVert \bar{x}^{(i)} - \bar{\mu}^{(j)} \rVert^2\) (ties: smaller \(j\)); \(\bar{\mu}^{(j)}\) = mean of its points. \(J\) never rises; local min only (restart, keep lowest \(J\)). k-means++: far points likelier as next init. Pick \(k\) by the elbow, not min \(J\).

## MLE

Bernoulli \(p = \frac{\#1}{n}\); Binomial\((N,p)\): \(p = \frac{\sum_i x^{(i)}}{Nn}\); Categorical \(\pi_k = \frac{n_k}{n}\); Geometric (\(x \ge 1\)): \(\theta = \frac{n}{\sum_i x^{(i)}}\); Poisson \(\lambda = \bar{x}\); Gaussian \(\mu = \bar{x}\), \(\sigma^2 = \frac{1}{n}\sum_i (x^{(i)} - \mu)^2\).
\(a\ln\theta + b\ln(1-\theta)\) peaks at \(\theta = \frac{a}{a+b}\). **Complete-data mixture:** \(\gamma_j = \frac{n_j}{n}\), \(\mu_j\) = cluster mean (EM M-step with \(p = 0/1\)).

## VAE extras / diffusion

Reparameterize \(z = \mu + \sigma \odot \varepsilon\), \(\varepsilon \sim \mathcal{N}(0, I)\). Generate: \(z \sim \mathcal{N}(0, I)\), decode. Forward: \(x_t = \sqrt{1-\beta_t}\,x_{t-1} + \sqrt{\beta_t}\,\varepsilon\); reverse learns \(p(x_{t-1} \mid x_t)\) by MSE.

## Bayes nets

**Joint** = multiply one table entry per node: \(P(\text{node} \mid \text{its parents})\). E.g. \(A \to C \leftarrow B\): \(P(a,b,c) = P(a)\,P(b)\,P(c \mid a,b)\).
**Learn a table entry** = count: \(P(c \mid a,b) = \dfrac{\#(c, a, b)}{\#(a, b)}\) (rows with those parent values that also have that \(c\), over rows with those parent values).
**Is \(A \perp B \mid\) given?** Check every path between \(A\) and \(B\). A path is blocked by a middle node \(M\) if: chain \(\to M \to\) or fork \(\leftarrow M \to\) with \(M\) **given**; or collider \(\to M \leftarrow\) with \(M\) and all its descendants **not given**. All paths blocked = independent.

## Bandits / Q-learning

ε-greedy: \(P(\text{best}) = 1 - \varepsilon + \frac{\varepsilon}{k}\). Regret \(L_T = \mathbb{E}\left[\sum_{t=1}^{T} (\mu^* - \mu(a_t))\right]\). UCB: \(\operatorname{argmax}_a\, Q_t(a) + c\sqrt{\frac{\ln t}{N_t(a)}}\) (\(N_t = 0\): pull first).
**Q-learning:** \(Q(s,a) \leftarrow Q(s,a) + \alpha\left(r + \gamma \max_{a'} Q(s',a') - Q(s,a)\right)\); needs no Pr.

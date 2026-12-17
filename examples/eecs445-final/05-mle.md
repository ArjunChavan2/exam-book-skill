# Lesson 05: Maximum likelihood estimation by hand

## Idea
MLE picks the parameter that makes the data you saw most probable. The data are i.i.d., so the likelihood is a product. The log turns the product into a sum, and the sum is easy to differentiate. Almost every answer comes out as a count or an average: the fraction of heads, the mean of the data, items divided by total days.

## Recipe
1. Likelihood: \(p(S_n; \theta) = \prod_i p(x^{(i)}; \theta)\). Write the pmf or pdf in once per point.
2. Log-likelihood (natural log, ln): \(l(\theta) = \sum_i \ln p(x^{(i)}; \theta)\). Split each log into pieces: \(\ln(a^b c) = b \ln a + \ln c\).
3. Pull out sums: write the answer in terms of n, \(\sum_i x^{(i)}\), \(\sum_i (x^{(i)})^2\). Drop terms with no θ only if you are told to (Sample Final 6.1 keeps the whole thing).
4. Take \(\frac{dl}{d\theta}\), set it to 0, solve for θ.
5. Check it is a max: \(\frac{d^2 l}{d\theta^2} < 0\) (or argue that l → −∞ at the ends of the range). Skip this unless asked.
6. Complete-data mixture (labels z(i) given): split the data by label. \(\pi_k = \frac{n_k}{n}\). Fit each component's θ_k on its own points only, using the formula from step 4.
7. Coin with a "prior" (augmented dataset): this is still plain MLE. Compute the target \(\theta' = \alpha\beta + (1-\alpha)\,\theta_{\text{MLE}}\). The augmented MLE is (heads)/N, so heads = \(N\theta'\).

## Formulas for the sheet
None of these are in the appendix (it only gives the spherical Gaussian pdf and log rules). In every sum, \(i\) runs over the n data points \(x^{(1)}, \dots, x^{(n)}\).
| Model | pmf / pdf | MLE |
|---|---|---|
| Bernoulli | \(p^x (1-p)^{1-x}\) | \(p = \frac{\#1\text{s}}{n}\) |
| Binomial(N, p) | \(\binom{N}{x} p^x (1-p)^{N-x}\) | \(p = \frac{\sum_{i=1}^{n} x^{(i)}}{N n}\) |
| Categorical | \(\prod_k \pi_k^{[x=k]}\) | \(\pi_k = \frac{n_k}{n}\) |
| Geometric, x ≥ 1 | \((1-\theta)^{x-1} \theta\) | \(\theta = \frac{n}{\sum_{i=1}^{n} x^{(i)}}\) |
| Poisson | \(\frac{\lambda^x e^{-\lambda}}{x!}\) | \(\lambda = \frac{\sum_{i=1}^{n} x^{(i)}}{n}\) |
| Gaussian | \(\mathcal{N}(x \mid \mu, \sigma^2)\) | \(\mu = \frac{\sum_{i=1}^{n} x^{(i)}}{n}\), \(\sigma^2 = \frac{\sum_{i=1}^{n} (x^{(i)}-\mu)^2}{n}\) |
| Spherical Gaussian in R^d | appendix | \(\mu = \frac{\sum_{i=1}^{n} x^{(i)}}{n}\), \(\sigma^2 = \frac{\sum_{i=1}^{n} \lVert x^{(i)} - \mu \rVert^2}{n d}\) |
| Multivariate Gaussian | | μ = mean, \(\Sigma = \frac{1}{n} \sum_i (x^{(i)}-\mu)(x^{(i)}-\mu)^\top\) |

Useful derivative:
$$\frac{d}{d\theta}\left[a \ln \theta + b \ln(1-\theta)\right] = \frac{a}{\theta} - \frac{b}{1-\theta} = 0 \;\Rightarrow\; \theta = \frac{a}{a+b}$$
Categorical needs a Lagrange multiplier for \(\sum_k \pi_k = 1\). Just quote \(\pi_k = \frac{n_k}{n}\).

## Worked example
A part has x defects, x ∈ {0, 1, 2, ...}, with \(\Pr(x; \theta) = (x+1)\, \theta^2 (1-\theta)^x\), 0 < θ < 1.

**(a) Log-likelihood.** Likelihood is \(\prod_i (x^{(i)}+1)\, \theta^2 (1-\theta)^{x^{(i)}}\). Take ln:
$$l(\theta) = \sum_i \ln(x^{(i)}+1) + 2n \ln \theta + \Big(\sum_i x^{(i)}\Big) \ln(1-\theta)$$

**(b) MLE.**
$$\frac{dl}{d\theta} = \frac{2n}{\theta} - \frac{\sum_{i=1}^{n} x^{(i)}}{1-\theta} = 0 \;\Rightarrow\; 2n(1-\theta) = \theta \sum_{i=1}^{n} x^{(i)} \;\Rightarrow\; \theta_{\text{MLE}} = \frac{2n}{2n + \sum_{i=1}^{n} x^{(i)}}$$

**(c) Is it a max?**
$$\frac{d^2 l}{d\theta^2} = -\frac{2n}{\theta^2} - \frac{\sum_{i=1}^{n} x^{(i)}}{(1-\theta)^2} < 0$$
for every θ. The log-likelihood is concave, so the critical point is the max.

**(d) Complete-data mixture.** Parts come from factory A or B (categorical with π_A, π_B). Each factory has its own θ.

| i | x(i) | z(i) |
|---|---|---|
| 1 | 0 | A |
| 2 | 2 | B |
| 3 | 1 | A |
| 4 | 6 | B |
| 5 | 3 | A |

Split by label, then use (b) on each group: the sum now runs only over the points i with z(i) = k.

| Factory | n_k | \(\sum_{i:\,z^{(i)}=k} x^{(i)}\) | \(\theta_k = \frac{2n_k}{2n_k+\sum_{i:\,z^{(i)}=k} x^{(i)}}\) | \(\pi_k = \frac{n_k}{n}\) |
|---|---|---|---|---|
| A | 3 | 0+1+3 = 4 | 6/10 = 3/5 | 3/5 |
| B | 2 | 2+6 = 8 | 4/12 = 1/3 | 2/5 |

Check (c) numerically: d²l at θ_A = 3/5 is −125/3 < 0. At θ_B = 1/3 it is −54 < 0.

**(e) Coin with a prior.** 30 heads in 50 flips. Prior belief: heads with prob β = 1/5, weight α = 1/4. Augmented set size N = 200. How many heads?
θ_MLE = 30/50 = 3/5. Target \(\theta' = \frac{1}{4}\cdot\frac{1}{5} + \frac{3}{4}\cdot\frac{3}{5} = \frac{1}{20} + \frac{9}{20} = \frac{1}{2}\).
The MLE on the augmented set is heads/200 = 1/2, so **100 heads**.

## Traps (true/false)
1. The MLE for a Gaussian variance divides by n − 1. **False.** MLE divides by n. n − 1 is the unbiased estimator, not the MLE.
2. For a spherical Gaussian in R^d, \(\sigma^2_{\text{MLE}} = \frac{\sum_{i=1}^{n} \lVert x^{(i)} - \mu \rVert^2}{n}\). **False.** Divide by n·d: one σ² is shared by all d coordinates.
3. Maximizing \(\ln p(S_n; \theta)\) gives the same θ as maximizing \(p(S_n; \theta)\). **True.** ln is strictly increasing.
4. With fully labeled mixture data, the MLE of each component can be found using only that component's points. **True.** The log-likelihood splits into separate sums per label.
5. The MLE of the geometric parameter θ (x ≥ 1) is the sample mean. **False.** It is \(\frac{n}{\sum_{i=1}^{n} x^{(i)}}\), one over the mean.
6. The i.i.d. assumption is what lets us write the likelihood as a product of per-point terms. **True.** Independence gives the product; identical distribution gives the same θ in each term.

Note on scope: MAP and full Bayesian estimates are not taught in Lecture 20 and do not appear on the Sample Final. The "prior" coin question is plain MLE on an augmented dataset.

## Your turn
Data x(i) > 0 are i.i.d. with pdf \(p(x; \theta) = \frac{x}{\theta} \exp\left(-\frac{x^2}{2\theta}\right)\), θ > 0.
(a) Write the log-likelihood l(Sn; θ). Simplify.
(b) Find θ_MLE in terms of n and the data.
(c) Show it is a max.
(d) Compute θ_MLE for Sn = {1, 2, 3}.
(e) Separate question: data {1, 2, 3, 6} from N(μ, σ²). Give μ_MLE and σ²_MLE.
(f) A coin gives 12 heads in 40 flips. Prior belief β = 1/2, weight α = 1/3. How many heads must an augmented set of size N = 600 have so its MLE equals \(\alpha\beta + (1-\alpha)\,\theta_{\text{MLE}}\)?

Send me your answer and I will check it.

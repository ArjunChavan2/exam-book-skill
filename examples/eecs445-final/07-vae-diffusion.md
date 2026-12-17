# Lesson 07: Autoencoders, VAEs and diffusion

## Idea
An autoencoder squeezes x through a small latent z and rebuilds it. It learns a compression, not a distribution, so you cannot sample new data from it.
A VAE makes both halves probabilistic. The encoder \(f(x; \theta)\) outputs μ, σ of \(q(z \mid x, \theta)\). The decoder \(g(z, \phi)\) outputs \(p(x \mid z, \phi)\). We push q toward the prior \(p(z) = \mathcal{N}(0, I)\), so we can later sample \(z \sim \mathcal{N}(0, I)\) and decode it.
A diffusion model adds a little Gaussian noise many times until \(x_T\) is pure noise. Then it learns to undo one step at a time.

## Recipe
For "what does this term do / what if we change it" questions:
1. Write the objective: \(\mathrm{ELBO}(\phi, \theta) = \int q(z \mid x, \theta) \log p(x \mid z, \phi)\, dz - \beta \cdot \mathrm{KL}(q(z \mid x, \theta) \parallel p(z))\). We **maximize** it. β = 1 is the plain VAE.
2. Name the terms. Term 1 = average reconstruction accuracy: the decoder should give back the input. Term 2 = regularizer: the encoder's q should stay close to the prior.
3. Say who each term trains. Term 1 trains the decoder (φ) and the encoder (θ). Term 2 trains only the encoder (θ).
4. Push one term to an extreme:
   - Drop KL (β = 0): it acts like a plain autoencoder. Latent codes go anywhere. A \(z \sim \mathcal{N}(0, I)\) decodes to junk, so you cannot generate.
   - Huge β: \(q \approx p(z)\) for every x. z carries no information about x. Reconstructions go blurry or average.
5. Bound facts: \(\mathrm{ELBO} \le \log p(x)\) always. The gap is \(\mathrm{KL}(q(z) \parallel p(z \mid x)) \ge 0\). It is zero only when q is the true posterior.
6. Proof questions ("show KL ≥ 0", "show log p(x) ≥ ELBO"): flip the log ratio, apply Jensen (log of an average ≥ average of logs), then use \(\sum_{z} q(z) = 1\) (\(z\) runs over the latent values) so log 1 = 0.

For the small numeric piece (discrete z):
7. Reconstruction = \(\sum_z q(z) \log p(x \mid z)\). KL = \(\sum_z q(z) \log\frac{q(z)}{p(z)}\). ELBO = rec − KL.
8. Check: \(\log p(x) = \log \sum_z p(z)\, p(x \mid z)\) must be ≥ ELBO.

## Formulas for the sheet
None of these are in the Sample Final appendix. Copy them.
- \(\mathrm{ELBO} = \int q(z \mid x, \theta) \log p(x \mid z, \phi)\, dz - \beta\, \mathrm{KL}(q(z \mid x, \theta) \parallel p(z))\); maximize; \(\mathrm{ELBO} \le \log p(x)\)
- One-sample (Monte Carlo) estimate: \(\mathrm{ELBO} \approx \log p(x \mid z^*, \phi) - \beta\, \mathrm{KL}\), with \(z^* \sim q\)
- \(\mathrm{KL}(q \parallel p) = \sum_{z} q(z) \log(q(z)/p(z)) \ge 0\); = 0 iff q = p; not symmetric
- \(\log p(x) - \mathrm{ELBO} = \mathrm{KL}(q(z) \parallel p(z \mid x))\)
- Reparameterization: \(z = \mu + \sigma \odot \varepsilon\), \(\varepsilon \sim \mathcal{N}(0, I)\) (randomness moved into ε so gradients reach μ, σ)
- Generate: \(z \sim \mathcal{N}(0, I)\), then \(x \sim p(x \mid z, \phi)\) (decoder only)
- Forward diffusion: \(x_t = \sqrt{1 - \beta_t}\, x_{t-1} + \sqrt{\beta_t}\, \varepsilon\), \(\varepsilon \sim \mathcal{N}(0, I)\); as \(T \to \infty\), \(x_T \sim \mathcal{N}(0, I)\)
- Reverse: start \(x_T \sim \mathcal{N}(0, I)\); learn \(p(x_{t-1} \mid x_t) = \mathcal{N}(\mu_\theta(x_t, t), \sigma_t^2 I)\); train by MSE (predict mean or noise)

## Worked example
One image x. Latent z ∈ {1, 2, 3}. Natural log.

| z | prior p(z) | decoder \(p(x \mid z)\) | encoder q(z) |
|---|---|---|---|
| 1 | 0.5 | 0.2 | 0.25 |
| 2 | 0.3 | 0.6 | 0.50 |
| 3 | 0.2 | 0.1 | 0.25 |

(a) Reconstruction = 0.25 ln 0.2 + 0.5 ln 0.6 + 0.25 ln 0.1 = −0.4024 − 0.2554 − 0.5756 = **−1.2334**.
(b) KL = 0.25 ln(0.25/0.5) + 0.5 ln(0.5/0.3) + 0.25 ln(0.25/0.2) = −0.1733 + 0.2554 + 0.0558 = **0.1379**. One term is negative; the sum is not.
(c) ELBO = −1.2334 − 0.1379 = **−1.3713**.
(d) p(x) = 0.5·0.2 + 0.3·0.6 + 0.2·0.1 = 0.30. ln 0.30 = −1.2040 ≥ −1.3713. Gap = 0.1674.
(e) True posterior \(p(z \mid x) = \frac{p(z)\, p(x \mid z)}{p(x)}\) = (0.333, 0.600, 0.067). With q set to it: rec = −0.9965, KL = 0.2075, ELBO = −1.2040 = ln p(x). Gap is 0.
(f) If q = prior: KL = 0, but rec = −1.4185. Lower KL, worse reconstruction. That is the trade-off.
(g) Reparameterization: encoder gives μ = 1, σ = 0.5. Draw ε = 0.4. Then z* = 1 + 0.5·0.4 = **1.2**.
(h) One forward diffusion step: \(x_{t-1}\) = 2.0, \(\beta_t\) = 0.36, ε = −0.5. \(x_t\) = 0.8·2.0 + 0.6·(−0.5) = **1.3**. The signal shrinks (×0.8) and noise is added.

## Traps (true/false)
1. The ELBO can be larger than log p(x) for a bad encoder. **False.** \(\mathrm{ELBO} \le \log p(x)\) for every q; the gap is a KL ≥ 0.
2. To generate a new sample from a trained VAE you need the encoder. **False.** Sample \(z \sim \mathcal{N}(0, I)\) and run only the decoder.
3. Removing the KL term makes the VAE behave like a plain autoencoder and breaks sampling. **True.** Nothing forces latent codes to look like \(\mathcal{N}(0, I)\).
4. \(\mathrm{KL}(q \parallel p) = \mathrm{KL}(p \parallel q)\). **False.** KL is not symmetric; it is not a true distance.
5. In the forward diffusion process, the noise added at each step is learned by a neural network. **False.** The schedule \(\beta_t\) is a fixed hyperparameter; only the reverse step is learned.
6. The reparameterization trick lets gradients flow through the sampling of z. **True.** \(z = \mu + \sigma\varepsilon\) makes z a differentiable function of μ, σ.

## Your turn
Latent z ∈ {1, 2}. Prior p(z) = (0.5, 0.5). Decoder \(p(x \mid z)\) = (0.8, 0.2). Encoder q(z) = (0.75, 0.25). Natural log.
(a) Compute the reconstruction term, the KL term and the ELBO.
(b) Compute ln p(x). Is the bound satisfied? What q makes the gap zero?
(c) Encoder outputs μ = −2, σ = 3, and you draw ε = −0.5. What is z*?
(d) One forward diffusion step: \(x_{t-1}\) = 3.0, \(\beta_t\) = 0.64, ε = 1.0. What is \(x_t\)?
(e) A friend sets β = 100 on the KL term. What happens to the reconstructions, and why?

Send me your answer and I will check it.

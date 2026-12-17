# Key 07: Autoencoders, VAEs and diffusion

All numbers checked in Python. Natural log.

(a) Reconstruction = 0.75 ln 0.8 + 0.25 ln 0.2 = −0.1674 − 0.4024 = **−0.5697**.
KL = 0.75 ln(0.75/0.5) + 0.25 ln(0.25/0.5) = 0.3041 − 0.1733 = **0.1308**.
ELBO = −0.5697 − 0.1308 = **−0.7005**.

(b) p(x) = 0.5·0.8 + 0.5·0.2 = 0.5. ln 0.5 = **−0.6931**.
−0.6931 ≥ −0.7005, so the bound holds. Gap = **0.0074**.
The gap is zero when q is the true posterior: \(p(z \mid x)\) = (0.5·0.8, 0.5·0.2)/0.5 = **(0.8, 0.2)**.
Check: rec = −0.5004, KL = 0.1927, ELBO = −0.6931 = ln p(x).

(c) \(z^* = \mu + \sigma\varepsilon\) = −2 + 3·(−0.5) = **−3.5**.

(d) \(x_t = \sqrt{1 - 0.64} \cdot 3.0 + \sqrt{0.64} \cdot 1.0\) = 0.6·3.0 + 0.8·1.0 = **2.6**.

(e) A huge β makes the KL term dominate. The encoder sets \(q(z \mid x) \approx \mathcal{N}(0, I)\) for every x, so z carries almost no information about x. The decoder can only output something close to the average image. Reconstructions become blurry and look alike. (β = 0 is the opposite extreme: sharp reconstructions, but sampling from \(\mathcal{N}(0, I)\) breaks.)

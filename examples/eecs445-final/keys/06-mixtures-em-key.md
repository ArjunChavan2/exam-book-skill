# Key 06: Mixtures and EM (Your turn)

All numbers checked in Python (scratch script em06.py).

## (a) E-step
d = 2, γ_1 = γ_2, so
$$\frac{w_{i2}}{w_{i1}} = \left(\frac{\sigma_1^2}{\sigma_2^2}\right)^{d/2} \exp\left(\frac{d_1^2}{2\sigma_1^2} - \frac{d_2^2}{2\sigma_2^2}\right) = 0.5 \exp\left(\frac{d_1^2}{4} - \frac{d_2^2}{8}\right)$$

| i | d_1² | d_2² | \(w_{i2}/w_{i1}\) | \(p(1 \mid i)\) | \(p(2 \mid i)\) |
|---|---|---|---|---|---|
| 1 | 0 | 16 | 0.5·e^(−2) = 0.0677 | 0.9366 | 0.0634 |
| 2 | 8 | 8 | 0.5·e^(1) = 1.3591 | 0.4239 | 0.5761 |
| 3 | 16 | 0 | 0.5·e^(4) = 27.299 | 0.0353 | 0.9647 |

x2 is equidistant but leans to cluster 2: the wider Gaussian has more density far from its mean.

## (b) M-step
Cluster 1:
- \(\hat{n}_1 = 0.9366 + 0.4239 + 0.0353 = 1.3958\). \(\hat{\gamma}_1 = \frac{1.3958}{3} = 0.4653\).
- \(\sum_i p(1 \mid i) \, x^{(i)} = (0.9891, 0.8478)\). μ̂^(1) = (0.7086, 0.6074).
- Terms \(p(1 \mid i) \lVert x^{(i)} - \hat{\mu}^{(1)} \rVert^2\) = 0.8158, 1.5290, 0.3957. Sum 2.7405.
- \(\hat{\sigma}_1^2 = \frac{2.7405}{2 \cdot 1.3958} = 0.9817\).

Cluster 2:
- \(\hat{n}_2 = 0.0634 + 0.5761 + 0.9647 = 1.6042\). γ̂_2 = 0.5347.
- \(\sum_i p(2 \mid i) \, x^{(i)} = (5.0109, 1.1522)\). μ̂^(2) = (3.1237, 0.7183).
- Terms 0.6510, 1.6739, 1.2385. Sum 3.5634.
- \(\hat{\sigma}_2^2 = \frac{3.5634}{2 \cdot 1.6042} = 1.1107\).

Check: \(\hat{n}_1 + \hat{n}_2 = 3\). Log-likelihood rose from −11.406 to −9.573.

## (c) k-means step
x1 → 1. x3 → 2. x2 ties (8 vs 8), goes to cluster 1.
μ^(1) = mean of (0,0), (2,2) = (1, 1). μ^(2) = (4, 0).
Note the hard step sends x2 to cluster 1, while soft EM leaned it to cluster 2.

## (d) BIC
#param = \((k - 1) + kd + k\). k = 2: 1 + 4 + 2 = 7. k = 3: 2 + 6 + 3 = 11.
$$\mathrm{BIC}(2) = -310 - 3.5 \ln 200 = -328.54$$
$$\mathrm{BIC}(3) = -300 - 5.5 \ln 200 = -329.14$$
Larger BIC wins: **k = 2**.

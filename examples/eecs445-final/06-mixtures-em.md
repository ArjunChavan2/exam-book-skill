# Lesson 06: Mixture models and EM (spherical GMMs)

## Idea
A GMM says: first pick a cluster j with probability γ_j, then draw x from a spherical Gaussian \(\mathcal{N}(\mu^{(j)}, \sigma_j^2 I)\).
If you know every point's cluster (complete data), the MLE is just per-cluster counting and averaging.
If you do not (incomplete data), EM guesses: the E-step gives each point a soft label \(p(j \mid i)\), and the M-step does the complete-data MLE with \(p(j \mid i)\) in place of the 0/1 label.
k-means is the same loop with hard 0/1 labels, equal σ² and equal γ. BIC picks k by trading log-likelihood against parameter count.

## Recipe
Complete data (labels known):
1. n_j = number of points with label j. \(\gamma_j = \frac{n_j}{n}\).
2. \(\mu^{(j)}\) = mean of the points in cluster j.
3. Do not forget the d:
$$\sigma_j^2 = \frac{\sum_{i \in j} \lVert x^{(i)} - \mu^{(j)} \rVert^2}{d \, n_j}$$

One EM iteration (labels unknown):
1. For each point i and cluster j, get \(\lVert x^{(i)} - \mu^{(j)} \rVert^2\).
2. E-step:
$$w_{ij} = \gamma_j \, (2\pi\sigma_j^2)^{-d/2} \exp\left(-\frac{\lVert x^{(i)} - \mu^{(j)} \rVert^2}{2\sigma_j^2}\right), \qquad p(j \mid i) = \frac{w_{ij}}{\sum_t w_{it}}$$
   Each row sums to 1.
   Shortcut for k = 2: \(p(1 \mid i) = \frac{1}{1 + w_{i2}/w_{i1}}\). The 2π cancels. If \(\sigma_1^2 = \sigma_2^2\), the whole \((2\pi\sigma^2)^{-d/2}\) cancels.
3. M-step: \(\hat{n}_j = \sum_i p(j \mid i)\) (a column sum). \(\hat{\gamma}_j = \frac{\hat{n}_j}{n}\).
4. Weighted mean:
$$\hat{\mu}^{(j)} = \frac{\sum_i p(j \mid i) \, x^{(i)}}{\hat{n}_j}$$
5. Use the NEW mean:
$$\hat{\sigma}_j^2 = \frac{\sum_i p(j \mid i) \lVert x^{(i)} - \hat{\mu}^{(j)} \rVert^2}{d \, \hat{n}_j}$$
6. Check: \(\sum_j \hat{n}_j = n\) and \(\sum_j \hat{\gamma}_j = 1\).

k-means as GMM-EM: fix σ_j² = c and γ_j = 1/k. E-step: \(\delta(j \mid i) = 1\) for the nearest mean, else 0. M-step: \(\mu^{(j)}\) = centroid of its points.
BIC: count parameters, plug in, pick the k with the LARGEST BIC.

## Formulas for the sheet
Appendix GIVES: spherical Gaussian pdf, the full EM E-step and M-step (item 10), \(\mathrm{BIC} = l(D;\theta) - \frac{\#\text{param}}{2} \log n\), the k-means objective. Do not copy them.
Copy these:
- Complete data: \(\gamma_j = \frac{n_j}{n}\), \(\mu^{(j)}\) = cluster mean, \(\sigma_j^2 = \frac{\sum_{i \in j} \lVert x^{(i)} - \mu^{(j)} \rVert^2}{d \, n_j}\). Same as appendix M-step with \(p(j \mid i) \in \{0,1\}\).
- k = 2 ratio:
$$\frac{w_{i2}}{w_{i1}} = \frac{\gamma_2}{\gamma_1} \left(\frac{\sigma_1^2}{\sigma_2^2}\right)^{d/2} \exp\left(\frac{d_1^2}{2\sigma_1^2} - \frac{d_2^2}{2\sigma_2^2}\right)$$
- Hard assignment (equal σ², γ → nearest mean):
$$\operatorname{argmax}_h p(h \mid i) = \operatorname{argmin}_h \frac{\lVert x - \mu^{(h)} \rVert^2}{\sigma_h^2} + d \ln \sigma_h^2 - 2 \ln \gamma_h$$
- #param, spherical GMM, own σ_j²: \((k - 1) + kd + k\). Shared σ²: \((k - 1) + kd + 1\).
- log in BIC is natural log (checks out on the lecture's k = 2,3,4 example). Max BIC wins. HW4 used −2× this (minimize); same choice.
- EM never lowers the log-likelihood. Converges to a LOCAL max. Result depends on the start.

## Worked example
Points in R² (d = 2): x1 = (0,0), x2 = (0,2), x3 = (2,1), x4 = (4,1). k = 2.

(a) Complete data, labels z = (1, 1, 2, 2).
n_1 = n_2 = 2, so γ_1 = γ_2 = 1/2. μ^(1) = (0,1), μ^(2) = (3,1).
\(\sigma_1^2 = \frac{1 + 1}{2 \cdot 2} = 0.5\). \(\sigma_2^2 = \frac{1 + 1}{2 \cdot 2} = 0.5\).

(b) Labels unknown. Start: γ = (0.5, 0.5), μ^(1) = (0,1), μ^(2) = (4,1), σ_1² = σ_2² = 4.
Equal γ and σ², so \(\frac{w_{i2}}{w_{i1}} = \exp\left(\frac{d_1^2 - d_2^2}{8}\right)\).

| i | d_1² | d_2² | \(w_{i2}/w_{i1}\) | \(p(1 \mid i)\) | \(p(2 \mid i)\) |
|---|---|---|---|---|---|
| 1 | 1 | 17 | e^(−2) = 0.1353 | 0.8808 | 0.1192 |
| 2 | 1 | 17 | e^(−2) = 0.1353 | 0.8808 | 0.1192 |
| 3 | 4 | 4 | 1 | 0.5 | 0.5 |
| 4 | 16 | 0 | e^2 = 7.389 | 0.1192 | 0.8808 |

M-step:
- \(\hat{n}_1 = 0.8808 + 0.8808 + 0.5 + 0.1192 = 2.3808\). n̂_2 = 1.6192. γ̂ = (0.5952, 0.4048).
- \(\sum_i p(1 \mid i) \, x^{(i)} = (1.4768, 2.3808)\), so μ̂^(1) = (0.6203, 1). \(\sum_i p(2 \mid i) \, x^{(i)} = (4.5232, 1.6192)\), so μ̂^(2) = (2.7935, 1).
- σ̂_1²: terms \(p(1 \mid i) \lVert x^{(i)} - \hat{\mu}^{(1)} \rVert^2\) = 1.2197, 1.2197, 0.9518, 1.3616. Sum 4.7528. Divide by 2·2.3808: σ̂_1² = 0.9981.
- σ̂_2²: terms 1.0494, 1.0494, 0.3148, 1.2822. Sum 3.6958. Divide by 2·1.6192: σ̂_2² = 1.1412.
Check: log-likelihood rose from −15.345 to −12.082.

(c) k-means step instead, same start means. x3 is tied; break ties by smallest index, so x3 → 1.
Cluster 1 = {x1, x2, x3}, μ^(1) = (2/3, 1). Cluster 2 = {x4}, μ^(2) = (4, 1).

(d) BIC, n = 100, d = 2. k = 2: #param = 1 + 4 + 2 = 7, l = −250. k = 3: #param = 2 + 6 + 3 = 11, l = −240.
\(\mathrm{BIC}(2) = -250 - 3.5 \ln 100 = -266.12\). \(\mathrm{BIC}(3) = -240 - 5.5 \ln 100 = -265.33\). Larger wins: k = 3.

## Traps (true/false)
1. EM for GMMs always finds the global maximum of the likelihood. **False.** Only a local max; it depends on the start.
2. One EM iteration never lowers the log-likelihood. **True.** Like k-means, it is coordinate ascent.
3. With equal γ_j, a point equidistant from both means gets \(p(1 \mid i) = 0.5\). **False.** Only if \(\sigma_1^2 = \sigma_2^2\); the \((\sigma^2)^{-d/2}\) factor differs otherwise.
4. In R^d, σ̂_j² is the weighted squared distance sum divided by n̂_j. **False.** Divide by d·n̂_j.
5. k-means is GMM-EM with hard assignments, fixed equal σ², and γ_j = 1/k. **True.** Then \(\operatorname{argmax}_h p(h \mid i)\) is the nearest mean.
6. Adding a cluster always raises the BIC. **False.** l goes up, but the penalty \(\frac{\#\text{param}}{2} \log n\) grows too.

## Your turn
Points in R²: x1 = (0,0), x2 = (2,2), x3 = (4,0). k = 2.
Start: γ = (0.5, 0.5), μ^(1) = (0,0), μ^(2) = (4,0), σ_1² = 2, σ_2² = 4.
(a) E-step: find \(p(1 \mid i)\) and \(p(2 \mid i)\) for all three points. (Hint: x2 is equidistant from both means.)
(b) M-step: find n̂_j, γ̂_j, μ̂^(j), σ̂_j² for j = 1, 2. Round to 4 decimals.
(c) Do one k-means step from the same means instead (ties go to the smaller index). Give the new means.
(d) n = 200 points. l = −310 for k = 2 and −300 for k = 3 (own σ_j² per cluster). Which k does BIC pick?
Send me your answer and I will check it.

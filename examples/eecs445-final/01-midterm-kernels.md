# Lesson 01: Kernels & Decision Boundaries (the modified midterm problem)

## Idea
A kernel is a dot product in a feature space: \(K(\bar{x}, \bar{z}) = \phi(\bar{x}) \cdot \phi(\bar{z})\). Going φ -> K means multiply two feature vectors and fold the sum back into a power of \(\bar{x} \cdot \bar{z}\). Going K -> φ means find the vector whose dot product gives K back. The perceptron converges if and only if the data are linearly separable. So if a separator in feature space only uses linear features, the data are already separable in the original space.

This exact section is Midterm Q3. The Sample Final section 2 is that same question with new numbers. Expect the same three parts again, with numbers changed.

## Recipe
**Part 1: Does the perceptron converge in the original space?**
1. Write \(\bar{\theta}^* \cdot \phi(\bar{x})\) term by term.
2. Look at the weights on the nonlinear features (x1x2, x3², ...). If they are all 0, collect the x terms: you get \(\bar{\theta} \cdot \bar{x}\) for some θ̄.
3. Answer "Yes": that θ̄ separates the data in the original space, and the perceptron converges on separable data. Give θ̄ explicitly.
4. If a nonlinear feature has a nonzero weight, you cannot conclude it is separable.

**Part 2: Scaled kernel \(K_1 = a K\) (a ≥ 0) -> feature map**
1. Answer \(\phi_1(\bar{x}) = \sqrt{a} \cdot \phi(\bar{x})\).
2. Check it in one line: \(\phi_1(\bar{x}) \cdot \phi_1(\bar{z}) = a\, \phi(\bar{x}) \cdot \phi(\bar{z}) = a K(\bar{x}, \bar{z})\).
3. If \(a = 2c^2\) then \(\sqrt{a} = \sqrt{2}\, c\). This works because c ≥ 0. Do not write |c| or ±.

**Part 3: Feature map -> kernel**
1. Multiply entry by entry: \(K = \sum_j \phi_j(\bar{x})\, \phi_j(\bar{z})\).
2. Factor out the common constant (e.g. 9 from 3·3).
3. Match the bracket to a binomial: \((x_1 z_1 + x_2 z_2)^p\) or \((1 + \bar{x} \cdot \bar{z})^p\).
4. You must write the final form, e.g. \(4(\bar{x} \cdot \bar{z})^3\). The sample final says no full credit for the expanded sum.

## Formulas for the sheet
(None of these are in the exam appendix. The appendix only has log, entropy, k-means, Gaussian, BIC, MDP, AdaBoost and EM.)
- \(K(\bar{x},\bar{z}) = \phi(\bar{x}) \cdot \phi(\bar{z})\). Valid iff symmetric and every Gram matrix \(G_{ij} = K(\bar{x}^{(i)}, \bar{x}^{(j)})\) is PSD.
- Closure rules: \(aK\) (a ≥ 0) -> \(\sqrt{a}\,\phi\). \(K_a + K_b\) -> stack \([\phi_a; \phi_b]\). \(K_a K_b\) -> all products \(\phi_{a,i}\, \phi_{b,j}\). \(f(\bar{x}) K(\bar{x},\bar{z}) f(\bar{z})\) -> \(f(\bar{x})\, \phi(\bar{x})\).
- Invalid: −K, K_a − K_b (can fail), asymmetric K like \(\frac{\bar{u} \cdot \bar{v}}{\lVert \bar{v} \rVert^2}\).
- \((\bar{x} \cdot \bar{z})^2\) in R²: \(\phi = [x_1^2, x_2^2, \sqrt{2}\, x_1 x_2]\). \((\bar{x} \cdot \bar{z})^3\): \(\phi = [x_1^3, x_2^3, \sqrt{3}\, x_1^2 x_2, \sqrt{3}\, x_1 x_2^2]\).
- \((1 + \bar{x} \cdot \bar{z})^2\) in R²: \(\phi = [1, \sqrt{2}\, x_1, \sqrt{2}\, x_2, x_1^2, x_2^2, \sqrt{2}\, x_1 x_2]\).
- RBF \(\exp(-\gamma \lVert \bar{u} - \bar{v} \rVert^2)\): infinite-dim φ, \(K(\bar{x},\bar{x}) = 1\).
- Perceptron: on a mistake, \(y(\bar{\theta} \cdot \bar{x}) \le 0\), update \(\bar{\theta} \mathrel{+}= y\, \bar{x}\). Converges iff separable. Point order does not matter for convergence.
- Removing features never makes data separable (pad the separator with 0s).
- SVM: \(\frac{1}{2}\lVert \bar{\theta} \rVert^2 + C \sum_{i=1}^{n} \max(0,\, 1 - y^{(i)}\, \bar{\theta} \cdot \bar{x}^{(i)})\), where \(i\) runs over the \(n\) training points (hinge loss per point). Distance from the boundary to each margin line is \(\frac{1}{\lVert \bar{\theta} \rVert}\).
- Big C or big γ or high degree -> wiggly boundary, narrow margin, overfits. Small C or tiny γ -> wide margin, near linear.

## Worked example
**(a)** x̄ ∈ R². \(\phi(\bar{x}) = [x_1, x_2, x_1 - x_2, 3x_2, x_1^2]^T\). A separator in feature space is \(\bar{\theta}^* = [1, -2, 2, 1, 0]^T\). Does the perceptron converge on the original data?

| feature | weight | term |
|---|---|---|
| x1 | 1 | x1 |
| x2 | −2 | −2x2 |
| x1−x2 | 2 | 2x1 − 2x2 |
| 3x2 | 1 | 3x2 |
| x1² | 0 | 0 |

The sum is \(3x_1 - x_2\). So \(\bar{\theta} = [3, -1]^T\) separates the data in R². Answer: Yes, it converges.

**(b)** K valid with map φ, c ≥ 0, and \(K_1(\bar{x},\bar{z}) = 5c^4 K(\bar{x},\bar{z})\). Find φ1.
Answer: \(\sqrt{5c^4} = \sqrt{5}\, c^2\), so \(\phi_1(\bar{x}) = \sqrt{5}\, c^2 \phi(\bar{x})\). Check: \(\phi_1 \cdot \phi_1 = 5c^4 \phi(\bar{x}) \cdot \phi(\bar{z}) = K_1\).

**(c)** \(\phi(\bar{x}) = [3, 3\sqrt{2}\, x_1, 3\sqrt{2}\, x_2, 3x_1^2, 3x_2^2, 3\sqrt{2}\, x_1 x_2]^T\). Find K.
Multiply entry by entry:
$$K = 9 + 18x_1z_1 + 18x_2z_2 + 9x_1^2z_1^2 + 9x_2^2z_2^2 + 18x_1x_2z_1z_2$$
Factor out 9: \(9\left(1 + 2(x_1z_1 + x_2z_2) + (x_1z_1 + x_2z_2)^2\right)\). The bracket is \((1 + \bar{x} \cdot \bar{z})^2\).
Answer: \(K(\bar{x},\bar{z}) = 9(1 + \bar{x} \cdot \bar{z})^2\).

## Traps (true/false)
1. "If the perceptron converges in φ-space, it converges in the original space." **False.** Only if θ̄* puts zero weight on every nonlinear feature (XOR is the counterexample).
2. "\(K(\bar{u},\bar{v}) = -\bar{u} \cdot \bar{v}\) is a valid kernel." **False.** For a single point x̄ = (1,0), the 1×1 Gram matrix is [−1], which is not PSD.
3. "If K1 and K2 are valid kernels, then \(K_1 + 3K_2\) is valid." **True.** Positive scaling and sums keep validity.
4. "Removing a feature can make non-separable data separable." **False.** Pad the smaller separator with 0 and it separates the full data.
5. "The order in which points are shown changes whether the perceptron converges." **False.** Convergence depends only on separability. Order changes only the final θ̄ and the number of updates.
6. "In an RBF SVM, raising γ gives a smoother boundary." **False.** Big γ means local bumps and a wiggly boundary that overfits.

## Your turn
(a) x̄ ∈ R². \(\phi(\bar{x}) = [x_1, x_2, 2x_1 + x_2, x_1 - 3x_2, x_2^2]^T\). A zero-training-error separator is \(\bar{\theta}^* = [1, 1, 2, 1, 0]^T\). Does the perceptron converge in the original space? Give θ̄.
(b) K is valid with map φ, c ≥ 0. Find φ1 for \(K_1(\bar{x},\bar{z}) = \frac{c^2}{2} K(\bar{x},\bar{z})\).
(c) \(\phi(\bar{x}) = [\sqrt{2}, 2x_1, 2x_2, \sqrt{2}\, x_1^2, \sqrt{2}\, x_2^2, 2x_1x_2]^T\). Find \(K(\bar{x},\bar{z})\), fully simplified.

Send me your answer and I will check it.

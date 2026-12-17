# Key: Lesson 01 Your turn

## (a)
$$\begin{aligned}
\bar{\theta}^* \cdot \phi(\bar{x}) &= 1 \cdot x_1 + 1 \cdot x_2 + 2(2x_1 + x_2) + 1(x_1 - 3x_2) + 0 \cdot x_2^2 \\
&= x_1 + x_2 + 4x_1 + 2x_2 + x_1 - 3x_2 \\
&= 6x_1 + 0 \cdot x_2.
\end{aligned}$$

The weight on the only nonlinear feature (x2²) is 0. So \(\bar{\theta} = [6, 0]^T\) separates the data in R², and the boundary is x1 = 0.
**Answer: Yes, the perceptron converges.** The data are linearly separable in the original space (\(\bar{\theta} = [6, 0]^T\)), and the perceptron converges on separable data.
Trap: the x2 coefficient cancels to 0. That is fine. A zero weight is still a valid linear separator.

## (b)
$$\phi_1(\bar{x}) = \sqrt{\frac{c^2}{2}} \cdot \phi(\bar{x}) = \frac{c}{\sqrt{2}}\, \phi(\bar{x})$$
using c ≥ 0.
Check: \(\phi_1(\bar{x}) \cdot \phi_1(\bar{z}) = \frac{c^2}{2} \phi(\bar{x}) \cdot \phi(\bar{z}) = \frac{c^2}{2} K(\bar{x},\bar{z}) = K_1(\bar{x},\bar{z})\).
**Answer: \(\phi_1(\bar{x}) = \frac{c}{\sqrt{2}} \phi(\bar{x})\)** (the same as \(\frac{\sqrt{2}\, c}{2} \phi(\bar{x})\)).

## (c)
Products entry by entry:
\(\sqrt{2} \cdot \sqrt{2} = 2\). \((2x_1)(2z_1) = 4x_1z_1\). \((2x_2)(2z_2) = 4x_2z_2\). \((\sqrt{2}\, x_1^2)(\sqrt{2}\, z_1^2) = 2x_1^2z_1^2\). \((\sqrt{2}\, x_2^2)(\sqrt{2}\, z_2^2) = 2x_2^2z_2^2\). \((2x_1x_2)(2z_1z_2) = 4x_1x_2z_1z_2\).

$$\begin{aligned}
K &= 2 + 4x_1z_1 + 4x_2z_2 + 2x_1^2z_1^2 + 2x_2^2z_2^2 + 4x_1x_2z_1z_2 \\
&= 2\left[1 + 2(x_1z_1 + x_2z_2) + (x_1^2z_1^2 + 2x_1x_2z_1z_2 + x_2^2z_2^2)\right] \\
&= 2\left[1 + 2(\bar{x} \cdot \bar{z}) + (\bar{x} \cdot \bar{z})^2\right].
\end{aligned}$$

**Answer: \(K(\bar{x},\bar{z}) = 2(1 + \bar{x} \cdot \bar{z})^2\).**
Spot check: x̄ = (1,2), z̄ = (3,−1) gives x̄·z̄ = 1, so K = 2·2² = 8. The expanded sum also gives 8.

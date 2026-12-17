# Key 09: RL (MDPs and bandits)

**(a)** \(A = 3 + \frac{\gamma}{1-\gamma} = \frac{3 - 2\gamma}{1-\gamma}\). \(B = \frac{5\gamma^2}{1-\gamma}\).
$$B \ge A \iff 5\gamma^2 \ge 3 - 2\gamma \iff 5\gamma^2 + 2\gamma - 3 \ge 0 \iff (5\gamma - 3)(\gamma + 1) \ge 0 \iff \gamma \ge \frac{3}{5}.$$
Answer: γ ∈ [3/5, 1). Check at γ = 3/5: A = B = 9/2.

**(b)** V(C) = 0.
\(V(B) = 6 + 0.8(\frac{1}{2} \cdot 0 + \frac{1}{2} V(B)) = 6 + 0.4\,V(B) \Rightarrow 0.6\,V(B) = 6 \Rightarrow V(B) = 10\).
V(A) = 0 + 0.8·V(B) = 8.
\(Q(A, \text{left}) = 2 + 0.8\,V(A) = 2 + 6.4 = \frac{42}{5} = 8.4\).
Q(A, right) = V(A) = 8. Since 8.4 > 8, π is NOT greedy at A: switching A to left improves it.
(Also \(Q(B, \text{left}) = 0 + 0.8 \cdot 8 = \frac{32}{5} = 6.4 < Q(B, \text{right}) = 10\).)

**(c)** \(Q_1 = R\): A-left 2, A-right 0, B-left 0, B-right 6. \(\max Q_1(A,\cdot) = 2\), \(\max Q_1(B,\cdot) = 6\), \(\max Q_1(C,\cdot) = 0\).

| (s,a) | \(Q_2\) |
|---|---|
| A, left | \(2 + 0.8 \cdot 2 = \frac{18}{5} = 3.6\) |
| A, right | \(0 + 0.8 \cdot 6 = \frac{24}{5} = 4.8\) |
| B, left | \(0 + 0.8 \cdot 2 = \frac{8}{5} = 1.6\) |
| B, right | \(6 + 0.8(\frac{1}{2} \cdot 0 + \frac{1}{2} \cdot 6) = \frac{42}{5} = 8.4\) |

**(d)** Arm 1: \(\frac{1+0}{2} = \frac{1}{2}\). Arm 2: \(\frac{0+3+3}{3} = 2\). Arm 3: \(\frac{2+0}{2} = 1\). Arm 4: never pulled, 0.
Greedy picks arm 2.
ε = 0.2, k = 4: P(arm 2) = 0.8 + 0.05 = 0.85; P(arm 1) = P(arm 3) = P(arm 4) = 0.05.
Regret, μ* = 2.5 (arm 4): \(1.5 + 0.5 + 1 + 1 + 0.5 + 1.5 + 0.5 = \frac{13}{2} = 6.5\).
Note: the best arm (4) was never tried, which is exactly how greedy gets stuck.

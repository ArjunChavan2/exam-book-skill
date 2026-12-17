# Key: Lesson 08 (Bayesian networks), Your turn

## (a) Factorization
$$P(P,Q,R,S,T,U) = P(P) P(U) P(Q \mid P) P(R \mid P,U) P(S \mid Q,R) P(T \mid S)$$

## (b) Parameters
| Table | Count |
|---|---|
| P(P) | 3 − 1 = 2 |
| P(U) | 1 |
| \(P(Q \mid P)\) | 1 · 3 = 3 |
| \(P(R \mid P,U)\) | 1 · 3 · 2 = 6 |
| \(P(S \mid Q,R)\) | 1 · 2 · 2 = 4 |
| \(P(T \mid S)\) | 2 |
| Total | **18** |

## (c) d-separation
| Query | Kept nodes | Moral edges | Answer |
|---|---|---|---|
| (i) \(Q \perp R \mid P\) | P, Q, R, U | P–U (share R) | **True.** Paths Q–P–R and Q–P–U–R all pass P |
| (ii) \(Q \perp R \mid \{P,S\}\) | P, Q, R, S, U | P–U, Q–R (share S) | **False.** Direct edge Q–R |
| (iii) \(U \perp P\) | P, U | none (R not kept) | **True.** No edge |
| (iv) \(U \perp P \mid T\) | all | P–U, Q–R | **False.** Direct edge P–U |
| (v) \(Q \perp U \mid R\) | P, Q, R, U | P–U | **False.** Path Q–P–U avoids R |

## (d) Inference
$$P(R=1 \mid U=1) = 0.2(0.7) + 0.5(0.9) + 0.3(0.5) = 0.14 + 0.45 + 0.15 = 0.74$$

$$P(R=1 \mid U=0) = 0.2(0.2) + 0.5(0.4) + 0.3(0.1) = 0.04 + 0.20 + 0.03 = 0.27$$

Numerator: \(P(U=1) \cdot 0.74 = 0.25 \cdot 0.74 = 0.185\)

Denominator: \(0.185 + 0.75 \cdot 0.27 = 0.185 + 0.2025 = 0.3875\)

\(P(U=1 \mid R=1) = \frac{0.185}{0.3875} = \frac{74}{155}\) ≈ **0.4774** (up from 0.25)

## (e) MLE
| Q, R | n(Q,R) | n(S=1, Q,R) | \(\hat{P}(S=1 \mid Q,R)\) |
|---|---|---|---|
| 0, 0 | 4 | 1 | **1/4 = 0.25** |
| 0, 1 | 2 | 1 | **1/2 = 0.5** |
| 1, 0 | 4 | 3 | **3/4 = 0.75** |
| 1, 1 | 2 | 2 | **1** |

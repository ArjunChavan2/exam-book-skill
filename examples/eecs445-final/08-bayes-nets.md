# Lesson 08: Bayesian networks

## Idea
A Bayesian network is a DAG (no cycles). Each node has a table \(P(\text{node} \mid \text{its parents})\). The joint is the product of these tables.

Fewer edges means fewer parameters and more independences. The exam asks four things: count parameters, test independence (d-separation), compute a probability by summing out, and fill a CPT from data by counting.

Three triple types say when a path carries influence:

| Triple | Shape | Blocked when |
|---|---|---|
| Chain | X → Z → Y | Z is given |
| Fork | X ← Z → Y | Z is given |
| Collider | X → Z ← Y | Z AND all its descendants are NOT given |

A collider is the odd one: it blocks by default. Observing it (or a descendant) opens it. The class method below handles this for you.

## Recipe
**Factorize.** Write \(P(\text{all}) = \prod_{i} P(X_i \mid \text{parents of } X_i)\). Nodes with no parents get P(Xi).

**Count parameters.** For each node: (its number of values − 1) × (product of its parents' numbers of values). Add them up.

**d-separation (class method).** Test \(X \perp Y \mid Z\) (Z may be empty):
1. Keep only X, Y, Z and their ancestors. Delete every other node.
2. Moralize: connect every pair of parents that share a child (in the kept graph).
3. Drop arrow directions.
4. Delete the nodes in Z. If X and Y are now disconnected, they are independent. Otherwise not.

**Inference.** For \(P(Q = q \mid E = e)\):
1. Write it as \(\frac{P(q, e)}{P(e)}\).
2. Write P(q, e) as a sum over the hidden variables of the factorized joint.
3. Push each sum as far right as it goes. Drop variables that are not ancestors of Q or E (their tables sum to 1).
4. Compute the denominator as the sum of the numerator over all values of Q.

**Learning (MLE).** \(\hat{P}(X_i = x \mid \text{parents} = u) = \frac{\text{count}(X_i = x, \text{parents} = u)}{\text{count}(\text{parents} = u)}\). If count(parents = u) = 0, the MLE is undefined.

## Formulas for the sheet
- Joint: \(P(x_1, \dots, x_m) = \prod_{i} P(x_i \mid x_{\mathrm{pa}(i)})\).
- Parameters: \(k = \sum_{i} (r_i - 1) \prod_{j \in \mathrm{pa}(i)} r_j\).
- d-sep steps: ancestral graph, marry parents, undirect, remove given, check path.
- Triple table above (collider opens when it or a descendant is given).
- MLE: \(\frac{n(x_i, x_{\mathrm{pa}})}{\sum_{x'} n(x', x_{\mathrm{pa}})}\).
- \(\mathrm{BIC} = \ell - \frac{k}{2} \log n\), maximize it. The appendix gives BIC, so do not copy it. It gives nothing else for Bayes nets.

## Worked example
Edges: A → C, B → C, B → D, C → E, D → E, E → F. A takes values {1,2,3}. All others are binary {0,1}.

**Factorization.** \(P(A)P(B)P(C \mid A,B)P(D \mid B)P(E \mid C,D)P(F \mid E)\).

**Parameters.**

| Table | Count |
|---|---|
| P(A) | 3 − 1 = 2 |
| P(B) | 1 |
| \(P(C \mid A,B)\) | (3·2)(1) = 6 |
| \(P(D \mid B)\) | 2 |
| \(P(E \mid C,D)\) | 4 |
| \(P(F \mid E)\) | 2 |
| Total | **17** |

**d-separation.**

| Query | Kept nodes | Moral edges added | Answer |
|---|---|---|---|
| \(A \perp B\) | A, B | none (C is not kept) | True: no edge at all |
| \(A \perp B \mid E\) | A,B,C,D,E | A–B (share C), C–D (share E) | False: direct edge A–B |
| \(C \perp D \mid B\) | A,B,C,D | A–B | True: paths C–B–D and C–A–B–D both pass B |
| \(A \perp F \mid E\) | all | A–B, C–D | True: every path into F uses E |
| \(C \perp D\) | A,B,C,D | A–B | False: C–B–D (fork at B) |

Row 1 vs row 2 is the collider effect: A and B start independent. Observing E (a descendant of collider C) links them.

**Inference.** P(A=1,2,3) = 0.5, 0.3, 0.2. P(B=1) = 0.4.

| A | B | \(P(C=1 \mid A,B)\) |
|---|---|---|
| 1 | 0 | 0.1 |
| 1 | 1 | 0.6 |
| 2 | 0 | 0.3 |
| 2 | 1 | 0.8 |
| 3 | 0 | 0.5 |
| 3 | 1 | 0.9 |

Find \(P(B=1 \mid C=1)\). D, E, F are not ancestors of B or C, so drop them.
- \(P(C=1 \mid B=1) = \sum_a P(a) P(C=1 \mid a,1) = 0.5(0.6) + 0.3(0.8) + 0.2(0.9) = 0.72\).
- \(P(C=1 \mid B=0) = 0.5(0.1) + 0.3(0.3) + 0.2(0.5) = 0.24\).
- Numerator: \(P(B=1) \cdot 0.72 = 0.4 \cdot 0.72 = 0.288\).
- Denominator: \(0.288 + 0.6 \cdot 0.24 = 0.288 + 0.144 = 0.432\).
- \(P(B=1 \mid C=1) = \frac{0.288}{0.432}\) = **2/3 ≈ 0.667**. Up from 0.4, as expected.

**Learning.** 8 complete samples of (C, D, E):

| C | D | E |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 0 | 1 |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 0 | 1 | 1 |
| 1 | 1 | 1 |
| 1 | 1 | 0 |
| 1 | 1 | 1 |

| C, D | n(C,D) | n(E=1, C,D) | \(\hat{P}(E=1 \mid C,D)\) |
|---|---|---|---|
| 0, 0 | 3 | 1 | 1/3 |
| 0, 1 | 2 | 2 | 1 |
| 1, 0 | 0 | 0 | undefined (no data) |
| 1, 1 | 3 | 2 | 2/3 |

Note: you cannot learn \(P(C \mid A, B)\) from this table. The parents A, B are not in the data.

## Traps (true/false)
1. A Bayesian network may contain a directed cycle. **False.** It must be a DAG.
2. If \(X \perp Y\), then \(X \perp Y \mid Z\) for any Z. **False.** Given a common child (collider), they become dependent: \(A \perp B\) but not \(A \perp B \mid E\) above.
3. Adding an edge never lowers the best training log-likelihood. **True.** The bigger model can learn to ignore the new parent. That is why we use BIC.
4. In d-separation, you keep the descendants of the query nodes. **False.** Keep only the query nodes, the given nodes and their ancestors.
5. A binary node with two ternary parents has 9 independent parameters. **True.** \((2 - 1) \cdot 3 \cdot 3 = 9\).
6. The MLE of \(P(X_i = x \mid \text{parents} = u)\) uses only the rows where the parents equal u. **True.** It is a count ratio inside that slice.

## Your turn
Edges: P → Q, P → R, U → R, Q → S, R → S, S → T. P takes values {1,2,3}. All others are binary.

(a) Write the factorized joint. (b) Count the independent parameters.

(c) True or false: (i) \(Q \perp R \mid P\). (ii) \(Q \perp R \mid \{P, S\}\). (iii) \(U \perp P\). (iv) \(U \perp P \mid T\). (v) \(Q \perp U \mid R\).

(d) P(P=1,2,3) = 0.2, 0.5, 0.3. P(U=1) = 0.25. \(P(R=1 \mid P,U)\): (1,0) 0.2, (1,1) 0.7, (2,0) 0.4, (2,1) 0.9, (3,0) 0.1, (3,1) 0.5. Find \(P(U=1 \mid R=1)\).

(e) 12 samples of (Q, R, S): (0,0,0) ×3, (0,0,1) ×1, (0,1,1) ×1, (0,1,0) ×1, (1,0,1) ×3, (1,0,0) ×1, (1,1,1) ×2. Find the MLE of \(P(S=1 \mid Q, R)\) for all four parent settings.

Send me your answer and I will check it.

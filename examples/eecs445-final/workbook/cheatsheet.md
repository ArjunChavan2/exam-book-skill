## Probability rules

**Conditional:** \(P(A \mid B) = \dfrac{P(A, B)}{P(B)}\)

**Product / chain rule:** \(P(A, B) = P(A \mid B)\,P(B)\), and in general \(P(X_1, \dots, X_n) = \prod_{i} P(X_i \mid X_1, \dots, X_{i-1})\)

**Sum out (marginalize):** \(P(A) = \sum_{b} P(A, B = b) = \sum_{b} P(A \mid b)\,P(b)\)
Here \(b\) is a loop variable over every value of \(B\); no single value is fixed.

**Bayes:**
$$P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)} = \frac{P(B \mid A)\,P(A)}{\sum_{a'} P(B \mid a')\,P(a')}$$
Use the first form when \(P(B)\) is given; use the second when you must build \(P(B)\) by summing out \(A\).
posterior = likelihood × prior / (sum of likelihood × prior over all options).
\(A\) in the numerator is the one value you're asking about; \(a'\) loops over every value of \(A\), so the denominator equals \(P(B)\).
Shortcut: compute \(P(B \mid a)\,P(a)\) for every \(a\), then divide each by their sum.

**Complement / normalize:** \(P(\neg A \mid B) = 1 - P(A \mid B)\); \(\sum_{a} P(a \mid B) = 1\) (it's the conditional that sums to 1, not the likelihood)

**Independence:** \(A \perp B \iff P(A, B) = P(A)\,P(B) \iff P(A \mid B) = P(A)\)

**Conditional independence:** \(A \perp B \mid C \iff P(A, B \mid C) = P(A \mid C)\,P(B \mid C) \iff P(A \mid B, C) = P(A \mid C)\)

Neither one implies the other: independent causes become dependent once you observe a common effect (explaining away).

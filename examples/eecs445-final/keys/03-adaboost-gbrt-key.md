# Key, Lesson 03: AdaBoost and GBRT

(a) Dictionary [buy, cheap, flights, now, pills], j = 1..5. Weak learners: 5 × 2 = 10.

(b) \(w_0 = \frac{1}{4}\) each. Errors (y = +1 / y = −1):
| learner | wrong docs (y=+1) | y=+1 | y=−1 |
|---|---|---|---|
| [1] buy | 4 | 1/4 | 3/4 |
| [2] cheap | 2,3,4 | 3/4 | 1/4 |
| [3] flights | 1,2,3 | 3/4 | 1/4 |
| [4] now | 1 | 1/4 | 3/4 |
| [5] pills | 3,4 | 1/2 | 1/2 |
Four-way tie at 1/4: [1,+1], [2,−1], [3,−1], [4,+1]. First is \(\theta_1 = [1, +1]\) (buy). It gets only doc 4 wrong.
\(\epsilon_1 = \frac{1}{4}\). \(\alpha_1 = \frac{1}{2}\ln 3 \approx 0.5493\).

(c) Right docs: \(\frac{1}{4} \cdot e^{-\alpha} = \frac{1}{4\sqrt{3}}\). Wrong doc 4: \(\frac{1}{4} \cdot \sqrt{3}\). \(Z = \frac{\sqrt{3}}{2} \approx 0.866\).
Normalized: docs 1, 2, 3 → 1/6 each, doc 4 → 1/2. Doc 4 "flights now" is highest, weight 1/2.

(d) Errors with weights (1/6, 1/6, 1/6, 1/2): buy ±1 → 1/2, cheap +1 → 5/6, cheap −1 → 1/6, flights ±1 → 1/2, now +1 → 1/6, now −1 → 5/6, pills +1 → 2/3, pills −1 → 1/3.
Tie at 1/6: [2, −1] and [4, +1]. First is \(\theta_2 = [2, -1]\) (cheap). It gets only doc 1 wrong.
\(\epsilon_2 = \frac{1}{6}\). \(\alpha_2 = \frac{1}{2}\ln 5 \approx 0.8047\).
New weights: doc 1 → \(\frac{1/6}{2 \cdot 1/6} = \frac{1}{2}\); docs 2, 3 → \(\frac{1/6}{2 \cdot 5/6} = \frac{1}{10}\); doc 4 → \(\frac{1/2}{5/3} = \frac{3}{10}\). Sum = 1.

(e) \(h^{(0)}\) = 20. Residuals: −8, −4, 0, 12. Leaf A = −6, leaf B = +6.
Predictions: \(20 + 0.5 \cdot (-6) = 17\) for docs 1,2; \(20 + 0.5 \cdot 6 = 23\) for docs 3,4.
New residuals: −5, −1, −3, 9.

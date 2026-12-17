# Lesson 03: AdaBoost by hand, and GBRT

## Idea
AdaBoost picks one weak learner per round. It picks the one with the lowest weighted error.
Then it raises the weight on the points that learner got wrong, so the next learner has to care about them.
The final classifier is a weighted vote: sign of \(\sum_m \alpha_m h_m\).
GBRT is also sequential, but for regression: each new small tree fits the residuals (the errors) of the trees so far.

## Recipe (AdaBoost with word stumps, Sample Final style)
Setup: X_j = +1 if word j is in the document, -1 if not. Weak learner \(h(X; [j, y]) = y \cdot X_j\).
1. Dictionary: every word in the training set, once, alphabetical. Number them j = 1..m.
2. Count weak learners: m words × 2 labels = 2m.
3. Start with \(w_0(i) = \frac{1}{n}\).
4. For each [j, y], find which documents it gets wrong. Add up their weights. That is its error.
   Tip: [j, -1] gets exactly the other documents wrong, so its error is 1 − error of [j, +1].
5. Pick the lowest error. If there is a tie, any tied one is "a possible" answer. To be definite, take the first in dictionary order, y = +1 before y = −1.
6. epsilon = that error. \(\alpha = \frac{1}{2}\ln\frac{1-\epsilon}{\epsilon}\).
7. Update: wrong points multiply by \(e^{\alpha}\), right points by \(e^{-\alpha}\). Divide by the sum Z.
8. Highest weight in round 2: the points the round 1 learner got wrong (if they all started equal).

## Formulas for the sheet
The appendix gives the full AdaBoost algorithm (init, argmin, epsilon, alpha, update, normalize, h_M). No need to copy it.
Copy these shortcuts, they are not in the appendix:
- \(e^{\alpha} = \sqrt{\frac{1-\epsilon}{\epsilon}}\). If \(\epsilon = \frac{1}{5}\), \(\alpha = \frac{1}{2}\ln 4 = \ln 2\), \(e^{\alpha} = 2\).
- After normalizing: wrong points total exactly ½, right points total ½ ("boosting property").
- So each new weight is \(\frac{w_{\text{old}}}{2\epsilon}\) if wrong, \(\frac{w_{\text{old}}}{2(1-\epsilon)}\) if right.
- One wrong point in round 1 means it has weight ½ in round 2.
- Number of word stumps = 2 × (dictionary size). Classify new x: \(\operatorname{sign}\left(\sum_m \alpha_m h(x; \theta_m)\right)\).
- GBRT: \(h^{(0)}\) = mean of y. Residual \(r^{(i)} = y^{(i)} - \hat{y}^{(i)}\). Fit a shallow tree to r (leaf = mean residual in that leaf). \(\hat{y} \leftarrow \hat{y} + \eta \cdot h^{(\text{new})}\). Repeat.
- Residuals are the negative gradient of \(\frac{1}{2}(y - \hat{y})^2\), so GBRT is gradient descent on the predictions.

## Worked example
Spam filter, labels: 1 "free money now" +1, 2 "money for lunch" −1, 3 "free lunch" −1, 4 "free money" +1, 5 "lunch now" +1.

Dictionary: [for, free, lunch, money, now], j = 1..5. Weak learners: 5 × 2 = 10. Start \(w_0 = \frac{1}{5}\) each.

Round 1 errors (only y = +1 shown, y = −1 is 1 minus it):

| learner | wrong docs (y=+1) | err y=+1 | err y=−1 |
|---|---|---|---|
| [1] for | 1,2,4,5 | 4/5 | **1/5** |
| [2] free | 3,5 | 2/5 | 3/5 |
| [3] lunch | 1,2,3,4 | 4/5 | **1/5** |
| [4] money | 2,5 | 2/5 | 3/5 |
| [5] now | 4 | **1/5** | 4/5 |

Three-way tie at 1/5. First one: \(\theta_1 = [1, -1]\) ("for" present → −1, absent → +1). It gets only doc 3 wrong.
\(\epsilon_1 = \frac{1}{5}\). \(\alpha_1 = \frac{1}{2}\ln\frac{4/5}{1/5} = \frac{1}{2}\ln 4 = \ln 2 \approx 0.6931\).

| doc | right? | \(w_0 \cdot e^{\mp\alpha}\) | normalized (Z = 4/5) |
|---|---|---|---|
| 1, 2, 4, 5 | yes | 1/5 · ½ = 1/10 | 1/8 |
| 3 | no | 1/5 · 2 = 2/5 | **1/2** |

Check: \(4 \cdot \frac{1}{8} + \frac{1}{2} = 1\). Doc 3 "free lunch" has the highest weight in round 2.

Round 2 (weights 1/8, 1/8, 1/2, 1/8, 1/8): [1, ±1] now has error exactly 1/2 (boosting property).
Best: [3, −1] lunch = 1/8 (only doc 5 wrong) and [5, +1] now = 1/8 (only doc 4 wrong). Tie, take [3, −1].
\(\epsilon_2 = \frac{1}{8}\), \(\alpha_2 = \frac{1}{2}\ln 7 \approx 0.9730\). New weights: docs 1,2,4 → 1/14, doc 3 → 2/7, doc 5 → 1/2.

GBRT mini example: y = 3, 5, 9, 11 (houses 1,2 small; 3,4 large), eta = 0.5.
\(h^{(0)}\) = 7. Residuals: −4, −2, 2, 4. Stump on size: small leaf = −3, large leaf = +3.
\(\hat{y} = 7 + 0.5 \cdot (-3) = 5.5\) for small, 8.5 for large. New residuals: −2.5, −0.5, 0.5, 2.5. Next tree fits these.

## Traps (true/false)
1. Right after round m, the stump chosen in round m has weighted error exactly ½ under the new weights. **True.** The update is built to make that happen.
2. With word stumps h = y·X_j, the chosen stump can have weighted error above ½. **False.** Flipping y gives error 1 − epsilon, which is smaller, and it is in the dictionary.
3. If \(\epsilon_m = \frac{1}{2}\), then \(\alpha_m = 0\) and the learner gets no vote. **True.** ln(1) = 0.
4. All points the round-m learner got right are scaled by the same factor before normalizing. **True.** All get \(e^{-\alpha_m}\).
5. GBRT trains its trees in parallel, like a random forest. **False.** Each tree fits the residuals of the trees before it.
6. In GBRT with squared loss, the residual \(y - \hat{y}\) points in the negative gradient direction of the loss in ŷ. **True.** \(\frac{d}{d\hat{y}} \frac{1}{2}(y - \hat{y})^2 = -(y - \hat{y})\).

## Your turn
Labels: 1 "buy cheap pills" +1, 2 "cheap flights" −1, 3 "buy now" +1, 4 "flights now" +1.
Use \(h(X; [j, y]) = y \cdot X_j\), ties broken by dictionary order, y = +1 first.
(a) Dictionary and number of weak learners.
(b) \(\theta_1\), \(\epsilon_1\), \(\alpha_1\).
(c) Normalized weights after round 1. Which doc has the highest weight, and what is it?
(d) \(\theta_2\), \(\epsilon_2\), \(\alpha_2\), and the weights after round 2.
(e) GBRT: y = 12, 16, 20, 32, with docs 1,2 in leaf A and 3,4 in leaf B, eta = 0.5. Give \(h^{(0)}\), the residuals, the leaf values, the new predictions and the new residuals.

Send me your answer and I will check it.

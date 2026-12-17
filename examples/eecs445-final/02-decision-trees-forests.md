# Lesson 02: Decision trees, bagging and random forests

## Idea
A decision tree asks one feature question per node. Greedy: at each node, split on the feature that leaves the least uncertainty (lowest conditional entropy = highest information gain). Recurse until a node is pure or all its points look the same.

One deep tree has low bias but high variance. Bagging trains many trees on bootstrap samples and takes a majority vote, which lowers variance. A random forest also picks each split from a random subset of k < d features, so the trees are less correlated.

## Recipe
1. Count labels at the node. H(Y) from the counts. All logs base 2.
2. For each feature X: split the rows by value, get \(H(Y \mid X=v)\) for each branch, then \(H(Y \mid X) = \sum_v \frac{\text{branch size}}{\text{node size}} \cdot H(Y \mid X=v)\).
3. Pick the feature with the smallest \(H(Y \mid X)\). Same as largest \(\mathrm{IG} = H(Y) - H(Y \mid X)\).
4. Make one child per value. For each child: all labels same → leaf with that label. All features same → leaf with majority label. Else go to step 1 on that child's rows only.
5. Missing-counts question: child counts must add up to the parent counts. "IG = H(Y)" means \(H(Y \mid X) = 0\), so every child is pure. "IG = 0" means every child has the parent's class ratio.

## Formulas for the sheet
Given in the appendix (no need to copy): H(Y), \(H(Y \mid X=x)\), \(H(Y \mid X)\), the BuildTree pseudocode, log rules.
Copy these:
- \(\mathrm{IG}(Y,X) = H(Y) - H(Y \mid X)\). \(\operatorname{argmax} \mathrm{IG} = \operatorname{argmin} H(Y \mid X)\).
- Fast values: \(H(\frac{1}{2}) = 1\), \(H(\frac{1}{3}) = 0.918\), \(H(\frac{1}{4}) = 0.811\), \(H(\frac{1}{5}) = 0.722\), \(H(\frac{2}{5}) = 0.971\), \(H(\frac{3}{8}) = 0.954\). A pure node has H = 0.
- \(0 \le H(Y \mid X) \le H(Y)\). IG = 0 if X and Y are independent. \(H(Y \mid X) = 0\) if Y is a function of X.
- Overfitting fixes: max depth, stop when validation error gets worse, post-prune.
- Bagging: B bootstrap sets, each n draws with replacement, majority vote. Reduces variance, not bias.
- Random forest: bagging + at every node choose the best split among k < d random features.
- Useful (not on slides): a point is left out of one bootstrap sample with prob \(\left(1 - \frac{1}{n}\right)^n \approx \frac{1}{e} \approx 0.37\).

## Worked example
Predict Hike (Y) from Rain R, Temp T, Friend F.

| # | R | T | F | Y |
|---|---|---|---|---|
| 1 | N | Hot | Y | Y |
| 2 | N | Mild | Y | Y |
| 3 | N | Mild | N | Y |
| 4 | N | Cold | N | N |
| 5 | Y | Hot | Y | N |
| 6 | Y | Mild | N | N |
| 7 | Y | Cold | Y | Y |
| 8 | N | Hot | N | Y |

**Root.** Labels (5 Y, 3 N).

$$H(Y) = -\frac{5}{8}\log\frac{5}{8} - \frac{3}{8}\log\frac{3}{8} = 0.954$$

| Feature | Branches (Y,N) | H per branch | \(H(Y \mid X)\) | IG |
|---|---|---|---|---|
| R | N: (4,1), Y: (1,2) | 0.722, 0.918 | \(\frac{5}{8} \cdot 0.722 + \frac{3}{8} \cdot 0.918 = 0.796\) | 0.159 |
| T | Hot: (2,1), Mild: (2,1), Cold: (1,1) | 0.918, 0.918, 1 | \(\frac{3}{8} \cdot 0.918 + \frac{3}{8} \cdot 0.918 + \frac{2}{8} \cdot 1 = 0.939\) | 0.016 |
| F | Y: (3,1), N: (2,2) | 0.811, 1 | \(\frac{4}{8} \cdot 0.811 + \frac{4}{8} \cdot 1 = 0.906\) | 0.049 |

Smallest \(H(Y \mid X)\) is R. Split the root on R.

**Child R = N** (rows 1,2,3,4,8; labels (4,1), H = 0.722).

| Feature | Branches | \(H(Y \mid X)\) |
|---|---|---|
| T | Hot: (2,0), Mild: (2,0), Cold: (0,1) | 0 |
| F | Y: (2,0), N: (2,1) | \(\frac{2}{5} \cdot 0 + \frac{3}{5} \cdot 0.918 = 0.551\) |

Split on T. All three children are pure: Hot → Y, Mild → Y, Cold → N.

**Child R = Y** (rows 5,6,7; labels (1,2), H = 0.918).

| Feature | Branches | \(H(Y \mid X)\) |
|---|---|---|
| T | Hot: (0,1), Mild: (0,1), Cold: (1,0) | 0 |
| F | Y: (1,1), N: (0,1) | \(\frac{2}{3} \cdot 1 + \frac{1}{3} \cdot 0 = 0.667\) |

Split on T. Hot → N, Mild → N, Cold → Y.

Final tree: R at the root, T under both branches, 6 leaves, 100% training accuracy. Note: R is never reused under itself, since IG(R) = 0 there.

**Missing counts.** A node has (12, 6). It splits into (a, b) and (4, 2), and IG = 0. Find (a, b).
Counts add up: (a, b) = (12 − 4, 6 − 2) = (8, 4). Check: both children have ratio 2:1, the same as the parent, so \(H(Y \mid X) = \frac{12}{18} \cdot 0.918 + \frac{6}{18} \cdot 0.918 = 0.918 = H(Y)\). IG = 0.

## Traps (true/false)
1. A random forest has lower bias than a single deep decision tree. **False.** It lowers variance; bias stays about the same.
2. \(H(Y \mid X) = 0\) if and only if X and Y are independent. **False.** Independence gives \(H(Y \mid X) = H(Y)\). \(H(Y \mid X) = 0\) means Y is fully determined by X.
3. Setting a minimum depth helps prevent overfitting. **False.** You set a maximum depth.
4. Greedy IG splitting with only the two class stopping rules always reaches the lowest possible training error. **True.** It keeps splitting until leaves are pure or have identical features (HW3).
5. Stopping when every feature has zero IG is always safe. **False.** XOR: each feature alone has IG = 0, but together they predict Y perfectly.
6. In a random forest, the feature subset is drawn once per tree. **False.** A new random subset of k features is drawn at every node.

## Your turn
Predict Pass (Y) from Slept S, Studied St, Coffee C.

| # | S | St | C | Y |
|---|---|---|---|---|
| 1 | Y | Lot | N | Y |
| 2 | Y | Lot | Y | Y |
| 3 | Y | Some | Y | Y |
| 4 | Y | None | N | N |
| 5 | N | Lot | Y | Y |
| 6 | N | Some | N | N |
| 7 | N | Some | Y | N |
| 8 | N | None | Y | N |

(a) Find H(Y), \(H(Y \mid S)\), \(H(Y \mid \mathrm{St})\), \(H(Y \mid C)\). (b) Which feature is the root? (c) Build the full tree with the class algorithm. (d) A node has (9, 3). It splits into (6, 0) and (a, b). Find (a, b) and the IG of this split.

Send me your answer and I will check it.

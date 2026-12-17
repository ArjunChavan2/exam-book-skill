# Lesson 04: k-means by hand (and intro to unsupervised learning)

## Idea
Unsupervised learning has no labels. We only get x̄(1), ..., x̄(n) and look for structure: clusters, low-dim embeddings, generative models.
k-means puts each point in one of k clusters, each cluster described by its mean. It alternates two steps: give every point to its closest mean, then move every mean to the average of its points.
Each step can only lower (or keep) the objective J, so k-means always converges. J is not convex, so where it ends up depends on the starting means (local optima).

## Recipe
1. Write down the current means µ̄(1), ..., µ̄(k).
2. Assignment step: for each point compute \(\lVert \bar{x}^{(i)} - \bar{\mu}^{(j)} \rVert^2\) for every j. Squared distance is enough; no square roots.
3. c_i = the j with the smallest distance. Tie: pick the smallest cluster index (lexicographic order).
4. Update step: µ̄(j) = average of the points with c_i = j.
5. Repeat 2-4. Stop when the assignments do not change from one iteration to the next.
6. If asked, \(J = \sum_i \lVert \bar{x}^{(i)} - \bar{\mu}^{(c_i)} \rVert^2\) with the final means.
7. "Is this sequence of assignments possible?" questions: use that J never goes up, and that ties always go to the smaller index, so assignments never cycle.

## Formulas for the sheet
Objective
$$J(\bar{c}, M) = \sum_i \lVert \bar{x}^{(i)} - \bar{\mu}^{(c_i)} \rVert^2$$
(given in appendix, item 3; no need to copy).
Assign (ties to the smaller j):
$$c_i = \operatorname{argmin}_j \lVert \bar{x}^{(i)} - \bar{\mu}^{(j)} \rVert^2$$
Update:
$$\bar{\mu}^{(j)} = \frac{\sum_i [c_i = j]\, \bar{x}^{(i)}}{\sum_i [c_i = j]}$$
k-means = coordinate descent on J: fix M, pick c̄; fix c̄, pick M. J is monotone non-increasing.
Converges, but only to a local min. Fix: several random inits, keep the lowest final J (same k).
k-means++: pick each next initial mean from the data with probability growing with its distance from the means already chosen (far points more likely).
Choosing k: J always drops as k grows (J = 0 at k = n), so do not pick k by min J. Use the elbow of the J-vs-k plot.

## Worked example
k = 2. Points x̄(1) = (0,0), x̄(2) = (2,0), x̄(3) = (1,3), x̄(4) = (6,2), x̄(5) = (8,2), x̄(6) = (7,5).
Init µ̄(1) = (0,0), µ̄(2) = (2,0). Ties to the smaller index.

Iteration 1, assign (squared distances):

| point | to µ̄(1) = (0,0) | to µ̄(2) = (2,0) | c |
|---|---|---|---|
| (0,0) | 0 | 4 | 1 |
| (2,0) | 4 | 0 | 2 |
| (1,3) | 10 | 10 | 1 (tie) |
| (6,2) | 40 | 20 | 2 |
| (8,2) | 68 | 40 | 2 |
| (7,5) | 74 | 50 | 2 |

Update: µ̄(1) = avg of (0,0),(1,3) = (1/2, 3/2). µ̄(2) = avg of (2,0),(6,2),(8,2),(7,5) = (23/4, 9/4).

Iteration 2, assign:

| point | to (1/2, 3/2) | to (23/4, 9/4) | c |
|---|---|---|---|
| (0,0) | 5/2 | 305/8 | 1 |
| (2,0) | 9/2 | 153/8 | 1 |
| (1,3) | 5/2 | 185/8 | 1 |
| (6,2) | 61/2 | 1/8 | 2 |
| (8,2) | 113/2 | 41/8 | 2 |
| (7,5) | 109/2 | 73/8 | 2 |

x̄(2) switched to cluster 1. Update: µ̄(1) = (1,1), µ̄(2) = (7,3).

Iteration 3, assign: distances to (1,1) are 2, 2, 4, 26, 50, 52; to (7,3) are 58, 34, 36, 2, 2, 4. Same assignments, so it has converged.

Final: µ̄(1) = (1,1), µ̄(2) = (7,3), J = 2+2+4+2+2+4 = 16.
J after each step: 120 (iter 1 assign) → 38.5 (update) → 23.875 (iter 2 assign) → 16 (update). Never goes up.

Local optimum check (1D, k = 3, points 0, 1, 10, 11, 20, 21):

| init | final clusters | final J |
|---|---|---|
| 0, 1, 15 | {0}, {1}, {10,11,20,21} | 101 |
| 0, 10, 20 | {0,1}, {10,11}, {20,21} | 1.5 |

Both runs converged. The first is stuck in a bad local min.

## Traps (true/false)
1. Each k-means iteration can increase J if a tie happens. **False.** Both steps minimize J over one block of variables, so J never goes up.
2. k-means always reaches the global minimum of J. **False.** J is not convex; the result depends on the init.
3. Choose k as the value that gives the lowest J. **False.** J keeps falling as k grows and hits 0 at k = n; use the elbow.
4. With a fixed init and fixed tie-breaking, k-means ends after finitely many iterations. **True.** There are finitely many assignments, J never goes up, and tie-breaking stops cycles.
5. In the update step, the point that minimizes the sum of squared distances to a cluster's points is that cluster's mean. **True.** That is why the update step is the mean.
6. k-means++ picks each new initial center uniformly at random from the data. **False.** Points far from the chosen centers are more likely to be picked.

## Your turn
k = 3. Points x̄(1) = (0,0), x̄(2) = (0,2), x̄(3) = (3,0), x̄(4) = (6,0), x̄(5) = (6,4), x̄(6) = (4,4).
Init µ̄(1) = (0,0), µ̄(2) = (2,2), µ̄(3) = (5,0). Ties go to the smaller cluster index.
(a) Run k-means to convergence. Give the assignments at each iteration and the final means.
(b) Give the final J.

Send me your answer and I will check it.

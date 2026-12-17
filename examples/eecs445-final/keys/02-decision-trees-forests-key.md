# Key: Lesson 02 Your turn

All logs base 2. Counts are (Pass = Y, Pass = N). All numbers checked in Python.

## (a) Entropies
Root labels (4, 4). \(H(Y) = -\frac{1}{2}\log\frac{1}{2} - \frac{1}{2}\log\frac{1}{2} = \mathbf{1}\).

| Feature | Branches (Y,N) | H per branch | \(H(Y \mid X)\) | IG |
|---|---|---|---|---|
| S | Y: (3,1), N: (1,3) | 0.811, 0.811 | \(\frac{4}{8} \cdot 0.811 + \frac{4}{8} \cdot 0.811 = \mathbf{0.811}\) | 0.189 |
| St | Lot: (3,0), Some: (1,2), None: (0,2) | 0, 0.918, 0 | \(\frac{3}{8} \cdot 0.918 = \mathbf{0.344}\) | 0.656 |
| C | Y: (3,2), N: (1,2) | 0.971, 0.918 | \(\frac{5}{8} \cdot 0.971 + \frac{3}{8} \cdot 0.918 = \mathbf{0.951}\) | 0.049 |

## (b) Root
Smallest \(H(Y \mid X)\) is **St** (0.344).

## (c) Full tree
- St = Lot (rows 1,2,5): all Y → leaf **Y**.
- St = None (rows 4,8): all N → leaf **N**.
- St = Some (rows 3,6,7): labels (1,2), H = 0.918.
  - \(H(Y \mid S) = \frac{1}{3} \cdot 0 + \frac{2}{3} \cdot 0 = 0\) (S=Y: (1,0), S=N: (0,2)).
  - \(H(Y \mid C) = \frac{2}{3} \cdot 1 + \frac{1}{3} \cdot 0 = 0.667\) (C=Y: (1,1), C=N: (0,1)).
  - Split on **S**: S = Y → **Y**, S = N → **N**.

Tree: St at root; Lot → Y; None → N; Some → split on S (Y → Y, N → N). Coffee is never used. 4 leaves, 100% training accuracy.

## (d) Missing counts
(a, b) = (9 − 6, 3 − 0) = **(3, 3)**.
\(H(\text{parent}) = -\frac{3}{4}\log\frac{3}{4} - \frac{1}{4}\log\frac{1}{4} = 0.811\).
\(H(Y \mid X) = \frac{6}{12} \cdot 0 + \frac{6}{12} \cdot 1 = 0.5\).
\(\mathrm{IG} = 0.811 - 0.5 = \mathbf{0.311}\).

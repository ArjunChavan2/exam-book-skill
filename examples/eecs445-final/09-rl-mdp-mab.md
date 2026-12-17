# Lesson 09: Reinforcement learning (MDPs and multi-armed bandits)

## Idea
An MDP is \((S, A, \Pr(s' \mid s,a), R(s,a), \gamma)\). The agent wants to maximize the discounted return \(\sum_t \gamma^t r_t\), so a reward t steps away is worth \(\gamma^t\) of itself.
Markov property: the next state and reward depend only on the current state and action, not on the history.
\(V^\pi(s)\) is "how good is it to be in s and follow π". \(Q^\pi(s,a)\) is "take a first, then follow π". The Bellman equations write each one in terms of next-state values.
A bandit is an MDP with one state. You only see the reward of the arm you pull, so you must trade off exploring and exploiting.

## Recipe
**A. Compare two reward sequences, find the range of γ**
1. Write each return as (finite head) + \(\frac{c\,\gamma^m}{1-\gamma}\) when r_t = c for all t ≥ m.
2. Set return₁ ≥ return₂. Multiply both sides by (1−γ) > 0. The sign does not flip.
3. Divide by \(\gamma^k > 0\) if possible, solve, then intersect with 0 < γ < 1. Check the boundary (≥ vs >) matches the question.

**B. Policy evaluation (deterministic π)**
1. V(terminal or absorbing 0-reward state) = 0.
2. For each s write \(V(s) = R(s,\pi(s)) + \gamma \sum_{s'} \Pr(s' \mid s,\pi(s))\, V(s')\). Self-loops put V(s) on both sides: solve the linear equation.
3. Then \(Q(s,a) = R(s,a) + \gamma \sum_{s'} \Pr(s' \mid s,a)\, V(s')\) for any a, even a ≠ π(s).

**C. Value iteration**
1. \(Q_{k+1}(s,a) = R(s,a) + \gamma \sum_{s'} \Pr(s' \mid s,a) \max_{a'} Q_k(s',a')\).
2. First take max over each next state's row of \(Q_k\), then average by Pr, then scale by γ and add R.
3. Use only \(Q_k\) on the right side (all entries update at once). Policy: \(\pi(s) = \operatorname{argmax}_a Q_k(s,a)\).

**D. Bandits**
1. \(Q_t(a)\) = average reward of a over steps before t (0 if never pulled, per slides).
2. Greedy picks \(\operatorname{argmax} Q_t\). ε-greedy: \(P(\text{best}) = 1 - \varepsilon + \frac{\varepsilon}{k}\), \(P(\text{each other arm}) = \frac{\varepsilon}{k}\) (random pick can land on best too).
3. Regret \(L_T = \sum_t (\mu^* - \mu(a_t))\), using the TRUE means μ, not \(Q_t\).

## Formulas for the sheet
Given in appendix (do not copy): \(V^\pi\) for deterministic π and \(Q^\pi(s,a)\) Bellman equations.
Copy these:
- \(\sum_{t=0}^{\infty} a\gamma^t = \frac{a}{1-\gamma}\); r_t = c for t ≥ m gives \(\frac{c\,\gamma^m}{1-\gamma}\)
- \(Q_{k+1}(s,a) = R(s,a) + \gamma \sum_{s'} \Pr(s' \mid s,a) \max_{a'} Q_k(s',a')\); \(\pi^*(s) = \operatorname{argmax}_a Q^*(s,a)\)
- Stochastic π: \(V^\pi(s) = \sum_a \pi(a \mid s)\left[R(s,a) + \gamma \sum_{s'} \Pr(s' \mid s,a)\, V^\pi(s')\right]\)
- ε-greedy: \(P(\text{best}) = 1 - \varepsilon + \frac{\varepsilon}{k}\); regret \(L_T = \mathbb{E}\left[\sum_{t=1}^{T} (\mu^* - \mu(a_t))\right]\), \(\mu^* = \max_a \mu(a)\)
- UCB (idea only): \(a_t = \operatorname{argmax}_a \left[Q_t(a) + c\sqrt{\frac{\ln t}{N_t(a)}}\right]\); \(N_t(a) = 0\) means pull it first
- Q-learning (high level): \(Q(s,a) \leftarrow Q(s,a) + \alpha\left(R(s,a) + \gamma \max_{a'} Q(s',a') - Q(s,a)\right)\); needs no Pr

## Worked example
**(a)** Plan A: r_t = 1 for all t ≥ 0. Plan B: r_0 = r_1 = 0, r_t = 4 for t ≥ 2. When is B at least as good?
\(A = \frac{1}{1-\gamma}\). \(B = \frac{4\gamma^2}{1-\gamma}\). \(B \ge A \iff 4\gamma^2 \ge 1 \iff \gamma \ge \frac{1}{2}\). Answer γ ∈ [1/2, 1).
Check: γ = 1/2 gives A = B = 2. γ = 0.9 gives A = 10, B = 32.4.

**(b)** States s1, s2, s3. Actions stay, right. γ = 1/2.

| s | a | R(s,a) | next state |
|---|---|---|---|
| s1 | stay | 1 | s1 |
| s1 | right | 0 | s2 |
| s2 | stay | 0 | s2 |
| s2 | right | 5 | s3 w.p. 0.8, s2 w.p. 0.2 |
| s3 | either | 0 | s3 |

π = right everywhere. V(s3) = 0.
\(V(s_2) = 5 + \frac{1}{2}(0.8 \cdot 0 + 0.2\,V(s_2)) \Rightarrow 0.9\,V(s_2) = 5 \Rightarrow V(s_2) = \frac{50}{9} \approx 5.556\).
\(V(s_1) = 0 + \frac{1}{2} V(s_2) = \frac{25}{9} \approx 2.778\).
\(Q(s_1, \text{stay}) = 1 + \frac{1}{2} V(s_1) = \frac{43}{18} \approx 2.389 < Q(s_1, \text{right}) = \frac{25}{9}\). \(Q(s_2, \text{stay}) = 0 + \frac{1}{2} \cdot \frac{50}{9} = \frac{25}{9}\).

**(c)** Two value-iteration steps from Q_0 = 0.

| (s,a) | \(Q_1 = R\) | \(Q_2\) |
|---|---|---|
| s1, stay | 1 | \(1 + \frac{1}{2}\max(1,0) = \frac{3}{2}\) |
| s1, right | 0 | \(0 + \frac{1}{2}\max(0,5) = \frac{5}{2}\) |
| s2, stay | 0 | \(0 + \frac{1}{2} \cdot 5 = \frac{5}{2}\) |
| s2, right | 5 | \(5 + \frac{1}{2}(0.8 \cdot 0 + 0.2 \cdot 5) = \frac{11}{2}\) |
| s3, either | 0 | 0 |

Greedy policy from \(Q_2\): right in s1 and s2.

**(d)** 3 arms, true means μ = (3, 4, 1). History (arm, reward): (1,2), (2,5), (3,1), (2,2), (1,4), (1,3).
\(Q_7 = (\frac{9}{3}, \frac{7}{2}, 1) = (3, 3.5, 1)\). Greedy picks arm 2.
ε = 0.3: P(arm 2) = 0.7 + 0.1 = 0.8, P(arm 1) = P(arm 3) = 0.1.
Regret so far, μ* = 4: (1 + 0 + 3 + 0 + 1 + 1) = 6.

## Traps (true/false)
1. With γ = 0 the agent only cares about the immediate reward. **True.** Every term after r_0 is multiplied by 0.
2. Value iteration can be run without knowing \(\Pr(s' \mid s,a)\). **False.** It needs the model; Q-learning is the model-free version.
3. \(Q^\pi(s,a)\) is only defined for a = π(s). **False.** It is defined for every a: take a once, then follow π.
4. Total regret can be negative. **False.** \(\mu^* \ge \mu(a_t)\) every step, so each term is ≥ 0.
5. In UCB, an arm not pulled for a long time gets a growing bonus. **True.** ln t grows while \(N_t(a)\) stays fixed.
6. If rewards have zero variance, greedy can do as well as ε-greedy. **True.** One pull gives the exact mean, so little exploration is needed (Discussion 14).

## Your turn
**(a)** Plan A: r_0 = 3, r_t = 1 for t ≥ 1. Plan B: r_0 = r_1 = 0, r_t = 5 for t ≥ 2. Find both returns and the range of γ ∈ (0,1) where B is at least as good.
**(b)** γ = 0.8. States A, B, C. Actions left, right.
A-left: reward 2, stay in A. A-right: reward 0, go to B. B-left: reward 0, go to A. B-right: reward 6, go to C w.p. ½ or stay in B w.p. ½. C: absorbing, reward 0.
π = right everywhere. Find \(V^\pi(A)\), \(V^\pi(B)\), \(Q^\pi(A, \text{left})\). Is π greedy with respect to \(Q^\pi\) at A?
**(c)** From \(Q_0 = 0\), compute \(Q_2\) for all four non-C pairs.
**(d)** 4 arms, true means μ = (1, 2, 1.5, 2.5). History: (1,1), (2,0), (3,2), (3,0), (2,3), (1,0), (2,3). Find \(Q_8\) for all arms (unpulled = 0), the greedy arm, P(each arm) under ε-greedy with ε = 0.2, and the regret so far.

Send me your answer and I will check it.

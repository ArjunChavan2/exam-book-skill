# Brief: give every sum an explicit loop variable (lesson NN)

The student finds sums like \(\sum x\), \(\sum q \ln(q/p)\), \(-\sum p \log_2 p\) hard to read: it's unclear what is being looped over. Rewrite **every** sum in lesson NN's files so the loop variable is explicit.

Files (only these): `<LESSONS_DIR>/NN-*.md`, `<LESSONS_DIR>/keys/NN-*-key.md`, `<BOOK_DIR>/ex/NN.json` (all string fields: q, why, hints, steps, model, t, options o, labels f[].l).

## How
- Inside math: `\sum x` → `\sum_{i=1}^{n} x_i`; `\sum p \log_2 p` → `\sum_{k} p_k \log_2 p_k`; `\sum q \ln(q/p)` → `\sum_{i} q_i \ln(q_i/p_i)`; `\sum \lVert x - \mu^{(j)} \rVert^2` → `\sum_{i:\,c_i = j} \lVert x^{(i)} - \mu^{(j)} \rVert^2` (use the lesson's own notation for data points, e.g. \(x^{(i)}\)). Subscript the summed quantities too, so the index visibly pairs things up.
- Plain-text Σ (outside math): same idea, e.g. `Σx` → `\(\sum_{i} x_i\)` (put it in math) or keep plain but indexed if it's a bare symbol in prose.
- Pick the natural index: i for data points, k for classes/outcomes/clusters, t for time steps, j for features/clusters as the lesson already uses. Use the range when it's known (1..n, 1..3, t = 0..∞).
- The first time a sum appears in a question, hint or insight (per item), add a short gloss if the index isn't obvious: "where \(i\) runs over the 5 tosses" / "\(k\) runs over the classes". Don't add glosses to every repeat.
- Already-indexed sums (`\sum_{...}`) stay as they are. Products `\prod` with no index: same treatment.
- Never change any number, answer, option order, tolerance or meaning. Edit JSON with Python (json.load / json.dump(..., indent=1, ensure_ascii=False)), raw strings for LaTeX. In markdown tables never put `|` inside math (use `\mid`).

## Checks (both must pass)
```
python3 <KIT>/validate.py <BOOK_DIR> NN
node <KIT>/checktex.js <LESSONS_DIR> <BOOK_DIR> NN <BACKUP_DIR>
```
Then confirm no un-indexed sum is left: `python3 -c` that searches the three files for the regex `\\sum(?![_a-zA-Z])|\\prod(?![_a-zA-Z])` and plain `Σ` not followed by `_` or a subscript, and prints 0.

Report in 3 lines: sums rewritten, checker outputs, the leftover count (must be 0).

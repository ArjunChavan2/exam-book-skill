# Brief: typeset the formulas of one lesson with KaTeX

The book page now renders math with KaTeX:
- display: `$$ ... $$` (own line, centred)
- inline: `\( ... \)`
- a single `$` stays literal (used for money, e.g. "$10"), so never use `$...$`.

The student asked for **formulas only**. Typeset real formulas: anything with a fraction, sum/product, argmax/argmin, expectation, log of an expression, a probability expression with conditioning, KL, a Gaussian density, Bellman equations, update rules, vectors with bars/hats, subscripted or superscripted expressions, or a multi-term equation. **Leave bare symbols and simple values as plain text** (θ, x², k = 3, P = 0.4, "n_j" in a sentence is fine as plain text if it is just a name). When in doubt in a sentence, plain text. Formulas that stand alone on their own line (or are the centrepiece of a step) become `$$...$$`; formulas inside a sentence become `\(...\)`.

## Files for lesson NN (only these)
- `<LESSONS_DIR>/NN-*.md` (the lesson notes)
- `<LESSONS_DIR>/keys/NN-*-key.md` (worked solution)
- `<BOOK_DIR>/ex/NN.json`: every string field: `q`, `why`, `hint`, `model`, `t` (h and insight), option strings `o`, and field labels `f[].l`.

## Hard rules
1. Change wording **only** to typeset math. Same meaning, same numbers, same order, same structure.
2. Never change any answer: numeric `a`, `tol`, `dp`, option order or count, `m` answer index, `t` accepted answers (strings in `a` for kind t), `k`. The checker fails if you do.
3. Edit the JSON with Python: `json.load`, change strings, `json.dump(..., indent=1, ensure_ascii=False)`. Never hand-edit escaped backslashes. In Python use raw strings `r"\frac{a}{b}"`.
4. Inside markdown **tables**, never put `|` inside math: use `\mid` for conditioning and `\lVert x \rVert` for norms. Outside tables, `\mid` is still preferred for "given".
5. Use plain KaTeX: `\frac`, `\sum_{i=1}^{n}`, `\prod`, `\log_2`, `\ln`, `\bar{\theta}`, `\hat{\mu}`, `\mathbb{E}`, `\operatorname{argmax}`, `\mathcal{N}`, `\mathrm{KL}`, `\gamma`, `\left( \right)`. No macros, no `\newcommand`, no `align` (use `aligned` inside `$$`).
6. Labels `f[].l` are short; typeset them inline only if they are formulas (e.g. `\(H(Y \mid S)\)`), otherwise keep plain.
7. Don't touch any other lesson's files.

## Check (must both pass before you finish)
```
python3 <KIT>/validate.py <BOOK_DIR> NN
node <KIT>/checktex.js <LESSONS_DIR> <BOOK_DIR> NN <BACKUP_DIR>
```
`checktex.js` renders every formula in KaTeX (strict) and fails on unclosed delimiters or any changed answer/value.

Report in 3 lines: how many formulas, checker outputs, anything you left plain on purpose.

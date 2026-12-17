# Brief: hint ladder + full solution for every step of one lesson

The student said: when stuck, **"I don't know where to start"** and **"the reveal is too short."** Fix both for lesson NN.

For **every** item of kind `n`, `m` or `t` in both `discover` and `items` of `<BOOK_DIR>/ex/NN.json`, add:

```json
"hints": ["<hint 1>", "<hint 2>", "<hint 3>"],
"steps": "<full step-by-step solution, markdown>"
```
and **delete** the old single `"hint"` key (fold anything useful from it into the ladder). Skip kinds `h`, `insight`, `s`.

## The ladder (each hint goes further than the last)
1. **Where to start.** Name the idea or tool in plain words and say the literal first move. Example: "This is Bayes' rule. Start by writing the numerator: the chance of the evidence under oven A times the prior for A." No numbers computed yet.
2. **Set it up.** Write the formula with *this problem's* numbers plugged in, not evaluated. Example: \(\frac{0.6 \cdot e^{-0.5}}{0.6 \cdot e^{-0.5} + 0.4 \cdot e^{-4.5}}\). For multiple choice: say what to check in each option.
3. **Almost done.** Do the computation up to the last single operation and leave one blank, e.g. "\(= \frac{0.3639}{0.3639 + 0.0044} = \ ?\)". For multiple choice: rule out all but two options and say why; for text answers: give the first letter or the category.

## The full solution (`steps`)
- Numbered steps. One idea or one arithmetic operation per step. Show **every** intermediate value; never skip "simplifies to".
- Start with the method in one sentence ("Use Bayes' rule because …").
- End with `**Answer:** …` giving the value rounded the way the input box asks: 2 decimals, or 3 significant figures when |answer| < 0.1 (or exact form). For multiple choice, say why each wrong option is wrong in one line each.
- Multi-field items: solve every field, in order.
- Compute everything in Python. Assert that the final value in `steps` matches each field's `a` within the field's rounding before you write the file.

## Rules
1. Never change `q`, `why`, answers (`a`, `f`, `tol`, `dp`), options or their order, `k`, or any other existing key. Only add `hints`/`steps` and remove `hint`.
2. Discovery steps: the hints may name the needed idea (the student is stuck), but don't jump ahead to later steps' results.
3. Math: KaTeX, formulas only: `$$...$$` display, `\(...\)` inline, never single `$...$` (a single `$` is literal money). Use `\mid` for "given". Plain symbols like θ or x_j may stay plain.
4. Short plain sentences. No "simply", "clearly", "just".
5. Edit with Python: `json.load` → add keys → `json.dump(data, f, indent=1, ensure_ascii=False)`. Use raw strings for LaTeX.
6. Touch only `<BOOK_DIR>/ex/NN.json`.

## Checks (both must pass)
```
python3 <KIT>/validate.py <BOOK_DIR> NN
node <KIT>/checktex.js <LESSONS_DIR> <BOOK_DIR> NN <BACKUP_DIR>
```
Report in 3 lines: number of ladders written, checker outputs, anything odd.

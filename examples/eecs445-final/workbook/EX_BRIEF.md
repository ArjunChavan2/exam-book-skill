# Brief: interactive exercises for one lesson (EECS 445 final)

Write `~/Documents/StudySuite-data/eecs445/final-lessons/workbook/ex/NN.json` for your lesson NN.
Read your lesson `final-lessons/NN-*.md` and key `final-lessons/keys/NN-*-key.md` first.
The student must CALCULATE or DECIDE every answer; the page checks it. The lesson's Idea/Recipe/Formulas/Worked example stay visible above; everything from `## Traps` down is replaced by your items.

## Schema
{"items":[ ITEM, ... ]}   12-20 items, in this order:
1. A few drills (3-6) that rehearse single recipe steps with fresh small numbers (e.g. one entropy, one alpha, one distance, one derivative value).
2. `{"k":"h","t":"## Traps"}` then each Trap from the lesson as an "m" item with options ["True","False"] (rewrite slightly if needed; answer must not be shown in the prompt).
3. `{"k":"h","t":"## Your turn\n\n<the full problem statement from the lesson, markdown>"}` then the Your turn broken into steps, one item per intermediate result in the key, ending with the final answers.

Kinds (all text fields are markdown; use plain Unicode math, no LaTeX):
- {"k":"h","t":"..."}                         header / problem statement, not scored
- {"k":"n","q":"...","f":[{"l":"label","a":0.6931,"tol":0.001}, ...],"hint":"...","why":"..."}
    numeric fields. Student may type fractions or expressions: + - * / ^ ( ), sqrt(), ln(), log2(), log(), exp(), e, pi. `a` is a JSON number. tol is absolute; default 1e-3 if omitted (use bigger for rounded values). One item may have several fields (e.g. a vector).
- {"k":"m","q":"...","o":["opt1","opt2",...],"a":INDEX,"hint":"...","why":"..."}  one correct option
- {"k":"t","q":"...","a":["accepted","forms"],"hint":"...","why":"..."}  short text answer (a word, a feature name, a node set like "X2,X5"); compared lowercase with spaces removed. List every reasonable form.
- {"k":"s","q":"...","model":"model answer markdown","why":"..."}  derivation/proof done on paper; student reveals the model answer and self-marks. Use ONLY for proofs/derivations that cannot be checked numerically. If a symbolic result can be checked, check it numerically instead (e.g. "evaluate your MLE formula for data {1,2,3}", "evaluate your kernel at x=(1,2), z=(3,-1)").

`hint`: a nudge, no answer. `why`: the full reasoning with the answer, shown after the check.

## Correctness (mandatory)
Every numeric `a` and every MCQ/text answer must be computed by Python you run (scratch dir /private/tmp/claude-501/s/587694068615/scratchpad). Your-turn answers must agree with the key file; if the key is wrong, say so in your report and do NOT edit the key.
Then validate: `python3 ~/Documents/StudySuite-data/_exam-book-kit/validate.py ~/Documents/StudySuite-data/eecs445/final-lessons/workbook NN` must print OK.

## Do not
Edit any other file. Do not reuse Sample Final problems.

## Report (short): path, item count by kind, any key disagreement.

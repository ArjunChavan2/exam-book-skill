# Brief: discovery section for one lesson (EECS 445 final, Thu Dec 17)

The student wants WORKBOOK problems, not textbook problems: they must discover each idea themselves.
Add a `"discover"` array to `~/Documents/StudySuite-data/eecs445/final-lessons/workbook/ex/NN.json`, keeping the existing `"items"` array exactly as it is.
Read the lesson `final-lessons/NN-*.md`, its key, the existing ex/NN.json, and the item schema in `workbook/EX_BRIEF.md` first.

## How the page uses it
- The lesson's notes (Idea, Recipe, Formulas, Worked example) are LOCKED until the student finishes `discover`.
- Steps appear ONE AT A TIME: the next step shows only after the current scored step is correct (or revealed).
- So the discover sequence must never rely on the notes. Everything the student needs is in the steps.

## Design rules
- 9-16 steps. Start with a concrete puzzle BEFORE any rule or formula: a tiny dataset, a game, a bet, a picture in words. Ask what they would do or predict.
- Then make them compute small cases by hand, compare, and notice the pattern (a "what do you notice?" MCQ, or "which is bigger?").
- After each discovered idea, add an insight step `{"k":"insight","t":"markdown"}` that NAMES what they just found and gives the formula in the class notation. 2-4 insights per lesson. Insights are not scored and appear as soon as the step before them is done.
- Build up to the lesson's recipe: by the end, the student has derived each recipe step themselves. The last insight summarises the recipe in 3-5 lines.
- Each scored step is small (one number or one choice). Hints nudge; `why` explains with the answer.
- Use fresh numbers, different from the lesson's worked example, Your turn, existing items, and the Sample Final.
- Allowed kinds: h, n, m, t, s (as in EX_BRIEF.md) plus insight. Prefer n and m. Plain Unicode math, no LaTeX.

## Correctness (mandatory)
Compute every answer in Python (scratch dir /private/tmp/claude-501/s/587694068615/scratchpad). Then
`python3 ~/Documents/StudySuite-data/_exam-book-kit/validate.py ~/Documents/StudySuite-data/eecs445/final-lessons/workbook NN` must print OK.

## Do not
Edit any other file, or change `items`.

## Report (short): path, number of steps and insights, the ideas the student discovers in order.

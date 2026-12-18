# Exam book kit

Builds a "physical book" study workbook where you discover each idea yourself: a cover that opens to a contents spread, coloured index-tab dividers on the left/right page edges (passed lessons move to the left), one lesson per spread. Each lesson starts with a gated discovery on the left page (puzzle → small cases → pattern → insight, one step unlocks at a time); the notes and practice on the right page stay locked until the discovery is done. Then checked practice questions (numeric with fractions/expressions, multiple choice, short text, self-marked proofs). Progress is saved in the browser; a tab gets ✓ when all its questions are correct.

First used for EECS 445 F26 final: `../eecs445/final-lessons/` (lessons) and `../eecs445/final-lessons/workbook/` (book).

## Layout of one exam
```
<course>/final-lessons/          LESSONS_DIR
  NN-slug.md                     lessons (format: AGENT_BRIEF.md)
  keys/NN-slug-key.md            full worked solution to each "Your turn"
  workbook/                      BOOK_DIR
    book.json                    title, cover lines, tab labels, contents-page markdown (copy book.example.json)
    ex/NN.json                   {"discover": [...], "items": [...]} (schemas: DISCOVER_BRIEF.md, EX_BRIEF.md)
    index.html                   built page (publish this)
```

## Steps
1. Gather sources; extract text: `pdftotext -layout file.pdf out.txt` into a TEXT_DIR.
2. Find the official topic list (last lecture / review slide / Piazza). One lesson per exam question type, at most 10.
3. Fill the `<...>` in `AGENT_BRIEF.md`, save into LESSONS_DIR, run one agent per lesson in parallel.
4. Fill `EX_BRIEF.md`, save into BOOK_DIR, run one agent per lesson in parallel (practice items).
4b. Fill `DISCOVER_BRIEF.md`, save into BOOK_DIR, run one agent per lesson (discovery). Steps 4 and 4b can be one agent per lesson doing both.
4c. Add `00-recap.md` + `keys/00-recap-key.md` + `ex/00.json`: a discovery-style refresher of every prerequisite the lessons assume (one agent reads all lessons first).
4d. Typeset formulas: fill `TEX_BRIEF.md`, one agent per lesson; each must pass `node checktex.js LESSONS_DIR BOOK_DIR NN BACKUP_DIR` (back up the md/keys/ex first).
4e. Hint ladders: fill `HINT_BRIEF.md`, one agent per lesson. Every n/m/t step gets `hints` (3: where to start → setup → one blank left) and `steps` (full worked solution); `validate.py` requires them.
4f. Sum indices: every \sum/\prod/Σ names its loop variable (e.g. \sum_{i=1}^{n} x_i) with a gloss on first use; `SUM_BRIEF.md` fixes a lesson that lacks them.
5. Write `BOOK_DIR/book.json` (`short` needs one label per lesson, including the recap, keep labels ≤ 10 chars; `storage_key` unique per book).
6. `python3 validate.py BOOK_DIR` then `python3 build.py BOOK_DIR`.
7. Check in a browser (serve BOOK_DIR with `python3 -m http.server`); publish `index.html` as an artifact.

## Notes
- Math: `$$...$$` display, `\(...\)` inline (KaTeX 0.16.11); a single `$` stays literal. Plain `x_j` outside math becomes a subscript. The answer box shows a live typeset preview.
- Cheat sheet: `BOOK_DIR/cheatsheet.md` (markdown + math) shows as a floating "Cheat sheet" popup on 8.5×11 graph paper (Front, Back, then red "won't fit" pages); delete the file to hide the button. Start it empty and add to it as the student learns. If it overflows the Back, set `"sheet_px": 9.5` (or smaller) in book.json; the default is 12.5.
- Exam appendix: `BOOK_DIR/appendix.md` shows as an "Exam appendix" popup, so the sheet never repeats what the exam gives. No file, no button. Keep it out of public repos if it comes from a sample exam.
- "Copy what I missed" lists items that were ever wrong, revealed or hinted, marking later fixes "(fixed later)"; Reset clears it.
- Rounding: every numeric box says how far to round (2 dp, or 3 sig figs when |a| < 0.1; `dp` per field overrides) and accepts anything within half a unit of that place.
- Answers are typed as numbers or expressions: `7/3`, `1/2 ln 3`, `2sqrt(2)`, `e^-1`, `log2(3)`. Tolerance per field (`tol`, default 0.001).
- Everything from `## Traps` down in a lesson is replaced by the exercises, so traps are never shown with answers.
- Needs internet for fonts and the markdown library (marked 15.0.7 from cdnjs).

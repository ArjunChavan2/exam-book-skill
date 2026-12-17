# Brief for lesson-writing agents (<COURSE> <EXAM>, <DATE>)

Fill every <...> before handing this to agents. Save the filled copy as <LESSONS_DIR>/AGENT_BRIEF.md.

Write ONE lesson file per assigned topic in `<LESSONS_DIR>/`,
named `NN-slug.md` (number given to you), plus a key `keys/NN-slug-key.md`.

## Format: copy the style of `~/Documents/StudySuite-data/autorob/final-lessons/1-jacobian.md`. Read it first.
Sections, in order:
- `# Lesson NN: <topic>`
- `## Idea`: 2-4 plain sentences on the intuition.
- `## Recipe`: numbered steps for the exam's hand-computation question type.
- `## Formulas for the sheet`: exactly what belongs on the 1-page cheat sheet. Note which ones the exam appendix already gives (see the sample exam appendix, if any), so they need not be copied.
- `## Worked example`: a FRESH problem in the style of the sample exam / discussions / HW (do not copy a sample exam problem; the student sits that one timed). Show every step, tables for iterations.
- `## Traps (true/false)`: 4-6 T/F statements in the style of sample exam section 1, each with the answer and a one-line reason.
- `## Your turn`: one fresh problem. End with "Send me your answer and I will check it."
Short sentences, plain words. Under ~120 lines.

## Key file: full worked solution to "Your turn", final answers simplified to numbers.

## Correctness (mandatory)
Every number in the worked example and the key must be checked by running Python (python3 in scratch dir the session scratchpad dir). Use the class notation and conventions (check the slides and sample exam appendix: e.g. log base, tie-breaking, AdaBoost weight update form, EM update form).

## Sources
- Text dumps (math is sometimes garbled): `<TEXT_DIR>/*.txt` (make them with `pdftotext -layout`). grep these first.
- Original PDFs: `<SOURCE_DIR>/`. When math is garbled, Read the PDF with a small page range.
- Exam topics: <WHERE THE OFFICIAL TOPIC LIST IS>. Out of scope: <...>.

## Do not
- Do not edit files outside your own lesson + key.
- Do not paste large source text into your final report.

## Final report (short): file paths written, 1 line on what the exam question type is, any source ambiguity you hit.

# Brief for lesson-writing agents (EECS 445 final, Thu Dec 17 2026)

Write ONE lesson file per assigned topic in `~/Documents/StudySuite-data/eecs445/final-lessons/`,
named `NN-slug.md` (number given to you), plus a key `keys/NN-slug-key.md`.

## Format: copy the style of `~/Documents/StudySuite-data/autorob/final-lessons/1-jacobian.md`. Read it first.
Sections, in order:
- `# Lesson NN: <topic>`
- `## Idea`: 2-4 plain sentences on the intuition.
- `## Recipe`: numbered steps for the exam's hand-computation question type.
- `## Formulas for the sheet`: exactly what belongs on the 1-page cheat sheet. Note which ones the exam appendix already gives (see Sample Final appendix), so they need not be copied.
- `## Worked example`: a FRESH problem in the style of the Sample Final / discussions / HW (do not copy a Sample Final problem; the student sits that one timed). Show every step, tables for iterations.
- `## Traps (true/false)`: 4-6 T/F statements in the style of Sample Final section 1, each with the answer and a one-line reason.
- `## Your turn`: one fresh problem. End with "Send me your answer and I will check it."
Short sentences, plain words. Under ~120 lines.

## Key file: full worked solution to "Your turn", final answers simplified to numbers.

## Correctness (mandatory)
Every number in the worked example and the key must be checked by running Python (python3 in scratch dir /private/tmp/claude-501/s/587694068615/scratchpad). Use the class notation and conventions (check the slides and Sample Final appendix: e.g. log base, tie-breaking, AdaBoost weight update form, EM update form).

## Sources
- Text dumps (math is sometimes garbled): `~/Documents/StudySuite-data/eecs445/text/*.txt`. grep these first.
- Original PDFs: `~/Documents/EECS445-Final-Study/` (01-Exams, 02-Lecture-Slides, 03-Annotated-Slides, 04-Discussions, 05-Homework-Projects, 06-Midterm-Review). When math is garbled, Read the PDF with a small page range.
- Final topics: Lecture 26 slide "Final Exam Topics". Q-learning/PPO not expected in depth.

## Do not
- Do not edit files outside your own lesson + key.
- Do not paste large source text into your final report.

## Final report (short): file paths written, 1 line on what the exam question type is, any source ambiguity you hit.

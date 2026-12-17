# exam-book-skill

A Claude Code skill (`/exam-book`) and kit that turn a course's slides, discussions and homework into a "physical book" exam workbook. It has a cover, a contents page, and tabbed lesson spreads. Each lesson opens with gated discovery steps, then checked practice. Every step has a 3-hint ladder and a full solution, formulas are typeset with KaTeX, and a popup 8.5×11 graph-paper cheat sheet starts empty and gets built up as you study.

## Layout
- `skill/exam-book/SKILL.md`: the skill (order of work and checks).
- `kit/`: the template, `build.py`, `validate.py`, `checktex.js`, and the agent briefs. See `kit/README.md` for the full steps.
- `examples/eecs445-final/`: a finished book, the EECS 445 (ML) final. It has lessons, keys, `workbook/ex/*.json`, and the built `workbook/index.html`.

## Install
```
cp -R skill/exam-book ~/.claude/skills/
mkdir -p ~/Documents/StudySuite-data && cp -R kit ~/Documents/StudySuite-data/_exam-book-kit
```
Then in Claude Code, type `/exam-book` and point it at your course's sources folder.

## Build the example
```
python3 kit/validate.py examples/eecs445-final/workbook
python3 kit/build.py examples/eecs445-final/workbook
```
Needs Python 3 and Node (for `checktex.js`). The built page loads its fonts, marked and KaTeX from CDNs.

KaTeX (`kit/katex.min.js`) is MIT-licensed, © Khan Academy.

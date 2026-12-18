---
name: exam-book
description: Build a "physical book" exam workbook (cover, contents, tabbed lessons, gated discovery, checked practice with hint ladders, KaTeX math, popup graph-paper cheat sheet) from a course's sources and topic list, and publish it as an artifact. Use for "/exam-book", "make an exam workbook / study book / StudySuite for <course>", or any request to prep a whole exam the way the EECS 445 final was done.
---

# Exam book

Kit: `~/Documents/StudySuite-data/_exam-book-kit/`. Read its `README.md` first; it is the source of truth for the steps, file layout and checker commands. This skill is the order of work and the user's standing preferences.

## 1. Ask first (one AskUserQuestion, nothing built before the answers)
- Course and exam: name, date/time, length, room, what is allowed (cheat sheet? calculator? appendix?).
- Sources folder (slides, discussions, HW, sample/practice exams).
- Where the official topic list is (often the last lecture or a review slide).
- Anything to exclude, and whether a sample exam must stay unseen (it usually must: the student sits it timed).

## 2. Build (subagents are allowed and expected: one agent per lesson, in parallel)
Paths: `LESSONS_DIR = ~/Documents/StudySuite-data/<course>/final-lessons`, `BOOK_DIR = LESSONS_DIR/workbook`. Keep agent screenshots/PDF reading inside agents to keep context small.
1. Extract text from the sources (`pdftotext -layout`; vision for slides that are mostly figures).
2. One lesson per exam question type, at most 10, from the topic list. Agent brief: `AGENT_BRIEF.md`. Make it a workbook from the first draft: the student discovers each idea through gated steps and checked answers. Never ship textbook-style reading with exercises tacked on.
3. Practice + discovery per lesson: `EX_BRIEF.md` + `DISCOVER_BRIEF.md` (can be one agent per lesson). State the rounding in every numeric question ("round to 2 decimals"). For anything multi-round (boosting, EM, value iteration), include one fully worked table, round by round, before asking the student to do one.
4. Lesson 00 Recap of every prerequisite the lessons assume (one agent reads all lessons first).
5. Typeset formulas: `TEX_BRIEF.md` (formulas only). Back up md/keys/ex first; each lesson must pass `checktex.js` against the backup.
6. Hint ladders (build them in the first pass, not later): `HINT_BRIEF.md` (3 hints: where to start → setup with numbers → one blank left; plus full step-by-step solution).
7. Indexed sums: `SUM_BRIEF.md` (every Σ/∏ names its loop variable, gloss on first use).
8. `book.json` from `book.example.json` (unique `storage_key`, `short` labels ≤ 10 chars incl. Recap). Create an empty `cheatsheet.md` (just a title is fine) so the popup exists.
9. `python3 validate.py BOOK_DIR`, `node checktex.js ...` for every lesson, `python3 build.py BOOK_DIR`.

## 3. Verify before publishing (proof, not trust)
- Agents must check every number by running Python; spot-check anything that looks off yourself.
- Serve BOOK_DIR on 127.0.0.1, then in the browser: type every stored answer rounded to its stated dp, and confirm every tab scores full, gets ✓, 0 `.katex-error`, no raw `\(`/`$$`/`\frac` text, 0 console errors. Walk one hint ladder (1→2→3 → full solution).
- Publish `index.html` with publish_files (title "<COURSE> Final Exam Practice", icon "Book"). Stop the server you started.

## 4. Standing preferences (this user)
- Never reveal sample-exam answers or "Your turn" answers in chat; guide with questions instead.
- Ask when anything is ambiguous; don't pick defaults silently.
- Replies: verdict first, short, small tables, end with one next step or one question.
- Cheat sheet starts empty; add only what the user asks for, checking every formula renders, then rebuild and republish.
- Asked to add something: add it and show the changed line. Never just offer and leave it unadded.
- If the exam gives an appendix, put it in `appendix.md` (Exam appendix popup) on day one, so the sheet never repeats it.
- Handwritten sheet: flag when it passes about 80 formulas or needs `sheet_px` below 10; ask before adding more. Suggest freezing the sheet about 3 hours before the exam.
- Build the sheet from "Copy what I missed" (it keeps misses that were later fixed, marked "(fixed later)"); ask for it after each lesson.
- Chat math in plain Unicode, never LaTeX.
- Never push sample-exam content (including its appendix) to a public repo.
- Offer a study plan around the user's fixed times (wake ~9am, sleep ~1am) once the book is live.

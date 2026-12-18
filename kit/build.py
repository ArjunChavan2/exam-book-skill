# Usage: python3 build.py <book_dir>
# Reads <book_dir>/book.json, lessons NN-*.md (+ keys/NN-*-key.md) from lessons_dir, exercises <book_dir>/ex/NN.json;
# writes <book_dir>/index.html from the kit's template.html.
import json, pathlib, re, sys
KIT = pathlib.Path(__file__).parent
BOOK = pathlib.Path(sys.argv[1]).expanduser().resolve()
cfg = json.loads((BOOK / "book.json").read_text())
LES = (BOOK / cfg.get("lessons_dir", "..")).resolve()

tabs = []
for f in sorted(LES.glob("[0-9][0-9]-*.md")):
    md = f.read_text()
    key = (LES / "keys" / f"{f.stem}-key.md").read_text()
    title = re.sub(r"^# Lesson \d+:\s*", "", md.splitlines()[0])
    exf = BOOK / "ex" / f"{f.stem[:2]}.json"
    data = json.loads(exf.read_text()) if exf.exists() else {}
    tabs.append(dict(id=f"lesson-{f.stem[:2]}", n=f.stem[:2], t=title, md=md, key=key, ex=data.get("items"), dis=data.get("discover")))
assert tabs, f"no lessons in {LES}"
assert len(cfg["short"]) == len(tabs), f"book.json short has {len(cfg['short'])} labels for {len(tabs)} lessons"
assert len(tabs) <= 10, "tab column fits 10 lessons at most"

sheet = BOOK / "cheatsheet.md"  # optional popup cheat sheet; absent = no button
cfg["sheet"] = sheet.read_text() if sheet.exists() else None
appx = BOOK / "appendix.md"  # optional popup of the exam's given appendix
cfg["appendix"] = appx.read_text() if appx.exists() else None

safe = lambda o: json.dumps(o).replace("</", "<\\/")  # keep </script> inside strings from closing the tag
esc = lambda s: s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")
html = ((KIT / "template.html").read_text()
        .replace("__TITLE__", esc(cfg["title"])).replace("__SEARCH__", esc(cfg["search"]))
        .replace("__BOOK__", safe(cfg)).replace("__DATA__", safe(tabs)))
(BOOK / "index.html").write_text(html)
print("wrote", BOOK / "index.html", len(html), "bytes,", len(tabs), "lessons,", sum(t["ex"] is not None for t in tabs), "with exercises,", sum(t["dis"] is not None for t in tabs), "with discovery")

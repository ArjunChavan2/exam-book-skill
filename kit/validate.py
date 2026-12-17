# Usage: python3 validate.py <book_dir> [NN ...]. Checks <book_dir>/ex/NN.json against EX_BRIEF.md.
import json, pathlib, sys
BOOK = pathlib.Path(sys.argv[1]).expanduser()
def item(it, w):
    k = it.get("k")
    if k in ("h", "insight"): assert isinstance(it["t"], str) and it["t"], w; return
    if k == "n":
        assert it["q"] and it["f"], w
        for f in it["f"]: assert isinstance(f["a"], (int, float)) and not isinstance(f["a"], bool) and isinstance(f.get("l", ""), str), w
    elif k == "m": assert len(it["o"]) >= 2 and isinstance(it["a"], int) and 0 <= it["a"] < len(it["o"]), w
    elif k == "t": assert it["a"] and all(isinstance(a, str) and a.strip() for a in it["a"]), w
    elif k == "s": assert it["q"] and it["model"], w
    else: raise AssertionError(f"{w}: bad kind {k!r}")
    if k in "nmt": assert it.get("why"), f"{w}: needs why"
    if k in "nmt":  # hint ladder: idea -> setup -> computation with one blank; steps = full worked solution
        h = it.get("hints"); assert isinstance(h, list) and len(h) == 3 and all(isinstance(x, str) and x.strip() for x in h), f"{w}: needs hints = 3 strings"
        assert isinstance(it.get("steps"), str) and it["steps"].strip(), f"{w}: needs steps"

def check(n):
    p = BOOK / "ex" / f"{n}.json"
    data = json.loads(p.read_text())
    d = data.get("discover")
    if d is not None:
        assert 6 <= len(d) <= 22, f"discover has {len(d)} steps"
        for i, it in enumerate(d): item(it, f"discover {i}")
        assert sum(it["k"] == "insight" for it in d) >= 2, "discover needs 2+ insights"
        assert d[0]["k"] != "insight", "discover must start with a puzzle, not an insight"
    items = data["items"]
    assert 8 <= len(items) <= 30, f"{len(items)} items"
    for i, it in enumerate(items): item(it, f"item {i}")
    assert any(it["k"] == "h" and it["t"].startswith("## Your turn") for it in items), "missing Your turn header"
    return len(items)
for n in sys.argv[2:] or sorted(p.stem for p in (BOOK / "ex").glob("*.json")):
    print(n, check(n), "items OK")

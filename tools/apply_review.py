"""Apply accepted corrections and confirmations, then rebuild the mod file and the website data.

  python tools/apply_review.py fix ui_NewGame "Partida nova"      one corrected line
  python tools/apply_review.py fix-all ui_NewGame "Partida nova"  the same, in every line with that exact text
  python tools/apply_review.py ok ui_NewGame ui_Credits           lines a person confirmed as correct

It edits text/*.csv and docs/data/reviewed.json, then runs build_mod.py and build_site.py.
"""
import json, os, sys
import build_mod, build_site
from catala import ROOT, marks, read, tables, write

def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("fix", "fix-all", "ok"):
        sys.exit(__doc__)
    mode, rev_path = sys.argv[1], os.path.join(ROOT, "docs", "data", "reviewed.json")
    data = {t: read(t) for t in tables()}
    text = {k: x for rows in data.values() for k, x in rows}
    rev = {"ok": [], "fixed": []}
    if os.path.exists(rev_path):
        with open(rev_path, encoding="utf-8") as f:
            rev = json.load(f)
    ok, fixed = set(rev["ok"]), set(rev["fixed"])

    if mode == "ok":
        keys = [a.strip(",") for a in sys.argv[2:]]
        for k in keys:
            if k not in text: sys.exit(f"{k} is not in the mod")
        ok |= set(keys) - fixed
        print(f"{len(keys)} lines marked as confirmed")
    else:
        if len(sys.argv) != 4: sys.exit(__doc__)
        key, new = sys.argv[2], sys.argv[3]
        if key not in text: sys.exit(f"{key} is not in the mod")
        if "\n" in new or "\r" in new: sys.exit("the text must be one line (write a line break as \\n)")
        if not new.strip(): sys.exit("the text is empty")
        old = text[key]
        if marks(old) != marks(new):
            sys.exit(f"tags or variables differ:\n  old: {dict(marks(old))}\n  new: {dict(marks(new))}")
        hit = {k for k, x in text.items() if x == old} if mode == "fix-all" else {key}
        for t, rows in data.items():
            if any(k in hit for k, _ in rows):
                write(t, [(k, new if k in hit else x) for k, x in rows])
        fixed |= hit
        ok -= hit
        print(f"corrected {len(hit)} line(s)")

    with open(rev_path, "w", encoding="utf-8") as f:
        json.dump({"ok": sorted(ok), "fixed": sorted(fixed)}, f)
    build_mod.main()
    build_site.main()

if __name__ == "__main__":
    main()

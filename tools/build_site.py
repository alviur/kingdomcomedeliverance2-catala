"""Build the data files of the review website (docs/data) from text/*.csv.

  python tools/build_site.py

Run it again after changing the text.
"""
import glob, json, os
from catala import ROOT, read, tables

DIALOGUE = {"text_ui_dialog", "text_ui_tutorials"}
PART = 6000

def main():
    out = os.path.join(ROOT, "docs", "data")
    os.makedirs(out, exist_ok=True)
    rows = [[k, t, 0 if table in DIALOGUE else 1] for table in tables() for k, t in read(table)]   # 1 = interface
    for old in glob.glob(os.path.join(out, "part-*.json")):
        os.remove(old)
    parts = []
    for n, i in enumerate(range(0, len(rows), PART)):
        parts.append(f"part-{n:02d}.json")
        with open(os.path.join(out, parts[-1]), "w", encoding="utf-8") as f:
            json.dump(rows[i:i + PART], f, ensure_ascii=False, separators=(",", ":"))
    with open(os.path.join(out, "meta.json"), "w", encoding="utf-8") as f:
        json.dump({"total": len(rows), "parts": parts}, f)
    reviewed = os.path.join(out, "reviewed.json")
    if not os.path.exists(reviewed):          # keys confirmed as correct / corrected by a person
        with open(reviewed, "w", encoding="utf-8") as f:
            json.dump({"ok": [], "fixed": []}, f)
    print(f"{len(rows)} strings in {len(parts)} files -> {out}")

if __name__ == "__main__":
    main()

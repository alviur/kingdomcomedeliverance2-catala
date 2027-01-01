"""Write the Spanish text of YOUR copy of the game to original/*.csv, to compare it with text/*.csv.

  python tools/extract_original.py "C:\\...\\KingdomComeDeliverance2"

It only reads the game. original/ is in .gitignore: do not publish it, the text belongs to Warhorse Studios.
"""
import os, re, sys, zipfile
from catala import ROOT, from_xml

ROW = re.compile(r"<Row>(.*?)</Row>", re.S)
CELL = re.compile(r"<Cell>(.*?)</Cell>|<Cell\s*/>", re.S)

def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    out = os.path.join(ROOT, "original")
    os.makedirs(out, exist_ok=True)
    with zipfile.ZipFile(os.path.join(sys.argv[1], "Localization", "Spanish_xml.pak")) as z:
        for name in z.namelist():
            base = os.path.basename(name)
            if not base.endswith(".xml"):
                continue
            n = 0
            with open(os.path.join(out, base[:-4] + ".csv"), "w", encoding="utf-8", newline="\n") as f:
                for m in ROW.finditer(z.read(name).decode("utf-8-sig")):
                    cells = [c.group(1) or "" for c in CELL.finditer(m.group(1))]
                    f.write(f"{from_xml(cells[0])}|{from_xml(cells[2])}\n")
                    n += 1
            print(f"{base[:-4]:22s} {n:7d}")

if __name__ == "__main__":
    main()

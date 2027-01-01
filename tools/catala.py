"""Shared helpers: read and write the text/*.csv files (one `key|text` per line) and check markup."""
import glob, os, re
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXT = os.path.join(ROOT, "text")
MODID = "kcd_catala"                      # the game only accepts lowercase letters and underscore

def tables():
    return sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(TEXT, "*.csv")))

def read(table):
    """[(key, text)] of one table, in file order."""
    rows, seen = [], set()
    with open(os.path.join(TEXT, table + ".csv"), encoding="utf-8-sig", newline="") as f:
        for n, line in enumerate(f.read().replace("\r\n", "\n").split("\n"), 1):
            if not line:
                continue
            if "|" not in line:
                raise SystemExit(f"text/{table}.csv line {n}: expected key|text")
            key, text = line.split("|", 1)
            if key in seen:
                raise SystemExit(f"text/{table}.csv line {n}: key {key} appears twice")
            if not text.strip():
                raise SystemExit(f"text/{table}.csv line {n}: empty text")
            seen.add(key)
            rows.append((key, text))
    return rows

def write(table, rows):
    with open(os.path.join(TEXT, table + ".csv"), "w", encoding="utf-8", newline="\n") as f:
        f.writelines(f"{k}|{t}\n" for k, t in rows)

def to_xml(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\\n", "\r\n")

def from_xml(raw):
    return (raw.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
               .replace("\r\n", "\\n").replace("\n", "\\n"))

TAGS = ("paragraph|br|BR|accent|strong|body|label|newpage|heading|p|head|subtitle|title|poem|inc|italic|h|headicon|"
        "img|imgicon|combo|years|td|light|tr|table|i|bimg")
MARK = re.compile(r"</?(?:%s)\b[^<>]*>|\$[A-Za-z_0-9~]+;?|%%[sdif0-9]|\{\d+\}|&[a-z]+;|[{}|]|\\n" % TAGS)

def marks(text):
    """Tags, variables and line breaks that a correction must keep. (<sospir> and the like are normal text.)"""
    return Counter(MARK.findall(text))

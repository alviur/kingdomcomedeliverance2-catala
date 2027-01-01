"""Build mod/kcd_catala/Localization/Spanish_xml.pak from text/*.csv.

  python tools/build_mod.py

The PAK is a plain zip with one patch table per text file, named <table>__kcd_catala.xml.
The game merges these tables over its own Spanish text, row by row.
"""
import os, zipfile
from catala import MODID, ROOT, read, tables, to_xml

def main():
    pak = os.path.join(ROOT, "mod", MODID, "Localization", "Spanish_xml.pak")
    os.makedirs(os.path.dirname(pak), exist_ok=True)
    data = {t: read(t) for t in tables()}          # read everything first, so an error never leaves half a PAK
    with zipfile.ZipFile(pak, "w", zipfile.ZIP_DEFLATED) as z:
        for table, rows in data.items():
            out = ["<Table>\r\n"]
            for key, text in rows:
                x = to_xml(text)
                key = key.replace("\\n", "\r\n")      # one of the game's own keys contains line breaks
                out.append(f"<Row><Cell>{key}</Cell><Cell>{x}</Cell><Cell>{x}</Cell></Row>\r\n")
            out.append("</Table>\r\n")
            info = zipfile.ZipInfo(f"{table}__{MODID}.xml", (2026, 12, 31, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, "".join(out).encode("utf-8"))
            print(f"{table:22s} {len(rows):7d}")
    print(f"{sum(map(len, data.values()))} strings -> {pak}")

if __name__ == "__main__":
    main()

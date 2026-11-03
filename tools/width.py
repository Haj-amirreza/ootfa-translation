"""سنجش تقریبی پهنای خط‌ها (حداکثر ۲۴۰px؛ NAME=۱۲۰px) با اطلس Vazirmatn خصوصی.

python3 tools/width.py --catalog private/catalog.json --font-json private/font.json --zelda-src PATH [files...]
تقریبی است و جای fit رسمی موتور را نمی‌گیرد.
"""
import argparse, json, sys
from pathlib import Path

PAGE = {"BOX_BREAK", "BOX_BREAK_DELAYED", "FADE", "FADE2", "END"}


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--catalog", required=True); a.add_argument("--font-json", required=True)
    a.add_argument("--zelda-src", required=True); a.add_argument("--max", type=int, default=240)
    a.add_argument("files", nargs="+")
    o = a.parse_args()
    sys.path.insert(0, o.zelda_src)
    from ootfa.text import visual_line
    adv = {g["character"]: g["advance"] for g in json.load(open(o.font_json))["glyphs"]}
    cat = {e["id"]: e for e in json.load(open(o.catalog, encoding="utf-8"))["entries"]}
    bad = 0
    for f in o.files:
        for e in json.load(open(f, encoding="utf-8"))["entries"]:
            it = iter(e["texts"]); lines = [[0.0, ""]]
            for t in cat[e["id"]]["source_tokens"]:
                n = t.get("name")
                if t["type"] == "text":
                    lines[-1][1] += next(it)
                elif n == "NAME":
                    lines[-1][0] += 120
                elif n in {"NEWLINE"} | PAGE:
                    lines.append([0.0, ""])
            for i, (extra, s) in enumerate(lines):
                if not s.strip():
                    continue
                try:
                    w = extra + sum(adv.get(c, 9) for c in visual_line(s))
                except ValueError:
                    continue
                if w > o.max:
                    bad += 1
                    print(f"{e['id']} خط {i}: {w:.0f}px «{s}»")
    print("خط‌های پهن:", bad)


if __name__ == "__main__":
    main()

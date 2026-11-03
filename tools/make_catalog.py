"""ساخت کاتالوگ خصوصی مبدأ از ROM شخصی (خروجی هرگز commit نشود).

python3 tools/make_catalog.py --rom PATH/base-us-10.z64 --zelda-src PATH/ZELDA/src --out private/catalog.json
ROM: Ocarina of Time USA 1.0 (همان ROM پایهٔ مخزن ZELDA).
"""
import argparse, json, sys
from pathlib import Path

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--rom", required=True); a.add_argument("--zelda-src", required=True)
    a.add_argument("--out", default="private/catalog.json")
    o = a.parse_args()
    sys.path.insert(0, o.zelda_src)
    from ootfa.messages import export_catalog
    from ootfa.rom import extract_english_messages
    cat = export_catalog(extract_english_messages(Path(o.rom).read_bytes()))
    Path(o.out).parent.mkdir(exist_ok=True)
    Path(o.out).write_text(json.dumps(cat, ensure_ascii=False), encoding="utf-8")
    print("entries", len(cat["entries"]))

if __name__ == "__main__":
    main()

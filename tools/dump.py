"""چاپ خصوصی متن مبدأ یک بازه با شمارهٔ قطعه‌ها (خروجی را هرگز commit نکنید).

python3 tools/dump.py --catalog private/catalog.json 0x1040 0x105F > private/batch.txt
"""
import argparse, json

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--catalog", required=True)
    a.add_argument("start"); a.add_argument("end")
    o = a.parse_args()
    lo, hi = int(o.start, 16), int(o.end, 16)
    for e in json.load(open(o.catalog, encoding="utf-8"))["entries"]:
        if e.get("internal") or not lo <= int(e["id"], 16) <= hi:
            continue
        out, k = [], 0
        for t in e["source_tokens"]:
            if t["type"] == "text":
                out.append(f"«{k}:{t['text']}»".replace("\n", "⏎")); k += 1
            else:
                out.append(f"[{t.get('name') or t['type']}]")
        print(e["id"], "".join(out))

if __name__ == "__main__":
    main()

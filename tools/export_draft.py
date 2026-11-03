"""بازسازی پیش‌نویس قابل‌ویرایش از یک دسته + review (برای اصلاح دسته‌های موجود).

python3 tools/export_draft.py kokiri-1060-107f > private/d1060.json
سپس ویرایش و دوباره: python3 tools/new_batch.py --catalog private/catalog.json private/d1060.json
"""
import json, sys
from pathlib import Path

name = sys.argv[1]
b = json.loads(Path(f"translations/{name}.json").read_text(encoding="utf-8"))
rp = Path(f"reviews/{name}.review.json")
rv = {}
if rp.exists():
    r = json.loads(rp.read_text(encoding="utf-8"))
    for e in r.get("entries", []):
        rv[e["id"]] = e
out = {"name": name, "entries": {}}
for e in b["entries"]:
    x = rv.get(e["id"], {})
    m = {"profile": "profile_id", "speaker": "speaker_status", "evidence": "speaker_evidence_fa", "tone": "applied_tone_fa"}
    out["entries"][e["id"]] = {"texts": e["texts"], **{k: x[v] for k, v in m.items() if v in x}}
print(json.dumps(out, ensure_ascii=False, indent=1))

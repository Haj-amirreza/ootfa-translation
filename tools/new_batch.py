"""ساخت فایل دسته و review از پیش‌نویس فارسی.

ورودی (JSON): {"name": "kokiri-1040-105f", "entries": {"0x1040": {"texts": [...],
  "profile": "kokiri-villagers", "speaker": "ambiguous|inferred", "evidence": "...", "tone": "..."}}}
هش مبدأ و تعداد قطعه از کاتالوگ خصوصی گرفته و بررسی می‌شود.
"""
import argparse, hashlib, json, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POLICY = "Haj-amirreza/ootfa-helper@cb61ded3cafe9784c5122bc0a3f21c37a42ecf88"


def norm(t):
    return unicodedata.normalize("NFC", t).translate(str.maketrans({"ك": "ک", "ي": "ی"}))


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--catalog", required=True)
    a.add_argument("draft")
    o = a.parse_args()
    cat = {e["id"]: e for e in json.load(open(o.catalog, encoding="utf-8"))["entries"]}
    d = json.load(open(o.draft, encoding="utf-8"))
    entries, review = [], []
    for mid, v in sorted(d["entries"].items(), key=lambda kv: int(kv[0], 16)):
        src = cat[mid]
        n = sum(t["type"] == "text" for t in src["source_tokens"])
        texts = [norm(t) for t in v["texts"]]
        if len(texts) != n:
            raise SystemExit(f"{mid}: {len(texts)} قطعه، مبدأ {n}")
        entries.append({"id": mid, "source_sha256": src["source_sha256"], "texts": texts, "status": "draft"})
        review.append({"id": mid, "profile_id": v["profile"], "speaker_status": v.get("speaker", "inferred"),
                       "speaker_evidence_fa": v.get("evidence", ""), "applied_tone_fa": v.get("tone", ""),
                       "text_fragment_count": n, "status": "draft"})
    body = json.dumps({"format": "ootfa-translation-segments-v1", "entries": entries}, ensure_ascii=False, indent=2) + "\n"
    out = ROOT / "translations" / f"{d['name']}.json"
    out.write_text(body, encoding="utf-8")
    rev = {"format": "ootfa-retranslation-review-v1", "policy": POLICY,
           "translation_file": f"translations/{d['name']}.json",
           "translation_sha256": hashlib.sha256(body.encode()).hexdigest(),
           "scope_fa": d.get("scope_fa", ""), "terms_applied_fa": d.get("terms", []),
           "runtime_status_fa": "در ROM نیست؛ سنجش کادر و آزمون بازی انجام نشده.", "entries": review}
    (ROOT / "reviews").mkdir(exist_ok=True)
    (ROOT / "reviews" / f"{d['name']}.review.json").write_text(json.dumps(rev, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(out.name, len(entries))


if __name__ == "__main__":
    main()

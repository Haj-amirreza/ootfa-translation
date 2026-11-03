"""بررسی ساختار و واژه‌نامهٔ ترجمه‌ها.

بدون کاتالوگ: یکتایی شناسه، وضعیت draft، NFC، ک/ی فارسی، و شکل‌های قدیمیِ ممنوع.
با کاتالوگ خصوصی (--catalog): هش مبدأ و تعداد دقیق قطعه‌ها هم بررسی می‌شود.
--write-progress فهرست انجام‌شده/باقی‌مانده را در progress.json می‌نویسد (فقط شناسه).
"""
import argparse, glob, json, re, sys, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FORMAT = "ootfa-translation-segments-v1"
# شکل‌های قدیمی که واژه‌نامهٔ مصوب helper@cb61ded3 جایگزینشان کرده است.
BANNED = {
    "های‌رول": "هایرول", "کوکیری": "بیشه‌زادان / بیشهٔ بی‌خزان", "روپیه": "روپی",
    "درخت بزرگ دکو": "درخت کهن دکو", "جنگل گمشده": "بیشهٔ سرگردانی",
    "چمنزار مقدس": "حریم سپند بیشه", "تری‌فورس": "سه فروغ", "شمشیر برتر": "شمشیر برین",
    "سنگ روحانی": "گوهر روحانی", "حکیم": "فرزانه", "دکو اسکراب": "برگ‌پوزه",
    "اسکالتولا": "تارتن", "تکه قلب": "پارهٔ گوهر جان", "ظرف قلب": "گوهر جان",
    "فلاخن": "کمانچهٔ پریان", "بذر دکو": "هستهٔ دکو", "قلاب زنجیری": "قلاب‌انداز",
    "عدسی حقیقت": "چشم حقیقت", "کوزه جادو": "خمرهٔ جادو", "چکمه‌های شناور": "پاپوش بادپیما",
    "باد فاروره": "نسیم آرمیتا", "گانوندورف": "گانون‌دورف", "کوه مرگ": "کوهستان مرگ",
    "مزرعه لون‌لون": "چراگاه لون‌لون", "روستای کاکاریکو": "دهکدهٔ کاکاریکو",
    "طوفان": "توفان", "آواز": "نوا", "رائورو": "رائورا", "کائپورا": "کپورا گبورا",
    "پری بزرگ": "پری بانو", "سنگ سخنگو": "سنگ نجواگر", "قلعه گانون": "دژ گانون",
}
# A forbidden term must start as a word: «سپری بزرگ» contains the characters
# «پری بزرگ» but refers to a large shield, not a Great Fairy. Leave the right
# edge open so inflections such as «روپیه‌ای» are still reported.
TERM_RE = re.compile(r"(?<![\w\u200c])(?:" + "|".join(map(re.escape, sorted(BANNED, key=len, reverse=True))) + ")")


def load_batches():
    seen, files = {}, []
    for p in sorted((ROOT / "translations").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        if d.get("format") != FORMAT:
            continue
        files.append(p)
        for e in d["entries"]:
            if e["id"] in seen:
                raise SystemExit(f"شناسهٔ تکراری {e['id']} در {p.name} و {seen[e['id']][0]}")
            seen[e["id"]] = (p.name, e)
    return seen, files


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--catalog")
    a.add_argument("--write-progress", action="store_true")
    o = a.parse_args()
    seen, files = load_batches()
    errors, warns = [], []
    cat = None
    if o.catalog:
        cat = {e["id"]: e for e in json.load(open(o.catalog, encoding="utf-8"))["entries"] if not e.get("internal")}
    for mid, (fn, e) in seen.items():
        if e.get("status") != "draft":
            errors.append(f"{mid}: وضعیت باید draft بماند")
        for i, t in enumerate(e["texts"]):
            if unicodedata.normalize("NFC", t) != t:
                errors.append(f"{mid}#{i}: NFC نیست")
            if "ي" in t or "ك" in t:
                errors.append(f"{mid}#{i}: ی/ک عربی")
            for m in TERM_RE.finditer(t):
                warns.append(f"{mid}#{i} ({fn}): «{m.group()}» ← واژه‌نامه: «{BANNED[m.group()]}»")
        if cat is not None:
            src = cat.get(mid)
            if src is None:
                errors.append(f"{mid}: در کاتالوگ نیست"); continue
            if src["source_sha256"] != e["source_sha256"]:
                errors.append(f"{mid}: هش مبدأ فرق دارد")
            n = sum(t["type"] == "text" for t in src["source_tokens"])
            if n != len(e["texts"]):
                errors.append(f"{mid}: {len(e['texts'])} قطعه، مبدأ {n}")
    for w in warns:
        print("⚠️", w)
    for x in errors:
        print("❌", x)
    print(f"پیام‌ها: {len(seen)}، فایل‌ها: {len(files)}، خطا: {len(errors)}، هشدار واژه: {len(warns)}")
    if o.write_progress:
        if cat is None:
            raise SystemExit("--write-progress به --catalog نیاز دارد")
        done = sorted(seen, key=lambda x: int(x, 16))
        remaining = sorted(set(cat) - set(seen), key=lambda x: int(x, 16))
        prog = {"format": "ootfa-translation-progress-v1", "policy": "Haj-amirreza/ootfa-helper@cb61ded3",
                "target_messages": len(cat), "retranslated": len(done), "remaining": len(remaining),
                "batches": {p.name: sum(1 for v in seen.values() if v[0] == p.name) for p in files},
                "completed_message_ids": done, "remaining_message_ids": remaining,
                "human_approved": False, "fit_checked": False, "in_rom": False}
        (ROOT / "progress.json").write_text(json.dumps(prog, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()

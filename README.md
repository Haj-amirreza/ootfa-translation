# ootfa-translation — ترجمهٔ بازنویسی‌شدهٔ فارسی Ocarina of Time

این مخزن بازترجمهٔ کامل پیام‌های بازی (هدف: ۲۱۱۴ پیام) را طبق سیاست تأییدشدهٔ
`Haj-amirreza/ootfa-helper@cb61ded3` (واژه‌نامهٔ ۱۵۶ ردیفی + پروفایل‌های لحن) نگه می‌دارد.

- مخزن `ZELDA` تغییر داده نشده است؛ این مخزن جداگانه است.
- چهار دستهٔ اول (`kokiri-1000-101f`، `kokiri-1020-103f`، `time-ocarina-feedback`،
  `items-feedback-0030-004f`) کپی کار Codex از `ZELDA@4e01c4db` هستند.
- **هیچ ROM، متن انگلیسی یا دادهٔ استخراج‌شده از بازی در این مخزن نیست.**
  فایل‌ها فقط شناسهٔ پیام، هش منبع و متن فارسی دارند.

## ساختار
- `translations/*.json` — دسته‌های ترجمه (segmentهای فارسی به ترتیب منبع).
- `reviews/*.review.json` — پروفایل، گوینده و لحن هر پیام.
- `progress.json` — شمارش پیشرفت (فقط شناسه‌ها).
- `tools/` — `dump.py`، `new_batch.py`، `check.py`، `width.py`.
- `private/` — کاتالوگ و فونت خصوصی؛ هرگز commit نشود.

## روند کار
1. `dump.py` برای بازهٔ بعدی ← پیش‌نویس در `private/`.
2. `new_batch.py --catalog private/catalog.json private/dXXXX.json`
3. `check.py --catalog private/catalog.json --write-progress` (۰ خطا، ۰ هشدار واژه)
4. `width.py ...` (هر خط ≤ ۲۴۰px؛ NAME = ۱۲۰px)
5. commit هر دسته جداگانه.

## مشکلات باز
- `0x0030` خط ۳ (۲۷۰px) و `0x100D` خط ۱ (۲۴۴px) از دسته‌های Codex پهن‌اند.
- همهٔ ترجمه‌ها پیش‌نویس‌اند و بازبینی انسانی و تست درون بازی لازم دارند.

## آخرین ذخیرهٔ کار

پوشش پیش‌نویس 1858/2114؛ 256 باقی. ادامه باحداکثر۳عامل مجاز شده است. وضعیت صف در pending/session5x/index.json و دستورها در HANDOFF.md است.
همه متن‌ها draft و خارج ازROMاند؛ اعتبار ساختاری، تأیید انسانی/معنا/fit/بازی را جایگزین نمی‌کند.

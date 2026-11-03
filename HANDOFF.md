# HANDOFF — دستور دقیق برای بخش بعدی (به‌روزرسانی در پایان هر دسته)

> این فایل در پایان **هر** دسته به‌روز می‌شود. قبل از هر کاری آن را کامل بخوان.
> آخرین به‌روزرسانی: پس از دستهٔ `ranch-2040-205f` (۳۸۱ از ۲۱۱۴ پیام).

## ۰. قوانین قطعی
1. **مخزن `Haj-amirreza/ZELDA` را به هیچ وجه تغییر نده** (نه commit، نه branch، نه PR، نه issue). فقط خواندن مجاز است.
2. همهٔ کارها فقط در همین مخزن `Haj-amirreza/ootfa-translation` شاخهٔ `main` ذخیره شود؛ **هر دسته = یک commit** شامل:
   `translations/<name>.json` + `reviews/<name>.review.json` + `progress.json` + همین `HANDOFF.md` به‌روزشده.
3. ROM، متن انگلیسی، dump مبدأ و پوشهٔ `private/` هرگز commit نشود.
4. مرجع واژه و لحن: `Haj-amirreza/ootfa-helper@cb61ded3cafe9784c5122bc0a3f21c37a42ecf88`
   - واژه‌نامه: `guides/fa-localization/terminology/` (۱۵۶ ردیف مصوب)
   - لحن‌ها: `guides/fa-localization/character-voices/<profile>.txt|json|md` و `voice-defaults-remaining.md`
   - همین نسخه در ZELDA هم vendored است: `translation-policy/helper-cb61ded3/` (فقط خواندن).

## ۱. آماده‌سازی محیط (یک بار در هر نشست)
```
git clone https://github.com/Haj-amirreza/ootfa-translation && cd ootfa-translation
git clone https://github.com/Haj-amirreza/ZELDA ../ZELDA   # فقط خواندن؛ برای src/ootfa
mkdir -p private
python3 tools/make_catalog.py --rom /path/base-us-10.z64 --zelda-src ../ZELDA/src --out private/catalog.json
```
- `private/font.json`: متادیتای فونت ۱۲px فارسی ساخته‌شده با ابزار فونت ZELDA (فهرست `glyphs` با `character` و `advance`). اگر نداری، `width.py` را اجرا نکن و در HANDOFF بنویس «سنجش عرض انجام نشد».
- آزمون سلامت: `python3 tools/check.py --catalog private/catalog.json` باید `خطا: 0، هشدار واژه: 0` بدهد.

## ۲. روند دقیق هر دسته
1. بازهٔ بعدی را از `progress.json → remaining_message_ids` بردار (ترتیب صعودی، ۲۰ تا ۴۰ پیام، ترجیحاً یک صحنه/منطقه).
2. `python3 tools/dump.py --catalog private/catalog.json 0xAAAA 0xBBBB > private/bAAAA.txt`
   خروجی: هر قطعهٔ متن به شکل `«k:text»` و کدهای کنترلی `[NAME] [COLOR] [NEWLINE] [BOX_BREAK] ...`.
3. پیش‌نویس `private/dAAAA.json` بنویس:
   ```json
   {"name":"<area>-aaaa-bbbb","entries":{"0xAAAA":{"texts":["قطعه ۰","قطعه ۱"],
    "profile":"<voice profile id>","speaker":"<نام یا ambiguous>","evidence":"<دلیل تشخیص گوینده>","tone":"<لحن اعمال‌شده>"}}}
   ```
   - تعداد `texts` دقیقاً برابر تعداد قطعه‌های `«k:…»` مبدأ؛ ترتیب ثابت. قطعهٔ خالی `""` مجاز است.
   - متن رنگی (بین دو `[COLOR]`) باید همان اصطلاح رنگی را در فارسی داشته باشد.
   - `[NAME]` = نام بازیکن، عرض ۱۲۰px حساب می‌شود؛ فاصله‌های کنار آن را درست بگذار (`"اگه "`, `" برگشت، "`).
   - `[NEWLINE]` یعنی خط جدید: قطعهٔ بعد از آن اول خط بعد است.
4. `python3 tools/new_batch.py --catalog private/catalog.json private/dAAAA.json` (فایل دسته + review را می‌سازد).
5. `python3 tools/check.py --catalog private/catalog.json --write-progress` → باید ۰ خطا و ۰ هشدار.
6. `python3 tools/width.py --catalog private/catalog.json --font-json private/font.json --zelda-src ../ZELDA/src translations/<name>.json` → هر خط ≤ ۲۴۰px. خط پهن را کوتاه کن (معنا را حفظ کن) و از گام ۴ تکرار کن.
7. HANDOFF.md را به‌روز کن (بخش ۴ و ۵) و commit/push کن.
8. برای اصلاح دستهٔ موجود: `python3 tools/export_draft.py <name> > private/dX.json` → ویرایش → گام ۴ به بعد.

## ۳. قواعد ترجمه (تصمیم‌های تاکنونی)
- فارسی نیمه‌محاوره‌ای روان؛ ک/ی فارسی؛ NFC؛ نیم‌فاصله (U+200C). فرم‌های مصوب دارای «ـهٔ» را تغییر نده.
- محتوا اضافه/حذف نکن؛ شوخی و احساس متن اصلی حفظ شود.
- **لحن‌ها**:
  - درخت کهن دکو (`great-deku-tree`): کهن و حماسی، فعل‌های رسمی («خویش»، «می‌گیرد»، «ایزدان»).
  - جوانهٔ درخت کهن دکو (`deku-tree-sprout`): ساده، کمی محاوره‌ای، روشن؛ عنوانش توصیفی است و هنوز مصوب نیست.
  - شیخ (`sheik`): فارسی نوشتاری، شاعرانه، موجز («بنواز»، «دگرگون»).
  - ساریا (`saria`): صمیمی و طبیعی، حتی در مقام فرزانه محاوره‌ای می‌ماند.
  - میدو (`mido`): کودکی حسود و طلبکار؛ بعد از هفت سال محتاط، کم‌حرف، وفادار به ساریا.
  - بیشه‌زادان (`kokiri-villagers`): بچه‌گانه و محاوره‌ای؛ لینک بزرگسال را «آقا» صدا می‌زنند.
  - گانون فانتوم / گانون‌دورف (`ganondorf`): رسمی و تهدیدآمیز.
- **اصطلاحات غیرواژه‌نامه که به کار رفته** (یکدست بماند): چوب دکو، سپر دکو، کمان، تیر، «آقا» (mister)،
  «آهنگ» برای song/melody عمومی (نام نواها طبق واژه‌نامه: نوای ساریا، خرام جنگل…)، «جوانهٔ درخت کهن دکو»،
  «چمنزار درخت کهن دکو» (Great Deku Tree's meadow)، «نسیم دلپذیر» (fair wind)، «لباس بیشه‌زادی»، «طلسم» (curse)،
  «جنگل» برای forest عمومی (Kokiri Forest = بیشهٔ بی‌خزان؛ Forest Temple = معبد جنگل)، «پسر جنگلی» (Malon: Fairy Boy).
- **افزوده در deku-1080-109f**: goddess = «الهه» (هرگز ایزد/ایزدبانو؛ gods = «الهه‌ها»)، golden goddesses = «الهه‌های زرین»،
  sacred triangles = «سه‌گوش‌های مقدس» (فقط در افسانه؛ نام Triforce = سه فروغ)، Queen Gohma = «گوما، ملکهٔ انگل‌ها» (Queenie = «ملکه‌جون»)،
  گزینه‌های بله/خیر درخت کهن دکو = «آری / نه»، اعداد با ارقام فارسی (۲ ۳ ۱)، master (برگ‌پوزه) = «ارباب»،
  boy without a fairy = «پسرِ بی‌پری»، backflips = «پشتک‌زدن»، Princess of Destiny = «شاهدخت سرنوشت».
- **افزوده در forest-10a0-10bf**: Deku Nuts = «گردوی دکو» (غیرواژه‌نامه)، قیمت‌ها «۵ عدد   ۲۰ روپی» + « فقط!»،
  OK/No way = «باشه / عمراً»، Cojiro = «کوجیرو»، old hag in the potion shop = «پیرزنِ داروفروشی»، nice guy = «آدم خوب / آقای خوب»،
  saw = «اره»، Ocarina (ساز عمومی) = «اوکارینا»، play (ocarina) = «زدن» در گفتار محاوره، «نواختن» در لحن رسمی.
- **افزوده در forest-10c0-10df**: Quest Status Subscreen = «منوی وضعیت مأموریت»، musical staff = «حامل نت»،
  Red/Green Potion = «معجون قرمز/سبز»، Bombs = «بمب»، Arrows = «تیر»، آوای جغد = «هوهو!»، «هوت هوت»؛
  wimp = «بزدل»، Abracadabra/Alakazam = «اجی مجی... لاترجی!!»، گزینه‌های تکرار کپورا = «بله / نه».
  **نکتهٔ فنی**: پسوند را به قطعهٔ رنگی نچسبان (مثل «روپی»+«ه») چون اتصال حروف در مرز کد رنگ می‌شکند؛ جمله را طوری بچین که قطعهٔ بعد با فاصله یا علامت شروع شود.
- **افزوده در ranch-guards-2000-201f**: Epona = «اپونا»، Epona's Song = «نوای اپونا»، Mr. Hero = «آقای قهرمان»،
  Keaton «کی... چیز»، obstacle course = «مسیر مانع»، Happy Mask Shop = «نقاب‌فروشی شادمان»، altar = «محراب»، آوای گاو «ماااع!»،
  خندهٔ نگهبان «ها ها ها» (هر «ها» در قطعهٔ جدا طبق کدهای QUICKTEXT مبدأ).
- **افزوده در masks-ingo-2020-203f**: «نقاب ۱۰ روپی‌ای» (هرگز «روپیه»؛ check.py هشدار می‌دهد)، Dampé the gravekeeper = «دامپه، گوربان»،
  Heart-Pounding Gravedigging Tour = «تور هیجان‌انگیز گورکَنی»، Z Targeting = «[Z] برای نشانه‌گیری»، great Ganondorf (از زبان اینگو) = «گانون‌دورف کبیر»،
  پیام‌های سیستمی معاملهٔ نقاب با پروفایل `narration` (محاوره‌ای ملایم «بیا بریم...»)، ابزار کمکی: `tools/count_segments.py private/dXXXX.json` همهٔ اختلاف تعداد قطعه‌ها را یکجا نشان می‌دهد
  (کد: شمارش `source_tokens` از نوع text در کاتالوگ در برابر `texts` پیش‌نویس).
- **افزوده در ranch-2040-205f**: خروپف Z Z Z = «خرررر»، Spiritual Stone of Fire = «گوهر روحانی آتش»، mother's song = «آهنگ مامانم»،
  مالون همیشه «آقای اینگو» می‌گوید؛ تالون = خواب‌آلود و تنبل ولی خوش‌قلب. هرگز از «ـ» (کشیده) برای چسباندن پسوند به قطعهٔ رنگی استفاده نکن.
- **اصطلاحات باز (تصمیم نگیر، علامت بزن)**: Market، Bazaar، لقب دارونیا، King of Thieves، Ice Arrows.

## ۴. وضعیت فعلی
| دسته | بازه | پیام | منبع |
|---|---|---|---|
| kokiri-1000-101f | 0x1000–0x101F | 32 | Codex (ZELDA@4e01c4db) |
| kokiri-1020-103f | 0x1020–0x103F | 32 | Codex |
| time-ocarina-feedback | پراکنده | 27 | Codex |
| items-feedback-0030-004f | 0x0030–0x004F | 34 | Codex |
| kokiri-1040-105f | 0x1040–0x105F | 32 | Notion AI |
| kokiri-1060-107f | 0x1060–0x107F | 32 | Notion AI |
| deku-1080-109f | 0x1080–0x109F | 32 | Notion AI |
| forest-10a0-10bf | 0x10A0–0x10BF | 32 | Notion AI |
| forest-10c0-10df | 0x10C0–0x10DF | 32 | Notion AI |
| ranch-guards-2000-201f | 0x2000–0x201F | 32 | Notion AI |
| masks-ingo-2020-203f | 0x2020–0x203F | 32 | Notion AI |
| ranch-2040-205f | 0x2040–0x205F | 32 | Notion AI |

جمع: **۳۸۱ / ۲۱۱۴** — باقی‌مانده ۱۷۳۳ (بازهٔ 0x10xx کامل شد) (فهرست کامل در `progress.json`).

## ۵. کار بعدی دقیق
1. دستهٔ بعدی: **0x2060 تا 0x207F**. سپس ادامهٔ 0x20xx به ترتیب.
   بعد از تمام‌شدن بازهٔ 0x10xx، به `0x0001–0x002F` و `0x0050…` (پیام‌های آیتم) برگرد.
2. موارد نیازمند بازبینی انسانی/تأیید گوینده:
   - `0x107D` «درخت کهن دکو... برگشتم!» — گوینده نامطمئن (احتمالاً ناوی در پایان بازی).
   - `0x1069` دژروانِ گانون (Phantom Ganon)؛ پروفایل مستقل ندارد، از `ganondorf` استفاده شد.
   - `0x108E` گوینده گانون‌دورف پس از شکست دژروان؛ «ghost» = «دژروان» (نه «شبح» که = Poe است).
   - گوینده‌های نامطمئن در forest-10a0-10bf: `0x10AF` (بازی هدف)، `0x10BC`، `0x10BD`، `0x10BE`–`0x10BF` (گروه نوازندهٔ بیشهٔ سرگردانی) — با صحنهٔ بازی تأیید شود.
   - **اصطلاحات موقت در ranch-guards-2000-201f (پس از تصمیم واژه‌نامه جایگزین شوند):**
     `0x2015`: Market = «بازار» / «بازار پایتخت هایرول»، Bazaar = «بازارچه»؛ `0x2000`: Evil King = «پادشاه شرور» (Great King of Evil باز است).
   - گوینده‌های نامطمئن: `0x200F`، `0x2017`، `0x2018`؛ نگهبان دروازهٔ کاکاریکو/کوهستان مرگ با پروفایل `death-mountain-gatekeeper`.
   - گوینده‌های نامطمئن در masks-ingo-2020-203f: `0x2025` (احتمالاً دامپه)، `0x202F` (احتمالاً گانون‌دورف).
   - گوینده‌های نامطمئن در ranch-2040-205f: `0x204D`، `0x204F` (احتمالاً ایمپا).
   - `0x109B` یادآور ترتیب «بیست‌وسه، بعدش یک!» برای ۲ ۳ ۱ — بازبینی شود.
   - `0x1070` جملهٔ نیمه‌تمام عمدی «ساریا... واقعاً... دوستش داشت...».
3. خط‌های پهن باز از دسته‌های Codex: `0x0030` خط ۳ (۲۷۰px)، `0x100D` خط ۱ (۲۴۳px) — با export_draft اصلاح شوند.
4. هیچ‌چیز هنوز در ROM تست نشده؛ `human_approved=0`.

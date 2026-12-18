# QGO blog translation brief

QGO (qgolife.com) is a queue-management product: customers scan a QR code, take a number on their own phone (no app download needed, works in the browser; there is also an Android app), and get alerted when their turn is near. No ticket machine, no paper tickets, 16 languages. The English blog articles were written by an SEO tool. We publish a native-quality version of every article in 15 more languages.

## Files
- English sources: `content/en/<slug>.json` (fields: slug, lang, title, description, html, pubDate, image, guid, source).
- Write each translation to `content/<lang>/<slug>.json` (create the folder), UTF-8, valid JSON, with exactly these fields:
  `{"slug": <same>, "lang": "<lang code below>", "title": ..., "description": ..., "html": ..., "pubDate": <copy exactly>, "image": <copy exactly>, "source": "soro", "translatedFrom": "en", "translatedAt": "<today's date, YYYY-MM-DD>"}`
- Write the file with a short Python script (json.dump(..., ensure_ascii=False, indent=1)) so escaping is always correct — do not hand-write JSON escapes.
- After writing a language, run `python3 tools/check_translation.py <lang>` from the repo root and fix anything marked FAIL. Every article you translated must print OK (pass the slug as a second argument to check just one).

## Call-to-action blocks
Every article (all languages, English included) contains two `<div class="qgo-cta …">` blocks that promote QGO. They are added automatically by `tools/build_index.py` from the copy in `tools/cta.py`. When translating, skip those blocks — do not translate or copy them; `check_translation.py` ignores them and `build_index.py` inserts the localized versions. To change the promo text or link, edit `tools/cta.py` and run `python3 tools/build_index.py`.

## Rules
1. Translate the meaning naturally for readers in that market — like a professional local copywriter, not word-for-word. Keep every fact; add nothing, drop nothing. No invented statistics, features or prices.
2. HTML: keep exactly the same tags in the same order (same number of <p>, <h2>, <ul>, <li>, <strong>, <a> …). Only the text between tags changes.
3. If the English article contains the link `https://qgolife.com/about`, it must point to the localized About page: zh-tw→about-zh, zh-hk→about-zh-hk, zh-cn→about-zh-cn, ja→about-ja, ko→about-ko, tl→about-tl, fr→about-fr, es→about-es, pt→about-pt, ru→about-ru, ar→about-ar, hi→about-hi, bn→about-bn, id→about-id, th→about-th (e.g. `https://qgolife.com/about-ja`). If it has no About link, do not add one. Keep any other links (such as `/blog/...`) unchanged.
4. Title: a natural, search-friendly headline in the target language that keeps the article's main keyword idea (e.g. "no app queue system" → the term local people would actually search for). Description: one sentence, max ~150 characters (CJK: max ~80 characters).
5. Keep the brand as "QGO". In Chinese you may write "QGO 叫號通" (zh-tw/zh-hk) or "QGO 叫号通" (zh-cn) the first time it appears in the body, "QGO" after that. Keep "QR code"-type terms as locals write them.
6. Do not translate the slug, pubDate or image.

## Quality bar (required — every translation must read as if written by a top local copywriter)
Every translation goes through two passes: **translate**, then **native-editor review** by a separate reviewer who did not write it. The reviewer reads the translation against the English and fixes it in place. Checklist:
1. **Completeness** — every paragraph, list item, heading, number and example from the English is there; nothing added.
2. **Natural, polished language** — no translationese, no word-for-word calques, no awkward literal idioms. Sentences vary in length and flow like native editorial writing. Headings are crisp and engaging, not literal.
3. **Terminology** — the per-language terms below are used consistently throughout the article and match the site.
4. **Locale conventions** — correct punctuation for the language (全形標點 for Chinese/Japanese, « » with thin spaces for French, ¿ ¡ for Spanish, ، for Arabic, । for Hindi/Bengali), correct number/date style, no stray English unless locals really use it.
5. **Typos & grammar** — zero spelling, grammar, particle or diacritic errors; zh-tw/zh-hk contain no simplified characters, zh-cn no traditional characters; zh-hk has no Cantonese colloquial.
6. **Title & description** — search-friendly, compelling, within the length limits.
7. **HTML** — identical tag structure; `check_translation.py` prints OK.
Only after the review pass is a file considered done.

## Site-wide consistency (added 2026-12-18 — enforced by `check_translation.py`)
- **Title length**: max 32 characters for zh-tw, zh-hk, zh-cn, ja, ko; max 70 characters for every other language (aim for ~60). Keep the main keyword, ideally at the front. No two articles in a language may share a title.
- **Quotation marks and apostrophes** in text are always typographic, never straight `"`: “ ” for ko, es, pt, id, tl, hi, bn, th; « » for ar; « » with thin spaces and ’ for fr; « » for ru; 「」 for zh-tw, zh-hk, ja; “ ” for zh-cn. Japanese uses full-width ？ and ！.
- **Ticket machine / printer**: zh-tw 抽號機 · zh-hk 取籌機 · zh-cn 取号机 · ja 発券機 · ko 번호표 발급기 · th เครื่องกดบัตรคิว · hi टोकन मशीन (a queue ticket is टोकन; टिकट only for event/travel tickets).
- **Position in the queue**: zh-cn never uses 排位 — write 排在第几位, 排队位置, 位置 or 排队进度.
- **Counter / front desk**: ar المنضدة, never الكاونتر · id resepsionis (people), meja resepsionis, meja layanan or konter (place), never meja depan.
- **Other**: es order pickup = recogida (not retiro) · id shift (not sif) · tl hyphenate fully: mag-check-in, nag-check-in, pag-check-in.

## Language codes and style (match the wording already used on qgolife.com)
- `zh-tw` 繁體中文（台灣）: 叫號, 號碼單, 抽號機, 排隊, 店家, 客人, 櫃台, 工作人員, 手機, QR Code. Natural Taiwanese written style.
- `zh-hk` 繁體中文（香港書面語）: 取籌/籌號, 籌號紙, 取籌機, 排隊, 商戶, 客人, 櫃枱/櫃位, 職員, 手機, QR Code; formal written HK style (毋須、亦、即可), NOT Cantonese colloquial (no 嘅/唔/喺).
- `zh-cn` 简体中文: 取号, 排队, 号码单, 取号机, 商家, 顾客, 窗口/柜台, 工作人员, 手机, 二维码.
- `ja` 日本語: です・ます調. 順番待ち, 整理券, 発券機, お客様, 店舗/お店, スタッフ, スマホ, QRコード.
- `ko` 한국어: formal 합니다체. 대기, 번호표, 번호표 발급기, 고객, 매장, 직원, 휴대폰, QR 코드.
- `th` ไทย: คิว, บัตรคิว, เครื่องกดบัตรคิว, ลูกค้า, ร้าน, พนักงาน, มือถือ, QR Code. Polite neutral tone.
- `fr` français (France): file d'attente, ticket, borne/distributeur de tickets, client, commerce, personnel, téléphone, QR code. Vous.
- `es` español (neutral Latin America, as on the site): fila, turno, dispensador de turnos, cliente, negocio, personal, teléfono, código QR. Tú.
- `pt` português do Brasil: fila, senha, máquina de senhas, cliente, loja/negócio, equipe, celular, QR code. Você.
- `ru` русский: очередь, талон, терминал для талонов, клиент, заведение/бизнес, персонал, телефон, QR-код. Вы.
- `ar` العربية الفصحى المعاصرة: طابور, تذكرة, جهاز تذاكر, العميل, المتجر/النشاط التجاري, الموظفون, الهاتف, رمز QR. Text only — the site adds dir="rtl" itself.
- `tl` Tagalog (natural Filipino; common English tech words like app, QR code, staff, customer are fine as Filipinos use them): pila, numero, tiket, tindahan/negosyo, customer, staff, phone.
- `hi` हिन्दी: कतार, टोकन, टोकन मशीन, ग्राहक, दुकान/व्यवसाय, स्टाफ़, फ़ोन, QR कोड. Natural modern Hindi (common English loanwords OK).
- `bn` বাংলা: সারি/লাইন, টোকেন, টোকেন মেশিন, গ্রাহক, দোকান/ব্যবসা, কর্মী, ফোন, QR কোড.
- `id` Bahasa Indonesia: antrean, nomor antrean, tiket, mesin tiket, pelanggan, toko/usaha, staf, ponsel, kode QR.

## Editor's notes (from the December 2026 full review of all older articles)
Recurring mistakes found by native editors. Translators and reviewers: read ALL plus your language.

- ALL: recurring meaning traps: "prescription" being picked up = the medicine, not the paper; "staff questions" = questions staff must answer; "confirm they are checked in" = tell the customer; "floor" = shop floor/operation; "walk-in service"; "visible line" = physically visible queue; "intake" is not hospital admission; kiosk ≠ ticket printer; lost "may/can/often"; no " - " as a dash.
- zh-tw: no 隊列 (use 隊伍/排隊), no 前台 for front desk (櫃台), 應用程式商店 for app store, running text uses 你 (您 only in sample messages to customers).
- zh-hk: 裏 not 裡, 樽頸 not 瓶頸, 帶位處 for host stand, 你 in running text (您 only in sample messages).
- zh-cn: 现场队伍 not 实体队伍/实体队列, 自助机 not 自助终端, 数字化排队 not 数字排队, 你 consistent.
- ja: わかる not 分かる, 案内カウンター for host stand, Webアプリ not Web体験, 見通し not 期待値; "where they stand" = place in the queue; サービスエリア → 受付やカウンター.
- ko: keep each article's own ending style; kiosk = 키오스크, ticket printer = 번호표 발급기.
- tl: apostrophe ’; not "Pakibalik" (→ Bumalik na po), not "kita" for visible, not "hayagang pila", not "paandarin ang pila", bisita ≠ visit, reseta ≠ the medicine.
- fr: narrow no-break space (U+202F) inside « » and before ? ! ;, no-break space (U+00A0) before :.
- es: order pickup = recogida / recoger pedidos (not entrega, not retirar pedidos); kiosco not quiosco; "Agregar a pantalla de inicio".
- pt: máquina de senhas not impressora de senhas; "Comece aos poucos" not "Comece pequeno"; avoid "lugar claro na fila"; senha = queue ticket, so login password = "login e senha".
- ru: терминал not киоск; электронная очередь not цифровая очередь; ресепшен; живая очередь = physical line only.
- ar: جهاز خدمة ذاتية not كشك/جهاز ذاتي; الطوابير الظاهرة not المرئية; مكتب الاستقبال for front desk; ذوي الإعاقة; العملاء not الزبائن; توزيع الموظفين for staffing (not التوظيف).
- hi: उन्हीं सवालों / उसी सवाल का; spell खास, माँग, काग़ज़, कियोस्क; English labels for "Add to Home Screen".
- bn: রেস্তোরাঁ not রেস্টুরেন্ট; টোকেন মেশিন not টোকেন প্রিন্টার; অভ্যর্থনা ডেস্ক; respectful তাঁরা for customers/staff; avoid "ভাষা সমর্থন", and মেঝে for shop floor.
- id: kios antrean / kios layanan mandiri (bare "kios" = small shop); resepsionis not resepsi; "Tambahkan ke Layar Utama".
- th: walk-in (Latin), สมาร์ตโฟน, ออร์เดอร์, แอปสโตร์, คีออสก์, space before and after ๆ, no "?" after Thai; avoid การไหลของคิว, ฝูงชน.

More notes:
- ALL: "You're next" / "We'll notify you when you're next" = next in line, not "your turn has come"; "busy teams" = with a lot of work, not crowded; "large party" = group with many people, not VIP; "longest delays" ≠ most frequent; "consultation" = in-store advice, not consultancy; appointment times in 24h/daytime form per locale. Never run blanket character replacements that can hit unrelated words (a ja 分か→わか script corrupted 「1時45分から」).
- zh-hk: 屏幕, 着 (aspect), no 定 for "or" (還是). zh-cn/zh-tw: arrival rate = 到店人数/來客量, not 到店率. ko: order pickup 픽업; kiosk never 번호표 발급기; QGO "web experience" = 설치형 웹 앱. ar: اضغط/ضغطة not انقر/نقرة; position = ترتيب. hi: host stand = वेलकम डेस्क; कियोस्क; shop floor never फ़र्श. bn: staffing = কর্মী বণ্টন, not নিয়োগ. th: หน้าจอโฮม; "Am I next?" = คิวต่อไปใช่ของฉันไหม. es: “ ” only, not « ». fr: cabinet / centre médical for clinic, goulot. ru: shop/host desk стойка администратора. tl: descriptions ≤150 chars.
- ALL (third round): customers who "ask three questions" ask them, they do not answer them; wait "range" is not a deadline; "holding area" is a waiting area, not detention; "guide customers by phone" = on their phone, not by phone call; do not make a claim stronger than the English ("faster", "no more lines").
- bn: রিটেইল. id: meja penyambut tamu (host stand), toko aplikasi. ru: регистрация через смартфон; "live queue" = в реальном времени. zh-cn: bank customers are 客户.

Last updated: 2026-12-05

# مكتبة tika للغة APL

مكتبة tika للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tika`.

## التثبيت

```
عمار مكتبة تحميل tika
```

أو من داخل مشروعك:

```apl
استورد tika
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tika`، فلازم تكون متسطبة:

```
pip install tika
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 48، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيكا_إعداد_جلب_بارسيرس` | `tika.config.getParsers` | دالة |
| `تيكا_إعداد_جلب_ديتيكتورس` | `tika.config.getDetectors` | دالة |
| `تيكا_إعداد_جلب_ميم_أنواع` | `tika.config.getMimeTypes` | دالة |
| `تيكا_بارسير_فروم_بوفير` | `tika.parser.from_buffer` | دالة |
| `تيكا_بارسير_فروم_ملف` | `tika.parser.from_file` | دالة |
| `تيكا_بدف_نص_فروم_بدف_باجيس` | `tika.pdf.text_from_pdf_pages` | دالة |
| `تيكا_ترانسلات_اوتو_فروم_بوفير` | `tika.translate.auto_from_buffer` | دالة |
| `تيكا_ترانسلات_اوتو_فروم_ملف` | `tika.translate.auto_from_file` | دالة |
| `تيكا_ترانسلات_فروم_بوفير` | `tika.translate.from_buffer` | دالة |
| `تيكا_ترانسلات_فروم_ملف` | `tika.translate.from_file` | دالة |
| `تيكا_تيكا_إلى_فيلينام` | `tika.tika.toFilename` | دالة |
| `تيكا_تيكا_استدعاء_سيرفير` | `tika.tika.callServer` | دالة |
| `تيكا_تيكا_بارس` | `tika.tika.parse` | دالة |
| `تيكا_تيكا_بارس_1` | `tika.tika.parse1` | دالة |
| `تيكا_تيكا_بارس_اند_ساف` | `tika.tika.parseAndSave` | دالة |
| `تيكا_تيكا_بدء_سيرفير` | `tika.tika.startServer` | دالة |
| `تيكا_تيكا_بوبليشيد_جار_ديجيست` | `tika.tika.publishedJarDigest` | دالة |
| `تيكا_تيكا_تشيك_بورت_هل_افتح` | `tika.tika.checkPortIsOpen` | دالة |
| `تيكا_تيكا_تشيك_تيكا_سيرفير` | `tika.tika.checkTikaServer` | دالة |
| `تيكا_تيكا_تشيك_جار_سيج` | `tika.tika.checkJarSig` | دالة |
| `تيكا_تيكا_تيكا_استثناء` | `tika.tika.TikaException` | دالة |
| `تيكا_تيكا_جلب_إعداد` | `tika.tika.getConfig` | دالة |
| `تيكا_تيكا_جلب_باثس` | `tika.tika.getPaths` | دالة |
| `تيكا_تيكا_جلب_ريموت_جار` | `tika.tika.getRemoteJar` | دالة |
| `تيكا_تيكا_جلب_ريموت_ملف` | `tika.tika.getRemoteFile` | دالة |
| `تيكا_تيكا_دو_ترانسلات` | `tika.tika.doTranslate` | دالة |
| `تيكا_تيكا_دو_ترانسلات_1` | `tika.tika.doTranslate1` | دالة |
| `تيكا_تيكا_دي` | `tika.tika.die` | دالة |
| `تيكا_تيكا_ديتيكت_لانج` | `tika.tika.detectLang` | دالة |
| `تيكا_تيكا_ديتيكت_لانج_1` | `tika.tika.detectLang1` | دالة |
| `تيكا_تيكا_ديتيكت_نوع` | `tika.tika.detectType` | دالة |
| `تيكا_تيكا_ديتيكت_نوع_1` | `tika.tika.detectType1` | دالة |
| `تيكا_تيكا_شغّل_كوماند` | `tika.tika.runCommand` | دالة |
| `تيكا_تيكا_كيل_سيرفير` | `tika.tika.killServer` | دالة |
| `تيكا_تيكا_ماك_كونتينت_ديسبوسيتيون_هيدير` | `tika.tika.make_content_disposition_header` | دالة |
| `تيكا_تيكا_مخزّن_سيرفير_جار` | `tika.tika.cachedServerJar` | دالة |
| `تيكا_تيكا_ملف_ديجيست` | `tika.tika.fileDigest` | دالة |
| `تيكا_تيكا_مين` | `tika.tika.main` | دالة |
| `تيكا_تيكا_وارن` | `tika.tika.warn` | دالة |
| `تيكا_تيكا_يتشو_2` | `tika.tika.echo2` | دالة |
| `تيكا_تيكا_يكسبيكتيد_جار_ديجيست` | `tika.tika.expectedJarDigest` | دالة |
| `تيكا_ديتيكتور_فروم_بوفير` | `tika.detector.from_buffer` | دالة |
| `تيكا_ديتيكتور_فروم_ملف` | `tika.detector.from_file` | دالة |
| `تيكا_لانجواج_فروم_بوفير` | `tika.language.from_buffer` | دالة |
| `تيكا_لانجواج_فروم_ملف` | `tika.language.from_file` | دالة |
| `تيكا_ونباك_فروم_بوفير` | `tika.unpack.from_buffer` | دالة |
| `تيكا_ونباك_فروم_ملف` | `tika.unpack.from_file` | دالة |
| `تيكا_ينيت_VM` | `tika.initVM` | دالة |
| `تيكا_تيكا_USAGE` | `tika.tika.USAGE` | ثابت |
| `تيكا_تيكا_ستداوت` | `tika.tika.STDOUT` | ثابت |

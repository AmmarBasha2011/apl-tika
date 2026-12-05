"""مولّد تلقائياً — مكتبة tika لـ APL.

مكتبة tika للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tika، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TIKA_FUNCS = {
    "تيكا_إعداد_جلب_بارسيرس": "tika.config.getParsers",
    "تيكا_إعداد_جلب_ديتيكتورس": "tika.config.getDetectors",
    "تيكا_إعداد_جلب_ميم_أنواع": "tika.config.getMimeTypes",
    "تيكا_بارسير_فروم_بوفير": "tika.parser.from_buffer",
    "تيكا_بارسير_فروم_ملف": "tika.parser.from_file",
    "تيكا_بدف_نص_فروم_بدف_باجيس": "tika.pdf.text_from_pdf_pages",
    "تيكا_ترانسلات_اوتو_فروم_بوفير": "tika.translate.auto_from_buffer",
    "تيكا_ترانسلات_اوتو_فروم_ملف": "tika.translate.auto_from_file",
    "تيكا_ترانسلات_فروم_بوفير": "tika.translate.from_buffer",
    "تيكا_ترانسلات_فروم_ملف": "tika.translate.from_file",
    "تيكا_تيكا_إلى_فيلينام": "tika.tika.toFilename",
    "تيكا_تيكا_استدعاء_سيرفير": "tika.tika.callServer",
    "تيكا_تيكا_بارس": "tika.tika.parse",
    "تيكا_تيكا_بارس_1": "tika.tika.parse1",
    "تيكا_تيكا_بارس_اند_ساف": "tika.tika.parseAndSave",
    "تيكا_تيكا_بدء_سيرفير": "tika.tika.startServer",
    "تيكا_تيكا_بوبليشيد_جار_ديجيست": "tika.tika.publishedJarDigest",
    "تيكا_تيكا_تشيك_بورت_هل_افتح": "tika.tika.checkPortIsOpen",
    "تيكا_تيكا_تشيك_تيكا_سيرفير": "tika.tika.checkTikaServer",
    "تيكا_تيكا_تشيك_جار_سيج": "tika.tika.checkJarSig",
    "تيكا_تيكا_تيكا_استثناء": "tika.tika.TikaException",
    "تيكا_تيكا_جلب_إعداد": "tika.tika.getConfig",
    "تيكا_تيكا_جلب_باثس": "tika.tika.getPaths",
    "تيكا_تيكا_جلب_ريموت_جار": "tika.tika.getRemoteJar",
    "تيكا_تيكا_جلب_ريموت_ملف": "tika.tika.getRemoteFile",
    "تيكا_تيكا_دو_ترانسلات": "tika.tika.doTranslate",
    "تيكا_تيكا_دو_ترانسلات_1": "tika.tika.doTranslate1",
    "تيكا_تيكا_دي": "tika.tika.die",
    "تيكا_تيكا_ديتيكت_لانج": "tika.tika.detectLang",
    "تيكا_تيكا_ديتيكت_لانج_1": "tika.tika.detectLang1",
    "تيكا_تيكا_ديتيكت_نوع": "tika.tika.detectType",
    "تيكا_تيكا_ديتيكت_نوع_1": "tika.tika.detectType1",
    "تيكا_تيكا_شغّل_كوماند": "tika.tika.runCommand",
    "تيكا_تيكا_كيل_سيرفير": "tika.tika.killServer",
    "تيكا_تيكا_ماك_كونتينت_ديسبوسيتيون_هيدير": "tika.tika.make_content_disposition_header",
    "تيكا_تيكا_مخزّن_سيرفير_جار": "tika.tika.cachedServerJar",
    "تيكا_تيكا_ملف_ديجيست": "tika.tika.fileDigest",
    "تيكا_تيكا_مين": "tika.tika.main",
    "تيكا_تيكا_وارن": "tika.tika.warn",
    "تيكا_تيكا_يتشو_2": "tika.tika.echo2",
    "تيكا_تيكا_يكسبيكتيد_جار_ديجيست": "tika.tika.expectedJarDigest",
    "تيكا_ديتيكتور_فروم_بوفير": "tika.detector.from_buffer",
    "تيكا_ديتيكتور_فروم_ملف": "tika.detector.from_file",
    "تيكا_لانجواج_فروم_بوفير": "tika.language.from_buffer",
    "تيكا_لانجواج_فروم_ملف": "tika.language.from_file",
    "تيكا_ونباك_فروم_بوفير": "tika.unpack.from_buffer",
    "تيكا_ونباك_فروم_ملف": "tika.unpack.from_file",
    "تيكا_ينيت_VM": "tika.initVM",
}

TIKA_CONSTS = {
    "تيكا_تيكا_USAGE": "tika.tika.USAGE",
    "تيكا_تيكا_ستداوت": "tika.tika.STDOUT",
}

IMPORT_MODULES = ['tika', 'tika.config', 'tika.detector', 'tika.language', 'tika.parser', 'tika.pdf', 'tika.tika', 'tika.translate', 'tika.unpack']
IMPORT_CHECK = r"(?<![\w.])(?:tika)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TIKA_HELP = [
    "# tika - مكتبة tika للغة APL",
]

_TIKA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tika_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TIKA_CONSTS:
        return TIKA_CONSTS[word]
    if word in TIKA_FUNCS:
        return TIKA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TIKA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TIKA_TOKEN.sub(_tika_replace, text)

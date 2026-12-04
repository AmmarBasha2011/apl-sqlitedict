"""مولّد تلقائياً — مكتبة sqlitedict لـ APL.

مكتبة sqlitedict للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlitedict، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLITEDICT_FUNCS = {
    "سقليتيديكت_افتح": "sqlitedict.open",
    "سقليتيديكت_ديكود": "sqlitedict.decode",
    "سقليتيديكت_ديكود_مفتاح": "sqlitedict.decode_key",
    "سقليتيديكت_ريريس": "sqlitedict.reraise",
    "سقليتيديكت_سقليت_قاموس": "sqlitedict.SqliteDict",
    "سقليتيديكت_سقليت_قاموس_أغلق": "sqlitedict.SqliteDict.close",
    "سقليتيديكت_سقليت_قاموس_امسح": "sqlitedict.SqliteDict.clear",
    "سقليتيديكت_سقليت_قاموس_تزامن": "sqlitedict.SqliteDict.sync",
    "سقليتيديكت_سقليت_قاموس_تيرمينات": "sqlitedict.SqliteDict.terminate",
    "سقليتيديكت_سقليت_قاموس_جلب_تابليناميس": "sqlitedict.SqliteDict.get_tablenames",
    "سقليتيديكت_سقليت_قاموس_حدّث": "sqlitedict.SqliteDict.update",
    "سقليتيديكت_سقليت_قاموس_عناصر": "sqlitedict.SqliteDict.items",
    "سقليتيديكت_سقليت_قاموس_قيم": "sqlitedict.SqliteDict.values",
    "سقليتيديكت_سقليت_قاموس_كوميت": "sqlitedict.SqliteDict.commit",
    "سقليتيديكت_سقليت_قاموس_مفاتيح": "sqlitedict.SqliteDict.keys",
    "سقليتيديكت_سقليت_قاموس_يتيرفالويس": "sqlitedict.SqliteDict.itervalues",
    "سقليتيديكت_سقليت_قاموس_يتيركيس": "sqlitedict.SqliteDict.iterkeys",
    "سقليتيديكت_سقليت_قاموس_يتيريتيمس": "sqlitedict.SqliteDict.iteritems",
    "سقليتيديكت_سقليت_مولتيثريد": "sqlitedict.SqliteMultithread",
    "سقليتيديكت_سقليت_مولتيثريد_أغلق": "sqlitedict.SqliteMultithread.close",
    "سقليتيديكت_سقليت_مولتيثريد_تشيك_ريس_خطأ": "sqlitedict.SqliteMultithread.check_raise_error",
    "سقليتيديكت_سقليت_مولتيثريد_سيليكت": "sqlitedict.SqliteMultithread.select",
    "سقليتيديكت_سقليت_مولتيثريد_سيليكت_واحد": "sqlitedict.SqliteMultithread.select_one",
    "سقليتيديكت_سقليت_مولتيثريد_شغّل": "sqlitedict.SqliteMultithread.run",
    "سقليتيديكت_سقليت_مولتيثريد_كوميت": "sqlitedict.SqliteMultithread.commit",
    "سقليتيديكت_سقليت_مولتيثريد_يكسيكوت": "sqlitedict.SqliteMultithread.execute",
    "سقليتيديكت_سقليت_مولتيثريد_يكسيكوتيماني": "sqlitedict.SqliteMultithread.executemany",
    "سقليتيديكت_يدينتيتي": "sqlitedict.identity",
    "سقليتيديكت_ينكود": "sqlitedict.encode",
    "سقليتيديكت_ينكود_مفتاح": "sqlitedict.encode_key",
}

SQLITEDICT_CONSTS = {
    "سقليتيديكت_بيكل_بروتوكول": "sqlitedict.PICKLE_PROTOCOL",
}

IMPORT_MODULES = ['sqlitedict']
IMPORT_CHECK = r"(?<![\w.])(?:sqlitedict)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLITEDICT_HELP = [
    "# sqlitedict - مكتبة sqlitedict للغة APL",
]

_SQLITEDICT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlitedict_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLITEDICT_CONSTS:
        return SQLITEDICT_CONSTS[word]
    if word in SQLITEDICT_FUNCS:
        return SQLITEDICT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLITEDICT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLITEDICT_TOKEN.sub(_sqlitedict_replace, text)

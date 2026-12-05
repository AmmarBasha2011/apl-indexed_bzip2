"""مولّد تلقائياً — مكتبة indexed_bzip2 لـ APL.

مكتبة indexed_bzip2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية indexed_bzip2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INDEXED_BZIP2_FUNCS = {
    "ينديكسيد_بزيب_2_ينديكسيد_بزيب_2_ملف": "indexed_bzip2.IndexedBzip2File",
    "ينديكسيد_بزيب_2_ينديكسيد_بزيب_2_ملف_راو": "indexed_bzip2.IndexedBzip2FileRaw",
    "ينديكسيد_بزيب_2_ينديكسيد_بزيب_2_ملف_راو_أغلق": "indexed_bzip2.IndexedBzip2FileRaw.close",
    "ينديكسيد_بزيب_2_ينديكسيد_بزيب_2_ملف_راو_ريدابل": "indexed_bzip2.IndexedBzip2FileRaw.readable",
    "ينديكسيد_بزيب_2_ينديكسيد_بزيب_2_ملف_راو_ريدال": "indexed_bzip2.IndexedBzip2FileRaw.readall",
}

INDEXED_BZIP2_CONSTS = {
}

IMPORT_MODULES = ['indexed_bzip2']
IMPORT_CHECK = r"(?<![\w.])(?:indexed_bzip2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INDEXED_BZIP2_HELP = [
    "# indexed_bzip2 - مكتبة indexed_bzip2 للغة APL",
]

_INDEXED_BZIP2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _indexed_bzip2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INDEXED_BZIP2_CONSTS:
        return INDEXED_BZIP2_CONSTS[word]
    if word in INDEXED_BZIP2_FUNCS:
        return INDEXED_BZIP2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INDEXED_BZIP2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INDEXED_BZIP2_TOKEN.sub(_indexed_bzip2_replace, text)

"""مولّد تلقائياً — مكتبة classify_imports لـ APL.

مكتبة classify_imports للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية classify_imports، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLASSIFY_IMPORTS_FUNCS = {
    "كلاسيفي_يمبورتس_رتّب": "classify_imports.sort",
    "كلاسيفي_يمبورتس_سيتينجس": "classify_imports.Settings",
    "كلاسيفي_يمبورتس_كلاسيفيد": "classify_imports.Classified",
    "كلاسيفي_يمبورتس_يمبورت": "classify_imports.Import",
    "كلاسيفي_يمبورتس_يمبورت_ريبلاك": "classify_imports.import_replace",
    "كلاسيفي_يمبورتس_يمبورت_فروم": "classify_imports.ImportFrom",
    "كلاسيفي_يمبورتس_يمبورت_فروم_ريبلاك": "classify_imports.import_from_replace",
    "كلاسيفي_يمبورتس_يمبورت_فروم_قسّم": "classify_imports.ImportFrom.split",
    "كلاسيفي_يمبورتس_يمبورت_فروم_كسول": "classify_imports.ImportFrom.lazy",
    "كلاسيفي_يمبورتس_يمبورت_فروم_مفتاح": "classify_imports.ImportFrom.key",
    "كلاسيفي_يمبورتس_يمبورت_فروم_مفتاح_2": "classify_imports.ImportFromKey",
    "كلاسيفي_يمبورتس_يمبورت_فروم_مفتاح_ويث_كسول": "classify_imports.ImportFrom.key_with_lazy",
    "كلاسيفي_يمبورتس_يمبورت_فروم_مفتاح_ويث_كسول_2": "classify_imports.ImportFromKeyWithLazy",
    "كلاسيفي_يمبورتس_يمبورت_قسّم": "classify_imports.Import.split",
    "كلاسيفي_يمبورتس_يمبورت_كسول": "classify_imports.Import.lazy",
    "كلاسيفي_يمبورتس_يمبورت_مفتاح": "classify_imports.Import.key",
    "كلاسيفي_يمبورتس_يمبورت_مفتاح_2": "classify_imports.ImportKey",
    "كلاسيفي_يمبورتس_يمبورت_مفتاح_ويث_كسول": "classify_imports.Import.key_with_lazy",
    "كلاسيفي_يمبورتس_يمبورت_مفتاح_ويث_كسول_2": "classify_imports.ImportKeyWithLazy",
}

CLASSIFY_IMPORTS_CONSTS = {
    "كلاسيفي_يمبورتس_كلاسيفيد_THIRD_PARTY": "classify_imports.Classified.THIRD_PARTY",
    "كلاسيفي_يمبورتس_كلاسيفيد_ابليكاتيون": "classify_imports.Classified.APPLICATION",
    "كلاسيفي_يمبورتس_كلاسيفيد_بويلتين": "classify_imports.Classified.BUILTIN",
    "كلاسيفي_يمبورتس_كلاسيفيد_فوتور": "classify_imports.Classified.FUTURE",
}

IMPORT_MODULES = ['classify_imports']
IMPORT_CHECK = r"(?<![\w.])(?:classify_imports)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLASSIFY_IMPORTS_HELP = [
    "# classify_imports - مكتبة classify_imports للغة APL",
]

_CLASSIFY_IMPORTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _classify_imports_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLASSIFY_IMPORTS_CONSTS:
        return CLASSIFY_IMPORTS_CONSTS[word]
    if word in CLASSIFY_IMPORTS_FUNCS:
        return CLASSIFY_IMPORTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLASSIFY_IMPORTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLASSIFY_IMPORTS_TOKEN.sub(_classify_imports_replace, text)

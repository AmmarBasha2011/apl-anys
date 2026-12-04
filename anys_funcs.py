"""مولّد تلقائياً — مكتبة anys لـ APL.

مكتبة anys للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية anys، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANYS_FUNCS = {
    "انيس_أي_GE": "anys.AnyGE",
    "انيس_أي_GE_طابق": "anys.AnyGE.match",
    "انيس_أي_GT": "anys.AnyGT",
    "انيس_أي_GT_طابق": "anys.AnyGT.match",
    "انيس_أي_LE": "anys.AnyLE",
    "انيس_أي_LE_طابق": "anys.AnyLE.match",
    "انيس_أي_LT": "anys.AnyLT",
    "انيس_أي_LT_طابق": "anys.AnyLT.match",
    "انيس_أي_أساس": "anys.AnyBase",
    "انيس_أي_أساس_طابق": "anys.AnyBase.match",
    "انيس_أي_ارج": "anys.AnyArg",
    "انيس_أي_ارجس": "anys.AnyArgs",
    "انيس_أي_اند": "anys.AnyAnd",
    "انيس_أي_اند_طابق": "anys.AnyAnd.match",
    "انيس_أي_اوار_تاريخ_ووقت": "anys.AnyAwareDatetime",
    "انيس_أي_اوار_تاريخ_ووقت_طابق": "anys.AnyAwareDatetime.match",
    "انيس_أي_اوار_وقت": "anys.AnyAwareTime",
    "انيس_أي_اوار_وقت_طابق": "anys.AnyAwareTime.match",
    "انيس_أي_سوبستر": "anys.AnySubstr",
    "انيس_أي_سوبستر_طابق": "anys.AnySubstr.match",
    "انيس_أي_سيرتش": "anys.AnySearch",
    "انيس_أي_سيرتش_طابق": "anys.AnySearch.match",
    "انيس_أي_صارم_تاريخ": "anys.AnyStrictDate",
    "انيس_أي_صارم_تاريخ_طابق": "anys.AnyStrictDate.match",
    "انيس_أي_طابق": "anys.AnyMatch",
    "انيس_أي_طابق_طابق": "anys.AnyMatch.match",
    "انيس_أي_فولماتش": "anys.AnyFullmatch",
    "انيس_أي_فولماتش_طابق": "anys.AnyFullmatch.match",
    "انيس_أي_فونك": "anys.AnyFunc",
    "انيس_أي_فونك_طابق": "anys.AnyFunc.match",
    "انيس_أي_نيف_تاريخ_ووقت": "anys.AnyNaiveDatetime",
    "انيس_أي_نيف_تاريخ_ووقت_طابق": "anys.AnyNaiveDatetime.match",
    "انيس_أي_نيف_وقت": "anys.AnyNaiveTime",
    "انيس_أي_نيف_وقت_طابق": "anys.AnyNaiveTime.match",
    "انيس_أي_ور": "anys.AnyOr",
    "انيس_أي_ور_طابق": "anys.AnyOr.match",
    "انيس_أي_ويث_اترس": "anys.AnyWithAttrs",
    "انيس_أي_ويث_اترس_طابق": "anys.AnyWithAttrs.match",
    "انيس_أي_ويث_ينتريس": "anys.AnyWithEntries",
    "انيس_أي_ويث_ينتريس_طابق": "anys.AnyWithEntries.match",
    "انيس_أي_يحتوي": "anys.AnyContains",
    "انيس_أي_يحتوي_طابق": "anys.AnyContains.match",
    "انيس_أي_ين": "anys.AnyIn",
    "انيس_أي_ين_طابق": "anys.AnyIn.match",
    "انيس_أي_ينستانك": "anys.AnyInstance",
    "انيس_أي_ينستانك_طابق": "anys.AnyInstance.match",
    "انيس_ميب": "anys.Maybe",
    "انيس_ميب_طابق": "anys.Maybe.match",
    "انيس_نوت": "anys.Not",
    "انيس_نوت_طابق": "anys.Not.match",
}

ANYS_CONSTS = {
    "انيس_DATE_RGX": "anys.DATE_RGX",
    "انيس_TIME_RGX": "anys.TIME_RGX",
    "انيس_TYPE_تشيكينج": "anys.TYPE_CHECKING",
    "انيس_TZ_RGX": "anys.TZ_RGX",
}

IMPORT_MODULES = ['anys']
IMPORT_CHECK = r"(?<![\w.])(?:anys)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANYS_HELP = [
    "# anys - مكتبة anys للغة APL",
]

_ANYS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _anys_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANYS_CONSTS:
        return ANYS_CONSTS[word]
    if word in ANYS_FUNCS:
        return ANYS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANYS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANYS_TOKEN.sub(_anys_replace, text)

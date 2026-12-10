"""مولّد تلقائياً — مكتبة fastuuid لـ APL.

مكتبة fastuuid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastuuid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTUUID_FUNCS = {
    "فاستويد_UUID": "fastuuid.UUID",
    "فاستويد_فاستويد_ويد_1": "fastuuid.fastuuid.uuid1",
    "فاستويد_فاستويد_ويد_3": "fastuuid.fastuuid.uuid3",
    "فاستويد_فاستويد_ويد_4": "fastuuid.fastuuid.uuid4",
    "فاستويد_فاستويد_ويد_4_اس_سترينجس_بولك": "fastuuid.fastuuid.uuid4_as_strings_bulk",
    "فاستويد_فاستويد_ويد_4_بولك": "fastuuid.fastuuid.uuid4_bulk",
    "فاستويد_فاستويد_ويد_5": "fastuuid.fastuuid.uuid5",
    "فاستويد_فاستويد_ويد_7": "fastuuid.fastuuid.uuid7",
    "فاستويد_فاستويد_ويد_7_اس_سترينجس_بولك": "fastuuid.fastuuid.uuid7_as_strings_bulk",
    "فاستويد_فاستويد_ويد_7_بولك": "fastuuid.fastuuid.uuid7_bulk",
    "فاستويد_فاستويد_ويد_ف_1_مك": "fastuuid.fastuuid.uuid_v1mc",
}

FASTUUID_CONSTS = {
}

IMPORT_MODULES = ['fastuuid', 'fastuuid.fastuuid']
IMPORT_CHECK = r"(?<![\w.])(?:fastuuid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTUUID_HELP = [
    "# fastuuid - مكتبة fastuuid للغة APL",
]

_FASTUUID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastuuid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTUUID_CONSTS:
        return FASTUUID_CONSTS[word]
    if word in FASTUUID_FUNCS:
        return FASTUUID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTUUID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTUUID_TOKEN.sub(_fastuuid_replace, text)

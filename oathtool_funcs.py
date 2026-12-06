"""مولّد تلقائياً — مكتبة oathtool لـ APL.

مكتبة oathtool للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oathtool، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OATHTOOL_FUNCS = {
    "وثتول_تيست_وثتول_تيست_بيبيد_ينبوت": "oathtool.test_oathtool.test_piped_input",
    "وثتول_تيست_وثتول_تيست_جينيرات_سكريبت": "oathtool.test_oathtool.test_generate_script",
    "وثتول_تيست_وثتول_تيست_خطأ_يكسيكوتيون": "oathtool.test_oathtool.test_error_execution",
    "وثتول_تيست_وثتول_تيست_يكسيكوتيون": "oathtool.test_oathtool.test_execution",
    "وثتول_جلب_مفتاح_ارج": "oathtool.get_key_arg",
    "وثتول_جلب_مفتاح_ستدين": "oathtool.get_key_stdin",
    "وثتول_جينيرات_سكريبت_ماك_ستاندالون_سكريبت": "oathtool.generate-script.make_standalone_script",
    "وثتول_جينيرات_وتب": "oathtool.generate_otp",
    "وثتول_حشو": "oathtool.pad",
    "وثتول_كلين": "oathtool.clean",
    "وثتول_مين": "oathtool.main",
    "وثتول_هماك": "oathtool.hmac",
}

OATHTOOL_CONSTS = {
}

IMPORT_MODULES = ['oathtool', 'oathtool.generate-script', 'oathtool.test_oathtool']
IMPORT_CHECK = r"(?<![\w.])(?:oathtool)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OATHTOOL_HELP = [
    "# oathtool - مكتبة oathtool للغة APL",
]

_OATHTOOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oathtool_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OATHTOOL_CONSTS:
        return OATHTOOL_CONSTS[word]
    if word in OATHTOOL_FUNCS:
        return OATHTOOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OATHTOOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OATHTOOL_TOKEN.sub(_oathtool_replace, text)

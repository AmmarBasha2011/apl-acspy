"""مولّد تلقائياً — مكتبة acspy لـ APL.

مكتبة acspy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية acspy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACSPY_FUNCS = {
    "اكسبي_برجس_ACSP_لبلوس_برج": "acspy.prgs.ACSPLplusPrg",
    "اكسبي_برجس_ACSP_لبلوس_برج_أضف_دك": "acspy.prgs.ACSPLplusPrg.add_dc",
    "اكسبي_برجس_ACSP_لبلوس_برج_ادبتب": "acspy.prgs.ACSPLplusPrg.addptp",
    "اكسبي_برجس_ACSP_لبلوس_برج_ادستوبلين": "acspy.prgs.ACSPLplusPrg.addstopline",
    "اكسبي_برجس_ACSP_لبلوس_برج_ادلين": "acspy.prgs.ACSPLplusPrg.addline",
    "اكسبي_برجس_ACSP_لبلوس_برج_ديكلار_2_داري": "acspy.prgs.ACSPLplusPrg.declare_2darray",
    "اكسبي_برجس_ACSP_لبلوس_برج_ديكلار_اري": "acspy.prgs.ACSPLplusPrg.declare_array",
    "اكسبي_برجس_ACSP_لبلوس_برج_ساف": "acspy.prgs.ACSPLplusPrg.save",
}

ACSPY_CONSTS = {
}

IMPORT_MODULES = ['acspy', 'acspy.prgs']
IMPORT_CHECK = r"(?<![\w.])(?:acspy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACSPY_HELP = [
    "# acspy - مكتبة acspy للغة APL",
]

_ACSPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _acspy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACSPY_CONSTS:
        return ACSPY_CONSTS[word]
    if word in ACSPY_FUNCS:
        return ACSPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACSPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACSPY_TOKEN.sub(_acspy_replace, text)

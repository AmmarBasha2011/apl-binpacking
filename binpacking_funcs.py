"""مولّد تلقائياً — مكتبة binpacking لـ APL.

مكتبة binpacking للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية binpacking، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BINPACKING_FUNCS = {
    "بينباكينج_بينباكينج_بيناري_مين": "binpacking.binpacking_binary.main",
    "بينباكينج_نومبي_إلى_كونستانت_بين_رقم": "binpacking.numpy.to_constant_bin_number",
    "بينباكينج_نومبي_إلى_كونستانت_فولوم": "binpacking.numpy.to_constant_volume",
    "بينباكينج_نومبي_كسف_إلى_كونستانت_بين_رقم": "binpacking.numpy.csv_to_constant_bin_number",
    "بينباكينج_نومبي_كسف_إلى_كونستانت_فولوم": "binpacking.numpy.csv_to_constant_volume",
    "بينباكينج_وتيليتيس_ارجسورت": "binpacking.utilities.argsort",
    "بينباكينج_وتيليتيس_ارجماكس": "binpacking.utilities.argmax",
    "بينباكينج_وتيليتيس_ارجمين": "binpacking.utilities.argmin",
    "بينباكينج_وتيليتيس_برينت_بينسيزيس": "binpacking.utilities.print_binsizes",
    "بينباكينج_وتيليتيس_جلب": "binpacking.utilities.get",
    "بينباكينج_وتيليتيس_حمّل_كسف": "binpacking.utilities.load_csv",
    "بينباكينج_وتيليتيس_ريفارجسورت": "binpacking.utilities.revargsort",
    "بينباكينج_وتيليتيس_ساف_كسفس": "binpacking.utilities.save_csvs",
}

BINPACKING_CONSTS = {
}

IMPORT_MODULES = ['binpacking', 'binpacking.binpacking_binary', 'binpacking.numpy', 'binpacking.to_constant_bin_number', 'binpacking.to_constant_volume', 'binpacking.utilities']
IMPORT_CHECK = r"(?<![\w.])(?:binpacking)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BINPACKING_HELP = [
    "# binpacking - مكتبة binpacking للغة APL",
]

_BINPACKING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _binpacking_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BINPACKING_CONSTS:
        return BINPACKING_CONSTS[word]
    if word in BINPACKING_FUNCS:
        return BINPACKING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BINPACKING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BINPACKING_TOKEN.sub(_binpacking_replace, text)

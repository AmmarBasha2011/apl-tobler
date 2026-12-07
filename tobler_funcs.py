"""مولّد تلقائياً — مكتبة tobler لـ APL.

مكتبة tobler للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tobler، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TOBLER_FUNCS = {
    "توبلير_بيكنو_بيكنو_بيكنو": "tobler.pycno.pycno.pycno",
    "توبلير_بيكنو_بيكنو_بيكنو_ينتيربولات": "tobler.pycno.pycno.pycno_interpolate",
    "توبلير_بيكنو_بيكنو_ساف_بيكنو": "tobler.pycno.pycno.save_pycno",
    "توبلير_بيكنو_بيكنو_يكستراكت_قيم": "tobler.pycno.pycno.extract_values",
    "توبلير_داسيميتريك_راستير_تولس_يكستراكت_راستير_فيتوريس": "tobler.dasymetric.raster_tools.extract_raster_features",
    "توبلير_وتيل_وتيل_سيركومراديوس": "tobler.util.util.circumradius",
    "توبلير_وتيل_وتيل_ه_3_في": "tobler.util.util.h3fy",
}

TOBLER_CONSTS = {
    "توبلير_داسيميتريك_راستير_تولس_GPD_10": "tobler.dasymetric.raster_tools.GPD_10",
    "توبلير_وتيل_وتيل_GPD_10": "tobler.util.util.GPD_10",
}

IMPORT_MODULES = ['tobler', 'tobler.area_weighted.area_interpolate', 'tobler.area_weighted.area_interpolate_dask', 'tobler.area_weighted.area_join', 'tobler.dasymetric.masked_area_interpolate', 'tobler.dasymetric.raster_tools', 'tobler.model.glm', 'tobler.pycno.pycno', 'tobler.util.util']
IMPORT_CHECK = r"(?<![\w.])(?:tobler)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TOBLER_HELP = [
    "# tobler - مكتبة tobler للغة APL",
]

_TOBLER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tobler_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TOBLER_CONSTS:
        return TOBLER_CONSTS[word]
    if word in TOBLER_FUNCS:
        return TOBLER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TOBLER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TOBLER_TOKEN.sub(_tobler_replace, text)

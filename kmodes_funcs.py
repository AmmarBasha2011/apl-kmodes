"""مولّد تلقائياً — مكتبة kmodes لـ APL.

مكتبة kmodes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kmodes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KMODES_FUNCS = {
    "كموديس_كبروتوتيبيس_K_بروتوتيبيس": "kmodes.kprototypes.KPrototypes",
    "كموديس_كبروتوتيبيس_K_بروتوتيبيس_بريديكت": "kmodes.kprototypes.KPrototypes.predict",
    "كموديس_كبروتوتيبيس_K_بروتوتيبيس_ضبط_بريديكت_ريكويست": "kmodes.kprototypes.KPrototypes.set_predict_request",
    "كموديس_كبروتوتيبيس_K_بروتوتيبيس_ضبط_فيت_ريكويست": "kmodes.kprototypes.KPrototypes.set_fit_request",
    "كموديس_كبروتوتيبيس_K_بروتوتيبيس_فيت": "kmodes.kprototypes.KPrototypes.fit",
    "كموديس_كبروتوتيبيس_ك_بروتوتيبيس": "kmodes.kprototypes.k_prototypes",
    "كموديس_كبروتوتيبيس_لابيلس_كوست": "kmodes.kprototypes.labels_cost",
    "كموديس_كموديس_K_موديس": "kmodes.kmodes.KModes",
    "كموديس_كموديس_K_موديس_بريديكت": "kmodes.kmodes.KModes.predict",
    "كموديس_كموديس_K_موديس_ضبط_فيت_ريكويست": "kmodes.kmodes.KModes.set_fit_request",
    "كموديس_كموديس_K_موديس_فيت": "kmodes.kmodes.KModes.fit",
    "كموديس_كموديس_K_موديس_فيت_بريديكت": "kmodes.kmodes.KModes.fit_predict",
    "كموديس_كموديس_ك_موديس": "kmodes.kmodes.k_modes",
    "كموديس_كموديس_لابيلس_كوست": "kmodes.kmodes.labels_cost",
    "كموديس_وتيل_بانداس_إلى_نومبي": "kmodes.util.pandas_to_numpy",
    "كموديس_وتيل_جلب_أقصى_قيمة_مفتاح": "kmodes.util.get_max_value_key",
    "كموديس_وتيل_جلب_فريد_روس": "kmodes.util.get_unique_rows",
    "كموديس_وتيل_ديسيم_جاكارد_ديسيم_بيناري": "kmodes.util.dissim.jaccard_dissim_binary",
    "كموديس_وتيل_ديسيم_جاكارد_ديسيم_لابيل": "kmodes.util.dissim.jaccard_dissim_label",
    "كموديس_وتيل_ديسيم_ماتشينج_ديسيم": "kmodes.util.dissim.matching_dissim",
    "كموديس_وتيل_ديسيم_نج_ديسيم": "kmodes.util.dissim.ng_dissim",
    "كموديس_وتيل_ديسيم_يوكليدين_ديسيم": "kmodes.util.dissim.euclidean_dissim",
    "كموديس_وتيل_ديكود_سينترويدس": "kmodes.util.decode_centroids",
    "كموديس_وتيل_ينكود_فيتوريس": "kmodes.util.encode_features",
    "كموديس_وتيل_ينيت_ميثودس_ينيت_كاو": "kmodes.util.init_methods.init_cao",
    "كموديس_وتيل_ينيت_ميثودس_ينيت_هوانج": "kmodes.util.init_methods.init_huang",
}

KMODES_CONSTS = {
    "كموديس_كبروتوتيبيس_MAX_INIT_TRIES": "kmodes.kprototypes.MAX_INIT_TRIES",
    "كموديس_كبروتوتيبيس_RAISE_INIT_TRIES": "kmodes.kprototypes.RAISE_INIT_TRIES",
}

IMPORT_MODULES = ['kmodes', 'kmodes.kmodes', 'kmodes.kprototypes', 'kmodes.util', 'kmodes.util.dissim', 'kmodes.util.init_methods']
IMPORT_CHECK = r"(?<![\w.])(?:kmodes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KMODES_HELP = [
    "# kmodes - مكتبة kmodes للغة APL",
]

_KMODES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kmodes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KMODES_CONSTS:
        return KMODES_CONSTS[word]
    if word in KMODES_FUNCS:
        return KMODES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KMODES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KMODES_TOKEN.sub(_kmodes_replace, text)

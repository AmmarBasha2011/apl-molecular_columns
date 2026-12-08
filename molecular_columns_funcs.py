"""مولّد تلقائياً — مكتبة molecular_columns لـ APL.

مكتبة molecular_columns للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية molecular_columns، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOLECULAR_COLUMNS_FUNCS = {
    "موليكولار_كولومنس_كول_دكن_DCN_ثين": "molecular_columns.col_dcn.DCN_thin",
    "موليكولار_كولومنس_كول_دكن_Q_DCN": "molecular_columns.col_dcn.Q_DCN",
    "موليكولار_كولومنس_كول_دكن_Q_DCN_ي": "molecular_columns.col_dcn.Q_DCN_i",
    "موليكولار_كولومنس_كول_دكوب_DC_وب_ثين": "molecular_columns.col_dcop.DCOp_thin",
    "موليكولار_كولومنس_كول_دكوب_Q_DC_وب": "molecular_columns.col_dcop.Q_DCOp",
    "موليكولار_كولومنس_كول_دكوب_Q_DC_وب_ي": "molecular_columns.col_dcop.Q_DCOp_i",
    "موليكولار_كولومنس_كول_سو_Q_SO": "molecular_columns.col_so.Q_SO",
    "موليكولار_كولومنس_كول_سو_Q_SO_ي": "molecular_columns.col_so.Q_SO_i",
    "موليكولار_كولومنس_كول_سو_SO_ثين": "molecular_columns.col_so.SO_thin",
    "موليكولار_كولومنس_كول_سو_SO_ثين_نو_روت": "molecular_columns.col_so.SO_thin_Nu_Rot",
    "موليكولار_كولومنس_كول_سو_تشيك_تيكس": "molecular_columns.col_so.check_Tex",
    "موليكولار_كولومنس_كول_ك_18_و_C18O_ثين": "molecular_columns.col_c18o.C18O_thin",
    "موليكولار_كولومنس_كول_ك_18_و_Q_C18O": "molecular_columns.col_c18o.Q_C18O",
    "موليكولار_كولومنس_كول_ك_18_و_Q_C18O_ي": "molecular_columns.col_c18o.Q_C18O_i",
    "موليكولار_كولومنس_كول_ك_18_و_نكول_C18O_3_2_كورتيس_2010": "molecular_columns.col_c18o.Ncol_C18O_3_2_Curtis2010",
    "موليكولار_كولومنس_كول_نه_2_د_Q_ب_NH2D": "molecular_columns.col_nh2d.Q_p_NH2D",
    "موليكولار_كولومنس_كول_نه_2_د_Q_ب_NH2D_ي": "molecular_columns.col_nh2d.Q_p_NH2D_i",
    "موليكولار_كولومنس_كول_نه_2_د_Q_و_NH2D": "molecular_columns.col_nh2d.Q_o_NH2D",
    "موليكولار_كولومنس_كول_نه_2_د_Q_و_NH2D_ي": "molecular_columns.col_nh2d.Q_o_NH2D_i",
    "موليكولار_كولومنس_كول_نه_2_د_ب_NH2D_ثيك": "molecular_columns.col_nh2d.p_NH2D_thick",
    "موليكولار_كولومنس_كول_نه_2_د_و_NH2D_ثيك": "molecular_columns.col_nh2d.o_NH2D_thick",
    "موليكولار_كولومنس_كول_ه_13_كوب_H_13_C_وب_ثيك": "molecular_columns.col_h13cop.H13COp_thick",
    "موليكولار_كولومنس_كول_ه_13_كوب_H_13_C_وب_ثين": "molecular_columns.col_h13cop.H13COp_thin",
    "موليكولار_كولومنس_كول_ه_13_كوب_Q_H_13_C_وب": "molecular_columns.col_h13cop.Q_H13COp",
    "موليكولار_كولومنس_كول_ه_13_كوب_Q_H_13_C_وب_ي": "molecular_columns.col_h13cop.Q_H13COp_i",
    "موليكولار_كولومنس_كومون_فونكتيونس_J_نو": "molecular_columns.common_functions.J_nu",
    "موليكولار_كولومنس_كومون_فونكتيونس_تاو_نو": "molecular_columns.common_functions.tau_nu",
    "موليكولار_كولومنس_كومون_فونكتيونس_ك_تاو": "molecular_columns.common_functions.c_tau",
}

MOLECULAR_COLUMNS_CONSTS = {
}

IMPORT_MODULES = ['molecular_columns', 'molecular_columns.col_c18o', 'molecular_columns.col_dcn', 'molecular_columns.col_dcop', 'molecular_columns.col_h13cop', 'molecular_columns.col_nh2d', 'molecular_columns.col_so', 'molecular_columns.common_functions']
IMPORT_CHECK = r"(?<![\w.])(?:molecular_columns)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOLECULAR_COLUMNS_HELP = [
    "# molecular_columns - مكتبة molecular_columns للغة APL",
]

_MOLECULAR_COLUMNS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _molecular_columns_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOLECULAR_COLUMNS_CONSTS:
        return MOLECULAR_COLUMNS_CONSTS[word]
    if word in MOLECULAR_COLUMNS_FUNCS:
        return MOLECULAR_COLUMNS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOLECULAR_COLUMNS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOLECULAR_COLUMNS_TOKEN.sub(_molecular_columns_replace, text)

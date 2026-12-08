"""مولّد تلقائياً — مكتبة pybaselines لـ APL.

مكتبة pybaselines للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pybaselines، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYBASELINES_FUNCS = {
    "بيباسيلينيس_ابي_باسيلين": "pybaselines.api.Baseline",
    "بيباسيلينيس_تو_د_ابي_باسيلين_2_D": "pybaselines.two_d.api.Baseline2D",
    "بيباسيلينيس_سبلين_بسبلين_اربلس": "pybaselines.spline.pspline_arpls",
    "بيباسيلينيس_سبلين_بسبلين_اسبلس": "pybaselines.spline.pspline_aspls",
    "بيباسيلينيس_سبلين_بسبلين_اسلس": "pybaselines.spline.pspline_asls",
    "بيباسيلينيس_سبلين_بسبلين_بربلس": "pybaselines.spline.pspline_brpls",
    "بيباسيلينيس_سبلين_بسبلين_بسالسا": "pybaselines.spline.pspline_psalsa",
    "بيباسيلينيس_سبلين_بسبلين_دربلس": "pybaselines.spline.pspline_drpls",
    "بيباسيلينيس_سبلين_بسبلين_ديربسالسا": "pybaselines.spline.pspline_derpsalsa",
    "بيباسيلينيس_سبلين_بسبلين_لسربلس": "pybaselines.spline.pspline_lsrpls",
    "بيباسيلينيس_سبلين_بسبلين_مبلس": "pybaselines.spline.pspline_mpls",
    "بيباسيلينيس_سبلين_بسبلين_ياربلس": "pybaselines.spline.pspline_iarpls",
    "بيباسيلينيس_سبلين_بسبلين_ياسلس": "pybaselines.spline.pspline_iasls",
    "بيباسيلينيس_سبلين_بسبلين_يربلس": "pybaselines.spline.pspline_airpls",
    "بيباسيلينيس_سبلين_كورنير_كوتينج": "pybaselines.spline.corner_cutting",
    "بيباسيلينيس_سبلين_ميكستور_موديل": "pybaselines.spline.mixture_model",
    "بيباسيلينيس_سبلين_يرسقر": "pybaselines.spline.irsqr",
    "بيباسيلينيس_سموث_بيك_فيلينج": "pybaselines.smooth.peak_filling",
    "بيباسيلينيس_سموث_ريا": "pybaselines.smooth.ria",
    "بيباسيلينيس_سموث_سنيب": "pybaselines.smooth.snip",
    "بيباسيلينيس_سموث_سويما": "pybaselines.smooth.swima",
    "بيباسيلينيس_سموث_نويس_وسيط": "pybaselines.smooth.noise_median",
    "بيباسيلينيس_سموث_يبسا": "pybaselines.smooth.ipsa",
    "بيباسيلينيس_كثير_حدود_بولي": "pybaselines.polynomial.poly",
    "بيباسيلينيس_كثير_حدود_بيناليزيد_بولي": "pybaselines.polynomial.penalized_poly",
    "بيباسيلينيس_كثير_حدود_جولدينديك": "pybaselines.polynomial.goldindec",
    "بيباسيلينيس_كثير_حدود_كوانت_ريج": "pybaselines.polynomial.quant_reg",
    "بيباسيلينيس_كثير_حدود_لويس": "pybaselines.polynomial.loess",
    "بيباسيلينيس_كثير_حدود_مودبولي": "pybaselines.polynomial.modpoly",
    "بيباسيلينيس_كثير_حدود_يمودبولي": "pybaselines.polynomial.imodpoly",
    "بيباسيلينيس_كلاسيفيكاتيون_جولوتفين": "pybaselines.classification.golotvin",
    "بيباسيلينيس_كلاسيفيكاتيون_ديتريتش": "pybaselines.classification.dietrich",
    "بيباسيلينيس_كلاسيفيكاتيون_روبيرباند": "pybaselines.classification.rubberband",
    "بيباسيلينيس_كلاسيفيكاتيون_ستد_ديستريبوتيون": "pybaselines.classification.std_distribution",
    "بيباسيلينيس_كلاسيفيكاتيون_فابك": "pybaselines.classification.fabc",
    "بيباسيلينيس_كلاسيفيكاتيون_فاستشروم": "pybaselines.classification.fastchrom",
    "بيباسيلينيس_كلاسيفيكاتيون_كوت_بر": "pybaselines.classification.cwt_br",
    "بيباسيلينيس_مورفولوجيكال_امورمول": "pybaselines.morphological.amormol",
    "بيباسيلينيس_مورفولوجيكال_توفات": "pybaselines.morphological.tophat",
    "بيباسيلينيس_مورفولوجيكال_جبكد": "pybaselines.morphological.jbcd",
    "بيباسيلينيس_مورفولوجيكال_رولينج_بال": "pybaselines.morphological.rolling_ball",
    "بيباسيلينيس_مورفولوجيكال_مبسبلين": "pybaselines.morphological.mpspline",
    "بيباسيلينيس_مورفولوجيكال_مبلس": "pybaselines.morphological.mpls",
    "بيباسيلينيس_مورفولوجيكال_مور": "pybaselines.morphological.mor",
    "بيباسيلينيس_مورفولوجيكال_مورمول": "pybaselines.morphological.mormol",
    "بيباسيلينيس_مورفولوجيكال_مومف": "pybaselines.morphological.mwmv",
    "بيباسيلينيس_مورفولوجيكال_يمور": "pybaselines.morphological.imor",
    "بيباسيلينيس_ميسك_بيدس": "pybaselines.misc.beads",
    "بيباسيلينيس_ميسك_ينتيرب_بتس": "pybaselines.misc.interp_pts",
    "بيباسيلينيس_وبتيميزيرس_ادابتيف_مينماكس": "pybaselines.optimizers.adaptive_minmax",
    "بيباسيلينيس_وبتيميزيرس_كوستوم_بك": "pybaselines.optimizers.custom_bc",
    "بيباسيلينيس_وبتيميزيرس_كولاب_بلس": "pybaselines.optimizers.collab_pls",
    "بيباسيلينيس_وبتيميزيرس_وبتيميز_يكستينديد_مدى": "pybaselines.optimizers.optimize_extended_range",
    "بيباسيلينيس_وتيلس_باديد_التفاف": "pybaselines.utils.padded_convolve",
    "بيباسيلينيس_وتيلس_باراميتير_وارنينج": "pybaselines.utils.ParameterWarning",
    "بيباسيلينيس_وتيلس_بسبلين_سموث": "pybaselines.utils.pspline_smooth",
    "بيباسيلينيس_وتيلس_جاوسيان": "pybaselines.utils.gaussian",
    "بيباسيلينيس_وتيلس_جاوسيان_2_د": "pybaselines.utils.gaussian2d",
    "بيباسيلينيس_وتيلس_جاوسيان_كيرنيل": "pybaselines.utils.gaussian_kernel",
    "بيباسيلينيس_وتيلس_حشو_يدجيس": "pybaselines.utils.pad_edges",
    "بيباسيلينيس_وتيلس_حشو_يدجيس_2_د": "pybaselines.utils.pad_edges2d",
    "بيباسيلينيس_وتيلس_ريلاتيف_فرق": "pybaselines.utils.relative_difference",
    "بيباسيلينيس_وتيلس_سورتينج_وارنينج": "pybaselines.utils.SortingWarning",
    "بيباسيلينيس_وتيلس_فرق_ماتريكس": "pybaselines.utils.difference_matrix",
    "بيباسيلينيس_وتيلس_وبتيميز_نافذة": "pybaselines.utils.optimize_window",
    "بيباسيلينيس_وتيلس_وهيتاكير_سموث": "pybaselines.utils.whittaker_smooth",
    "بيباسيلينيس_وهيتاكير_اربلس": "pybaselines.whittaker.arpls",
    "بيباسيلينيس_وهيتاكير_اسبلس": "pybaselines.whittaker.aspls",
    "بيباسيلينيس_وهيتاكير_اسلس": "pybaselines.whittaker.asls",
    "بيباسيلينيس_وهيتاكير_بربلس": "pybaselines.whittaker.brpls",
    "بيباسيلينيس_وهيتاكير_بسالسا": "pybaselines.whittaker.psalsa",
    "بيباسيلينيس_وهيتاكير_دربلس": "pybaselines.whittaker.drpls",
    "بيباسيلينيس_وهيتاكير_ديربسالسا": "pybaselines.whittaker.derpsalsa",
    "بيباسيلينيس_وهيتاكير_لسربلس": "pybaselines.whittaker.lsrpls",
    "بيباسيلينيس_وهيتاكير_ياربلس": "pybaselines.whittaker.iarpls",
    "بيباسيلينيس_وهيتاكير_ياسلس": "pybaselines.whittaker.iasls",
    "بيباسيلينيس_وهيتاكير_يربلس": "pybaselines.whittaker.airpls",
}

PYBASELINES_CONSTS = {
}

IMPORT_MODULES = ['pybaselines', 'pybaselines.api', 'pybaselines.classification', 'pybaselines.misc', 'pybaselines.morphological', 'pybaselines.optimizers', 'pybaselines.polynomial', 'pybaselines.smooth', 'pybaselines.spline', 'pybaselines.two_d.api', 'pybaselines.utils', 'pybaselines.whittaker']
IMPORT_CHECK = r"(?<![\w.])(?:pybaselines)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYBASELINES_HELP = [
    "# pybaselines - مكتبة pybaselines للغة APL",
]

_PYBASELINES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pybaselines_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYBASELINES_CONSTS:
        return PYBASELINES_CONSTS[word]
    if word in PYBASELINES_FUNCS:
        return PYBASELINES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYBASELINES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYBASELINES_TOKEN.sub(_pybaselines_replace, text)

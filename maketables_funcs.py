"""مولّد تلقائياً — مكتبة maketables لـ APL.

مكتبة maketables للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية maketables، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAKETABLES_FUNCS = {
    "ماكيتابليس_بتابل_B_تابل": "maketables.btable.BTable",
    "ماكيتابليس_بيستاتا_يكستراكتور_بي_ستاتا_يكستراكتور": "maketables.pystata_extractor.PyStataExtractor",
    "ماكيتابليس_بيستاتا_يكستراكتور_بي_ستاتا_يكستراكتور_افتراضي_حالة_مفاتيح": "maketables.pystata_extractor.PyStataExtractor.default_stat_keys",
    "ماكيتابليس_بيستاتا_يكستراكتور_بي_ستاتا_يكستراكتور_حالة": "maketables.pystata_extractor.PyStataExtractor.stat",
    "ماكيتابليس_بيستاتا_يكستراكتور_بي_ستاتا_يكستراكتور_حالة_لابيلس": "maketables.pystata_extractor.PyStataExtractor.stat_labels",
    "ماكيتابليس_بيستاتا_يكستراكتور_بي_ستاتا_يكستراكتور_ديبفار": "maketables.pystata_extractor.PyStataExtractor.depvar",
    "ماكيتابليس_بيستاتا_يكستراكتور_بي_ستاتا_يكستراكتور_سوبورتيد_إحصاءات": "maketables.pystata_extractor.PyStataExtractor.supported_stats",
    "ماكيتابليس_بيستاتا_يكستراكتور_بي_ستاتا_يكستراكتور_عينة_قسّم": "maketables.pystata_extractor.PyStataExtractor.sample_split",
    "ماكيتابليس_بيستاتا_يكستراكتور_بي_ستاتا_يكستراكتور_فار_لابيلس": "maketables.pystata_extractor.PyStataExtractor.var_labels",
    "ماكيتابليس_بيستاتا_يكستراكتور_بي_ستاتا_يكستراكتور_فكوف_معلومات": "maketables.pystata_extractor.PyStataExtractor.vcov_info",
    "ماكيتابليس_بيستاتا_يكستراكتور_بي_ستاتا_يكستراكتور_فيكسيف_نص": "maketables.pystata_extractor.PyStataExtractor.fixef_string",
    "ماكيتابليس_بيستاتا_يكستراكتور_بي_ستاتا_يكستراكتور_كان_هاندل": "maketables.pystata_extractor.PyStataExtractor.can_handle",
    "ماكيتابليس_بيستاتا_يكستراكتور_بي_ستاتا_يكستراكتور_كويف_تابل": "maketables.pystata_extractor.PyStataExtractor.coef_table",
    "ماكيتابليس_بيستاتا_يكستراكتور_رستاتا": "maketables.pystata_extractor.rstata",
    "ماكيتابليس_بيستاتا_يكستراكتور_ستاتا_نتيجة_غلاف": "maketables.pystata_extractor.StataResultWrapper",
    "ماكيتابليس_بيستاتا_يكستراكتور_ستاتا_نتيجة_غلاف_فروم_كورينت": "maketables.pystata_extractor.StataResultWrapper.from_current",
    "ماكيتابليس_بيستاتا_يكستراكتور_يكستراكت_كورينت_ستاتا_ريسولتس": "maketables.pystata_extractor.extract_current_stata_results",
    "ماكيتابليس_دتابل_D_تابل": "maketables.dtable.DTable",
    "ماكيتابليس_سيمبولس_ترانسلات_سيمبولس": "maketables.symbols.translate_symbols",
    "ماكيتابليس_متابل_M_تابل": "maketables.mtable.MTable",
    "ماكيتابليس_متابل_M_تابل_حدّث_تيبست": "maketables.mtable.MTable.update_typst",
    "ماكيتابليس_متابل_M_تابل_حدّث_تيكس": "maketables.mtable.MTable.update_tex",
    "ماكيتابليس_متابل_M_تابل_حدّث_دوكس": "maketables.mtable.MTable.update_docx",
    "ماكيتابليس_متابل_M_تابل_ساف": "maketables.mtable.MTable.save",
    "ماكيتابليس_متابل_M_تابل_ماك": "maketables.mtable.MTable.make",
    "ماكيتابليس_يتابل_E_تابل": "maketables.etable.ETable",
    "ماكيتابليس_يكستراكتورس_امسح_يكستراكتورس": "maketables.extractors.clear_extractors",
    "ماكيتابليس_يكستراكتورس_بلوجين_يكستراكتور": "maketables.extractors.PluginExtractor",
    "ماكيتابليس_يكستراكتورس_بلوجين_يكستراكتور_افتراضي_حالة_مفاتيح": "maketables.extractors.PluginExtractor.default_stat_keys",
    "ماكيتابليس_يكستراكتورس_بلوجين_يكستراكتور_حالة": "maketables.extractors.PluginExtractor.stat",
    "ماكيتابليس_يكستراكتورس_بلوجين_يكستراكتور_حالة_لابيلس": "maketables.extractors.PluginExtractor.stat_labels",
    "ماكيتابليس_يكستراكتورس_بلوجين_يكستراكتور_ديبفار": "maketables.extractors.PluginExtractor.depvar",
    "ماكيتابليس_يكستراكتورس_بلوجين_يكستراكتور_سوبورتيد_إحصاءات": "maketables.extractors.PluginExtractor.supported_stats",
    "ماكيتابليس_يكستراكتورس_بلوجين_يكستراكتور_عينة_قسّم": "maketables.extractors.PluginExtractor.sample_split",
    "ماكيتابليس_يكستراكتورس_بلوجين_يكستراكتور_فار_لابيلس": "maketables.extractors.PluginExtractor.var_labels",
    "ماكيتابليس_يكستراكتورس_بلوجين_يكستراكتور_فكوف_معلومات": "maketables.extractors.PluginExtractor.vcov_info",
    "ماكيتابليس_يكستراكتورس_بلوجين_يكستراكتور_فيكسيف_نص": "maketables.extractors.PluginExtractor.fixef_string",
    "ماكيتابليس_يكستراكتورس_بلوجين_يكستراكتور_كان_هاندل": "maketables.extractors.PluginExtractor.can_handle",
    "ماكيتابليس_يكستراكتورس_بلوجين_يكستراكتور_كويف_تابل": "maketables.extractors.PluginExtractor.coef_table",
    "ماكيتابليس_يكستراكتورس_بي_فيكسيست_يكستراكتور": "maketables.extractors.PyFixestExtractor",
    "ماكيتابليس_يكستراكتورس_بي_فيكسيست_يكستراكتور_افتراضي_حالة_مفاتيح": "maketables.extractors.PyFixestExtractor.default_stat_keys",
    "ماكيتابليس_يكستراكتورس_بي_فيكسيست_يكستراكتور_حالة": "maketables.extractors.PyFixestExtractor.stat",
    "ماكيتابليس_يكستراكتورس_بي_فيكسيست_يكستراكتور_حالة_لابيلس": "maketables.extractors.PyFixestExtractor.stat_labels",
    "ماكيتابليس_يكستراكتورس_بي_فيكسيست_يكستراكتور_ديبفار": "maketables.extractors.PyFixestExtractor.depvar",
    "ماكيتابليس_يكستراكتورس_بي_فيكسيست_يكستراكتور_سوبورتيد_إحصاءات": "maketables.extractors.PyFixestExtractor.supported_stats",
    "ماكيتابليس_يكستراكتورس_بي_فيكسيست_يكستراكتور_عينة_قسّم": "maketables.extractors.PyFixestExtractor.sample_split",
    "ماكيتابليس_يكستراكتورس_بي_فيكسيست_يكستراكتور_فار_لابيلس": "maketables.extractors.PyFixestExtractor.var_labels",
    "ماكيتابليس_يكستراكتورس_بي_فيكسيست_يكستراكتور_فكوف_معلومات": "maketables.extractors.PyFixestExtractor.vcov_info",
    "ماكيتابليس_يكستراكتورس_بي_فيكسيست_يكستراكتور_فيكسيف_نص": "maketables.extractors.PyFixestExtractor.fixef_string",
    "ماكيتابليس_يكستراكتورس_بي_فيكسيست_يكستراكتور_كان_هاندل": "maketables.extractors.PyFixestExtractor.can_handle",
    "ماكيتابليس_يكستراكتورس_بي_فيكسيست_يكستراكتور_كويف_تابل": "maketables.extractors.PyFixestExtractor.coef_table",
    "ماكيتابليس_يكستراكتورس_جلب_يكستراكتور": "maketables.extractors.get_extractor",
    "ماكيتابليس_يكستراكتورس_ريجيستير_يكستراكتور": "maketables.extractors.register_extractor",
    "ماكيتابليس_يكستراكتورس_ستاتسموديلس_يكستراكتور": "maketables.extractors.StatsmodelsExtractor",
    "ماكيتابليس_يكستراكتورس_ستاتسموديلس_يكستراكتور_افتراضي_حالة_مفاتيح": "maketables.extractors.StatsmodelsExtractor.default_stat_keys",
    "ماكيتابليس_يكستراكتورس_ستاتسموديلس_يكستراكتور_حالة": "maketables.extractors.StatsmodelsExtractor.stat",
    "ماكيتابليس_يكستراكتورس_ستاتسموديلس_يكستراكتور_حالة_لابيلس": "maketables.extractors.StatsmodelsExtractor.stat_labels",
    "ماكيتابليس_يكستراكتورس_ستاتسموديلس_يكستراكتور_ديبفار": "maketables.extractors.StatsmodelsExtractor.depvar",
    "ماكيتابليس_يكستراكتورس_ستاتسموديلس_يكستراكتور_سوبورتيد_إحصاءات": "maketables.extractors.StatsmodelsExtractor.supported_stats",
    "ماكيتابليس_يكستراكتورس_ستاتسموديلس_يكستراكتور_عينة_قسّم": "maketables.extractors.StatsmodelsExtractor.sample_split",
    "ماكيتابليس_يكستراكتورس_ستاتسموديلس_يكستراكتور_فار_لابيلس": "maketables.extractors.StatsmodelsExtractor.var_labels",
    "ماكيتابليس_يكستراكتورس_ستاتسموديلس_يكستراكتور_فكوف_معلومات": "maketables.extractors.StatsmodelsExtractor.vcov_info",
    "ماكيتابليس_يكستراكتورس_ستاتسموديلس_يكستراكتور_فيكسيف_نص": "maketables.extractors.StatsmodelsExtractor.fixef_string",
    "ماكيتابليس_يكستراكتورس_ستاتسموديلس_يكستراكتور_كان_هاندل": "maketables.extractors.StatsmodelsExtractor.can_handle",
    "ماكيتابليس_يكستراكتورس_ستاتسموديلس_يكستراكتور_كويف_تابل": "maketables.extractors.StatsmodelsExtractor.coef_table",
    "ماكيتابليس_يكستراكتورس_ليفيلينيس_يكستراكتور": "maketables.extractors.LifelinesExtractor",
    "ماكيتابليس_يكستراكتورس_ليفيلينيس_يكستراكتور_افتراضي_حالة_مفاتيح": "maketables.extractors.LifelinesExtractor.default_stat_keys",
    "ماكيتابليس_يكستراكتورس_ليفيلينيس_يكستراكتور_حالة": "maketables.extractors.LifelinesExtractor.stat",
    "ماكيتابليس_يكستراكتورس_ليفيلينيس_يكستراكتور_حالة_لابيلس": "maketables.extractors.LifelinesExtractor.stat_labels",
    "ماكيتابليس_يكستراكتورس_ليفيلينيس_يكستراكتور_ديبفار": "maketables.extractors.LifelinesExtractor.depvar",
    "ماكيتابليس_يكستراكتورس_ليفيلينيس_يكستراكتور_سوبورتيد_إحصاءات": "maketables.extractors.LifelinesExtractor.supported_stats",
    "ماكيتابليس_يكستراكتورس_ليفيلينيس_يكستراكتور_عينة_قسّم": "maketables.extractors.LifelinesExtractor.sample_split",
    "ماكيتابليس_يكستراكتورس_ليفيلينيس_يكستراكتور_فار_لابيلس": "maketables.extractors.LifelinesExtractor.var_labels",
    "ماكيتابليس_يكستراكتورس_ليفيلينيس_يكستراكتور_فكوف_معلومات": "maketables.extractors.LifelinesExtractor.vcov_info",
    "ماكيتابليس_يكستراكتورس_ليفيلينيس_يكستراكتور_فيكسيف_نص": "maketables.extractors.LifelinesExtractor.fixef_string",
    "ماكيتابليس_يكستراكتورس_ليفيلينيس_يكستراكتور_كان_هاندل": "maketables.extractors.LifelinesExtractor.can_handle",
    "ماكيتابليس_يكستراكتورس_ليفيلينيس_يكستراكتور_كويف_تابل": "maketables.extractors.LifelinesExtractor.coef_table",
    "ماكيتابليس_يكستراكتورس_لينيرموديلس_يكستراكتور": "maketables.extractors.LinearmodelsExtractor",
    "ماكيتابليس_يكستراكتورس_لينيرموديلس_يكستراكتور_افتراضي_حالة_مفاتيح": "maketables.extractors.LinearmodelsExtractor.default_stat_keys",
    "ماكيتابليس_يكستراكتورس_لينيرموديلس_يكستراكتور_حالة": "maketables.extractors.LinearmodelsExtractor.stat",
    "ماكيتابليس_يكستراكتورس_لينيرموديلس_يكستراكتور_حالة_لابيلس": "maketables.extractors.LinearmodelsExtractor.stat_labels",
    "ماكيتابليس_يكستراكتورس_لينيرموديلس_يكستراكتور_ديبفار": "maketables.extractors.LinearmodelsExtractor.depvar",
    "ماكيتابليس_يكستراكتورس_لينيرموديلس_يكستراكتور_سوبورتيد_إحصاءات": "maketables.extractors.LinearmodelsExtractor.supported_stats",
    "ماكيتابليس_يكستراكتورس_لينيرموديلس_يكستراكتور_عينة_قسّم": "maketables.extractors.LinearmodelsExtractor.sample_split",
    "ماكيتابليس_يكستراكتورس_لينيرموديلس_يكستراكتور_فار_لابيلس": "maketables.extractors.LinearmodelsExtractor.var_labels",
    "ماكيتابليس_يكستراكتورس_لينيرموديلس_يكستراكتور_فكوف_معلومات": "maketables.extractors.LinearmodelsExtractor.vcov_info",
    "ماكيتابليس_يكستراكتورس_لينيرموديلس_يكستراكتور_فيكسيف_نص": "maketables.extractors.LinearmodelsExtractor.fixef_string",
    "ماكيتابليس_يكستراكتورس_لينيرموديلس_يكستراكتور_كان_هاندل": "maketables.extractors.LinearmodelsExtractor.can_handle",
    "ماكيتابليس_يكستراكتورس_لينيرموديلس_يكستراكتور_كويف_تابل": "maketables.extractors.LinearmodelsExtractor.coef_table",
    "ماكيتابليس_يكستراكتورس_موديل_يكستراكتور": "maketables.extractors.ModelExtractor",
    "ماكيتابليس_يكستراكتورس_موديل_يكستراكتور_افتراضي_حالة_مفاتيح": "maketables.extractors.ModelExtractor.default_stat_keys",
    "ماكيتابليس_يكستراكتورس_موديل_يكستراكتور_حالة": "maketables.extractors.ModelExtractor.stat",
    "ماكيتابليس_يكستراكتورس_موديل_يكستراكتور_حالة_لابيلس": "maketables.extractors.ModelExtractor.stat_labels",
    "ماكيتابليس_يكستراكتورس_موديل_يكستراكتور_ديبفار": "maketables.extractors.ModelExtractor.depvar",
    "ماكيتابليس_يكستراكتورس_موديل_يكستراكتور_سوبورتيد_إحصاءات": "maketables.extractors.ModelExtractor.supported_stats",
    "ماكيتابليس_يكستراكتورس_موديل_يكستراكتور_عينة_قسّم": "maketables.extractors.ModelExtractor.sample_split",
    "ماكيتابليس_يكستراكتورس_موديل_يكستراكتور_فار_لابيلس": "maketables.extractors.ModelExtractor.var_labels",
    "ماكيتابليس_يكستراكتورس_موديل_يكستراكتور_فكوف_معلومات": "maketables.extractors.ModelExtractor.vcov_info",
    "ماكيتابليس_يكستراكتورس_موديل_يكستراكتور_فيكسيف_نص": "maketables.extractors.ModelExtractor.fixef_string",
    "ماكيتابليس_يكستراكتورس_موديل_يكستراكتور_كان_هاندل": "maketables.extractors.ModelExtractor.can_handle",
    "ماكيتابليس_يكستراكتورس_موديل_يكستراكتور_كويف_تابل": "maketables.extractors.ModelExtractor.coef_table",
    "ماكيتابليس_يكستراكتورس_ينسبيكت_موديل": "maketables.extractors.inspect_model",
    "ماكيتابليس_يمبورتدتا_جلب_فار_لابيلس": "maketables.importdta.get_var_labels",
    "ماكيتابليس_يمبورتدتا_ضبط_فار_لابيلس": "maketables.importdta.set_var_labels",
    "ماكيتابليس_يمبورتدتا_يكسبورت_دتا": "maketables.importdta.export_dta",
    "ماكيتابليس_يمبورتدتا_يمبورت_دتا": "maketables.importdta.import_dta",
}

MAKETABLES_CONSTS = {
    "ماكيتابليس_بتابل_HAS_بيفيكسيست": "maketables.btable.HAS_PYFIXEST",
    "ماكيتابليس_بيستاتا_افيلابل": "maketables.PYSTATA_AVAILABLE",
    "ماكيتابليس_بيستاتا_يكستراكتور_بيستاتا_افيلابل": "maketables.pystata_extractor.PYSTATA_AVAILABLE",
    "ماكيتابليس_متابل_M_تابل_افتراضي_NOTES": "maketables.mtable.MTable.DEFAULT_NOTES",
    "ماكيتابليس_متابل_M_تابل_افتراضي_SAVE_TYPE": "maketables.mtable.MTable.DEFAULT_SAVE_TYPE",
    "ماكيتابليس_متابل_M_تابل_افتراضي_رجراوب_SEP": "maketables.mtable.MTable.DEFAULT_RGROUP_SEP",
    "ماكيتابليس_متابل_M_تابل_افتراضي_رجراوب_ديسبلي": "maketables.mtable.MTable.DEFAULT_RGROUP_DISPLAY",
    "ماكيتابليس_متابل_M_تابل_افتراضي_ريبلاك": "maketables.mtable.MTable.DEFAULT_REPLACE",
    "ماكيتابليس_يتابل_E_تابل_افتراضي_CAT_تيمبلات": "maketables.etable.ETable.DEFAULT_CAT_TEMPLATE",
    "ماكيتابليس_يتابل_E_تابل_افتراضي_COEF_FMT": "maketables.etable.ETable.DEFAULT_COEF_FMT",
    "ماكيتابليس_يتابل_E_تابل_افتراضي_HEAD_ORDER": "maketables.etable.ETable.DEFAULT_HEAD_ORDER",
    "ماكيتابليس_يتابل_E_تابل_افتراضي_SHOW_FE": "maketables.etable.ETable.DEFAULT_SHOW_FE",
    "ماكيتابليس_يتابل_E_تابل_افتراضي_SHOW_SE_TYPE": "maketables.etable.ETable.DEFAULT_SHOW_SE_TYPE",
    "ماكيتابليس_يتابل_E_تابل_افتراضي_STATS_ORDER": "maketables.etable.ETable.DEFAULT_STATS_ORDER",
    "ماكيتابليس_يتابل_E_تابل_افتراضي_لينيبريك": "maketables.etable.ETable.DEFAULT_LINEBREAK",
}

IMPORT_MODULES = ['maketables', 'maketables.btable', 'maketables.dtable', 'maketables.etable', 'maketables.extractors', 'maketables.importdta', 'maketables.mtable', 'maketables.pystata_extractor', 'maketables.symbols']
IMPORT_CHECK = r"(?<![\w.])(?:maketables)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAKETABLES_HELP = [
    "# maketables - مكتبة maketables للغة APL",
]

_MAKETABLES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _maketables_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAKETABLES_CONSTS:
        return MAKETABLES_CONSTS[word]
    if word in MAKETABLES_FUNCS:
        return MAKETABLES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAKETABLES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAKETABLES_TOKEN.sub(_maketables_replace, text)

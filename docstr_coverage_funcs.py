"""مولّد تلقائياً — مكتبة docstr_coverage لـ APL.

مكتبة docstr_coverage للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية docstr_coverage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DOCSTR_COVERAGE_FUNCS = {
    "دوكستر_كوفيراج_إعداد_ملف_ضبط_إعداد_ديفاولتس": "docstr_coverage.config_file.set_config_defaults",
    "دوكستر_كوفيراج_بادج_بادج": "docstr_coverage.badge.Badge",
    "دوكستر_كوفيراج_بادج_بادج_ساف": "docstr_coverage.badge.Badge.save",
    "دوكستر_كوفيراج_برينتيرس_برينت_سطر": "docstr_coverage.printers.print_line",
    "دوكستر_كوفيراج_برينتيرس_ليجاسي_برينتير": "docstr_coverage.printers.LegacyPrinter",
    "دوكستر_كوفيراج_برينتيرس_ليجاسي_برينتير_برينت": "docstr_coverage.printers.LegacyPrinter.print",
    "دوكستر_كوفيراج_فيسيتور_دوك_نص_كوفيراج_فيسيتور": "docstr_coverage.visitor.DocStringCoverageVisitor",
    "دوكستر_كوفيراج_فيسيتور_دوك_نص_كوفيراج_فيسيتور_فيسيت_اسينك_فونكتيون_ديف": "docstr_coverage.visitor.DocStringCoverageVisitor.visit_AsyncFunctionDef",
    "دوكستر_كوفيراج_فيسيتور_دوك_نص_كوفيراج_فيسيتور_فيسيت_فونكتيون_ديف": "docstr_coverage.visitor.DocStringCoverageVisitor.visit_FunctionDef",
    "دوكستر_كوفيراج_فيسيتور_دوك_نص_كوفيراج_فيسيتور_فيسيت_كلاس_ديف": "docstr_coverage.visitor.DocStringCoverageVisitor.visit_ClassDef",
    "دوكستر_كوفيراج_فيسيتور_دوك_نص_كوفيراج_فيسيتور_فيسيت_مودول": "docstr_coverage.visitor.DocStringCoverageVisitor.visit_Module",
    "دوكستر_كوفيراج_كلي_بارس_يجنور_باتيرنس_فروم_قاموس": "docstr_coverage.cli.parse_ignore_patterns_from_dict",
    "دوكستر_كوفيراج_كلي_بارس_يجنور_ناميس_ملف": "docstr_coverage.cli.parse_ignore_names_file",
    "دوكستر_كوفيراج_كلي_دو_تضمين_فيليباث": "docstr_coverage.cli.do_include_filepath",
    "دوكستر_كوفيراج_كلي_كوليكت_فيليباثس": "docstr_coverage.cli.collect_filepaths",
    "دوكستر_كوفيراج_كوفيراج_اناليز": "docstr_coverage.coverage.analyze",
    "دوكستر_كوفيراج_كوفيراج_جلب_دوكسترينج_كوفيراج": "docstr_coverage.coverage.get_docstring_coverage",
    "دوكستر_كوفيراج_نتيجة_كوليكتيون_اجريجاتيد_عدد": "docstr_coverage.result_collection.AggregatedCount",
    "دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف": "docstr_coverage.result_collection.File",
    "دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف_ستاتوس": "docstr_coverage.result_collection.FileStatus",
    "دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف_عدد": "docstr_coverage.result_collection.FileCount",
    "دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف_عدد_اجريجات": "docstr_coverage.result_collection.File.count_aggregate",
    "دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف_عدد_فاوند_نيديد_دوكستر": "docstr_coverage.result_collection.FileCount.found_needed_docstr",
    "دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف_عدد_فاوند_يمبتي_ملف": "docstr_coverage.result_collection.FileCount.found_empty_file",
    "دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف_عدد_ميسيد_نيديد_دوكسترينج": "docstr_coverage.result_collection.FileCount.missed_needed_docstring",
    "دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف_كوليكت_دوكسترينج": "docstr_coverage.result_collection.File.collect_docstring",
    "دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف_كوليكت_مودول_دوكسترينج": "docstr_coverage.result_collection.File.collect_module_docstring",
    "دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف_يكسبيكتيد_دوكسترينجس": "docstr_coverage.result_collection.File.expected_docstrings",
    "دوكستر_كوفيراج_نتيجة_كوليكتيون_نتيجة_كوليكتيون": "docstr_coverage.result_collection.ResultCollection",
    "دوكستر_كوفيراج_نتيجة_كوليكتيون_نتيجة_كوليكتيون_إلى_ليجاسي": "docstr_coverage.result_collection.ResultCollection.to_legacy",
    "دوكستر_كوفيراج_نتيجة_كوليكتيون_نتيجة_كوليكتيون_جلب_ملف": "docstr_coverage.result_collection.ResultCollection.get_file",
    "دوكستر_كوفيراج_نتيجة_كوليكتيون_نتيجة_كوليكتيون_عدد_اجريجات": "docstr_coverage.result_collection.ResultCollection.count_aggregate",
    "دوكستر_كوفيراج_نتيجة_كوليكتيون_نتيجة_كوليكتيون_فيليس": "docstr_coverage.result_collection.ResultCollection.files",
    "دوكستر_كوفيراج_نتيجة_كوليكتيون_يكسبيكتيد_دوكسترينج": "docstr_coverage.result_collection.ExpectedDocstring",
    "دوكستر_كوفيراج_يجنور_إعداد_يجنور_إعداد": "docstr_coverage.ignore_config.IgnoreConfig",
}

DOCSTR_COVERAGE_CONSTS = {
}

IMPORT_MODULES = ['docstr_coverage', 'docstr_coverage.badge', 'docstr_coverage.cli', 'docstr_coverage.config_file', 'docstr_coverage.coverage', 'docstr_coverage.ignore_config', 'docstr_coverage.printers', 'docstr_coverage.result_collection', 'docstr_coverage.visitor']
IMPORT_CHECK = r"(?<![\w.])(?:docstr_coverage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DOCSTR_COVERAGE_HELP = [
    "# docstr_coverage - مكتبة docstr_coverage للغة APL",
]

_DOCSTR_COVERAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _docstr_coverage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DOCSTR_COVERAGE_CONSTS:
        return DOCSTR_COVERAGE_CONSTS[word]
    if word in DOCSTR_COVERAGE_FUNCS:
        return DOCSTR_COVERAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DOCSTR_COVERAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DOCSTR_COVERAGE_TOKEN.sub(_docstr_coverage_replace, text)

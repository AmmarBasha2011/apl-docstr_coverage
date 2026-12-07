# مكتبة docstr_coverage للغة APL

مكتبة docstr_coverage للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `docstr_coverage`.

## التثبيت

```
عمار مكتبة تحميل docstr_coverage
```

أو من داخل مشروعك:

```apl
استورد docstr_coverage
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `docstr_coverage`، فلازم تكون متسطبة:

```
pip install docstr-coverage
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 35، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دوكستر_كوفيراج_إعداد_ملف_ضبط_إعداد_ديفاولتس` | `docstr_coverage.config_file.set_config_defaults` | دالة |
| `دوكستر_كوفيراج_بادج_بادج` | `docstr_coverage.badge.Badge` | دالة |
| `دوكستر_كوفيراج_بادج_بادج_ساف` | `docstr_coverage.badge.Badge.save` | دالة |
| `دوكستر_كوفيراج_برينتيرس_برينت_سطر` | `docstr_coverage.printers.print_line` | دالة |
| `دوكستر_كوفيراج_برينتيرس_ليجاسي_برينتير` | `docstr_coverage.printers.LegacyPrinter` | دالة |
| `دوكستر_كوفيراج_برينتيرس_ليجاسي_برينتير_برينت` | `docstr_coverage.printers.LegacyPrinter.print` | دالة |
| `دوكستر_كوفيراج_فيسيتور_دوك_نص_كوفيراج_فيسيتور` | `docstr_coverage.visitor.DocStringCoverageVisitor` | دالة |
| `دوكستر_كوفيراج_فيسيتور_دوك_نص_كوفيراج_فيسيتور_فيسيت_اسينك_فونكتيون_ديف` | `docstr_coverage.visitor.DocStringCoverageVisitor.visit_AsyncFunctionDef` | دالة |
| `دوكستر_كوفيراج_فيسيتور_دوك_نص_كوفيراج_فيسيتور_فيسيت_فونكتيون_ديف` | `docstr_coverage.visitor.DocStringCoverageVisitor.visit_FunctionDef` | دالة |
| `دوكستر_كوفيراج_فيسيتور_دوك_نص_كوفيراج_فيسيتور_فيسيت_كلاس_ديف` | `docstr_coverage.visitor.DocStringCoverageVisitor.visit_ClassDef` | دالة |
| `دوكستر_كوفيراج_فيسيتور_دوك_نص_كوفيراج_فيسيتور_فيسيت_مودول` | `docstr_coverage.visitor.DocStringCoverageVisitor.visit_Module` | دالة |
| `دوكستر_كوفيراج_كلي_بارس_يجنور_باتيرنس_فروم_قاموس` | `docstr_coverage.cli.parse_ignore_patterns_from_dict` | دالة |
| `دوكستر_كوفيراج_كلي_بارس_يجنور_ناميس_ملف` | `docstr_coverage.cli.parse_ignore_names_file` | دالة |
| `دوكستر_كوفيراج_كلي_دو_تضمين_فيليباث` | `docstr_coverage.cli.do_include_filepath` | دالة |
| `دوكستر_كوفيراج_كلي_كوليكت_فيليباثس` | `docstr_coverage.cli.collect_filepaths` | دالة |
| `دوكستر_كوفيراج_كوفيراج_اناليز` | `docstr_coverage.coverage.analyze` | دالة |
| `دوكستر_كوفيراج_كوفيراج_جلب_دوكسترينج_كوفيراج` | `docstr_coverage.coverage.get_docstring_coverage` | دالة |
| `دوكستر_كوفيراج_نتيجة_كوليكتيون_اجريجاتيد_عدد` | `docstr_coverage.result_collection.AggregatedCount` | دالة |
| `دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف` | `docstr_coverage.result_collection.File` | دالة |
| `دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف_ستاتوس` | `docstr_coverage.result_collection.FileStatus` | دالة |
| `دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف_عدد` | `docstr_coverage.result_collection.FileCount` | دالة |
| `دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف_عدد_اجريجات` | `docstr_coverage.result_collection.File.count_aggregate` | دالة |
| `دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف_عدد_فاوند_نيديد_دوكستر` | `docstr_coverage.result_collection.FileCount.found_needed_docstr` | دالة |
| `دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف_عدد_فاوند_يمبتي_ملف` | `docstr_coverage.result_collection.FileCount.found_empty_file` | دالة |
| `دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف_عدد_ميسيد_نيديد_دوكسترينج` | `docstr_coverage.result_collection.FileCount.missed_needed_docstring` | دالة |
| `دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف_كوليكت_دوكسترينج` | `docstr_coverage.result_collection.File.collect_docstring` | دالة |
| `دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف_كوليكت_مودول_دوكسترينج` | `docstr_coverage.result_collection.File.collect_module_docstring` | دالة |
| `دوكستر_كوفيراج_نتيجة_كوليكتيون_ملف_يكسبيكتيد_دوكسترينجس` | `docstr_coverage.result_collection.File.expected_docstrings` | دالة |
| `دوكستر_كوفيراج_نتيجة_كوليكتيون_نتيجة_كوليكتيون` | `docstr_coverage.result_collection.ResultCollection` | دالة |
| `دوكستر_كوفيراج_نتيجة_كوليكتيون_نتيجة_كوليكتيون_إلى_ليجاسي` | `docstr_coverage.result_collection.ResultCollection.to_legacy` | دالة |
| `دوكستر_كوفيراج_نتيجة_كوليكتيون_نتيجة_كوليكتيون_جلب_ملف` | `docstr_coverage.result_collection.ResultCollection.get_file` | دالة |
| `دوكستر_كوفيراج_نتيجة_كوليكتيون_نتيجة_كوليكتيون_عدد_اجريجات` | `docstr_coverage.result_collection.ResultCollection.count_aggregate` | دالة |
| `دوكستر_كوفيراج_نتيجة_كوليكتيون_نتيجة_كوليكتيون_فيليس` | `docstr_coverage.result_collection.ResultCollection.files` | دالة |
| `دوكستر_كوفيراج_نتيجة_كوليكتيون_يكسبيكتيد_دوكسترينج` | `docstr_coverage.result_collection.ExpectedDocstring` | دالة |
| `دوكستر_كوفيراج_يجنور_إعداد_يجنور_إعداد` | `docstr_coverage.ignore_config.IgnoreConfig` | دالة |

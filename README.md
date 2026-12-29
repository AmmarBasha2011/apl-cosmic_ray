Last updated: 2026-12-04

# مكتبة cosmic_ray للغة APL

مكتبة cosmic_ray للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cosmic_ray`.

## التثبيت

```
عمار مكتبة تحميل cosmic_ray
```

أو من داخل مشروعك:

```apl
استورد cosmic_ray
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cosmic_ray`، فلازم تكون متسطبة:

```
pip install cosmic_ray
```

## الكلمات اللي بتضيفها

**170 عنصراً عربياً** (الدوال: 162، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوسميك_ري_إعداد_إعداد_خطأ` | `cosmic_ray.config.ConfigError` | دالة |
| `كوسميك_ري_إعداد_إعداد_قاموس` | `cosmic_ray.config.ConfigDict` | دالة |
| `كوسميك_ري_إعداد_إعداد_قاموس_سوب` | `cosmic_ray.config.ConfigDict.sub` | دالة |
| `كوسميك_ري_إعداد_إعداد_قيمة_خطأ` | `cosmic_ray.config.ConfigValueError` | دالة |
| `كوسميك_ري_إعداد_إعداد_مفتاح_خطأ` | `cosmic_ray.config.ConfigKeyError` | دالة |
| `كوسميك_ري_إعداد_حمّل_إعداد` | `cosmic_ray.config.load_config` | دالة |
| `كوسميك_ري_إعداد_ديسيرياليز_إعداد` | `cosmic_ray.config.deserialize_config` | دالة |
| `كوسميك_ري_إعداد_سيرياليز_إعداد` | `cosmic_ray.config.serialize_config` | دالة |
| `كوسميك_ري_است_است_كويري_AST_كويري` | `cosmic_ray.ast.ast_query.ASTQuery` | دالة |
| `كوسميك_ري_است_است_كويري_AST_كويري_جلب_ديفينيتيون_اسم` | `cosmic_ray.ast.ast_query.ASTQuery.get_definition_name` | دالة |
| `كوسميك_ري_است_است_كويري_AST_كويري_طابق` | `cosmic_ray.ast.ast_query.ASTQuery.match` | دالة |
| `كوسميك_ري_است_است_كويري_AST_كويري_وبتيونال` | `cosmic_ray.ast.ast_query.ASTQueryOptional` | دالة |
| `كوسميك_ري_است_است_نوديس` | `cosmic_ray.ast.ast_nodes` | دالة |
| `كوسميك_ري_است_جلب_است` | `cosmic_ray.ast.get_ast` | دالة |
| `كوسميك_ري_است_جلب_است_فروم_مسار` | `cosmic_ray.ast.get_ast_from_path` | دالة |
| `كوسميك_ري_است_فرّغ_نود` | `cosmic_ray.ast.dump_node` | دالة |
| `كوسميك_ري_است_فيسيتور` | `cosmic_ray.ast.Visitor` | دالة |
| `كوسميك_ري_است_فيسيتور_فيسيت` | `cosmic_ray.ast.Visitor.visit` | دالة |
| `كوسميك_ري_است_فيسيتور_والك` | `cosmic_ray.ast.Visitor.walk` | دالة |
| `كوسميك_ري_است_هل_رقم` | `cosmic_ray.ast.is_number` | دالة |
| `كوسميك_ري_است_هل_لاشيء` | `cosmic_ray.ast.is_none` | دالة |
| `كوسميك_ري_بروجريس_بروجريس_ريبورتير` | `cosmic_ray.progress.progress_reporter` | دالة |
| `كوسميك_ري_بروجريس_ريبورت_بروجريس` | `cosmic_ray.progress.report_progress` | دالة |
| `كوسميك_ري_بروجريس_ريبورتس_بروجريس` | `cosmic_ray.progress.reports_progress` | دالة |
| `كوسميك_ري_بروجريس_ونينستال_بروجريس_ريبورتير` | `cosmic_ray.progress.uninstall_progress_reporter` | دالة |
| `كوسميك_ري_بروجريس_ينستال_بروجريس_ريبورتير` | `cosmic_ray.progress.install_progress_reporter` | دالة |
| `كوسميك_ري_بلوجينس_جلب_ديستريبوتور` | `cosmic_ray.plugins.get_distributor` | دالة |
| `كوسميك_ري_بلوجينس_جلب_وبيراتور` | `cosmic_ray.plugins.get_operator` | دالة |
| `كوسميك_ري_بلوجينس_ديستريبوتور_ناميس` | `cosmic_ray.plugins.distributor_names` | دالة |
| `كوسميك_ري_بلوجينس_وبيراتور_ناميس` | `cosmic_ray.plugins.operator_names` | دالة |
| `كوسميك_ري_تولس_ريبورت_ديسبلي_ورك_عنصر` | `cosmic_ray.tools.report.display_work_item` | دالة |
| `كوسميك_ري_تولس_سورفيفال_معدل_سورفيفال_معدل` | `cosmic_ray.tools.survival_rate.survival_rate` | دالة |
| `كوسميك_ري_تولس_سورفيفال_معدل_كيلس_عدد` | `cosmic_ray.tools.survival_rate.kills_count` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_براجما_نو_موتات_براجما_نو_موتات_صفّي` | `cosmic_ray.tools.filters.pragma_no_mutate.PragmaNoMutateFilter` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_براجما_نو_موتات_براجما_نو_موتات_صفّي_ديسكريبتيون` | `cosmic_ray.tools.filters.pragma_no_mutate.PragmaNoMutateFilter.description` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_براجما_نو_موتات_براجما_نو_موتات_صفّي_صفّي` | `cosmic_ray.tools.filters.pragma_no_mutate.PragmaNoMutateFilter.filter` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_براجما_نو_موتات_مين` | `cosmic_ray.tools.filters.pragma_no_mutate.main` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_جيت_جيت_صفّي` | `cosmic_ray.tools.filters.git.GitFilter` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_جيت_جيت_صفّي_أضف_ارجس` | `cosmic_ray.tools.filters.git.GitFilter.add_args` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_جيت_جيت_صفّي_ديسكريبتيون` | `cosmic_ray.tools.filters.git.GitFilter.description` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_جيت_جيت_صفّي_صفّي` | `cosmic_ray.tools.filters.git.GitFilter.filter` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_جيت_مين` | `cosmic_ray.tools.filters.git.main` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_سطر_صفّي_سطر_صفّي` | `cosmic_ray.tools.filters.line_filter.LineFilter` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_سطر_صفّي_سطر_صفّي_أضف_ارجس` | `cosmic_ray.tools.filters.line_filter.LineFilter.add_args` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_سطر_صفّي_سطر_صفّي_ديسكريبتيون` | `cosmic_ray.tools.filters.line_filter.LineFilter.description` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_سطر_صفّي_سطر_صفّي_صفّي` | `cosmic_ray.tools.filters.line_filter.LineFilter.filter` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_سطر_صفّي_مين` | `cosmic_ray.tools.filters.line_filter.main` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_صفّي_اب_صفّي_اب` | `cosmic_ray.tools.filters.filter_app.FilterApp` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_صفّي_اب_صفّي_اب_أضف_ارجس` | `cosmic_ray.tools.filters.filter_app.FilterApp.add_args` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_صفّي_اب_صفّي_اب_ديسكريبتيون` | `cosmic_ray.tools.filters.filter_app.FilterApp.description` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_صفّي_اب_صفّي_اب_صفّي` | `cosmic_ray.tools.filters.filter_app.FilterApp.filter` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_صفّي_اب_صفّي_اب_مين` | `cosmic_ray.tools.filters.filter_app.FilterApp.main` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_وبيراتورس_صفّي_مين` | `cosmic_ray.tools.filters.operators_filter.main` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_وبيراتورس_صفّي_وبيراتورس_صفّي` | `cosmic_ray.tools.filters.operators_filter.OperatorsFilter` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_وبيراتورس_صفّي_وبيراتورس_صفّي_أضف_ارجس` | `cosmic_ray.tools.filters.operators_filter.OperatorsFilter.add_args` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_وبيراتورس_صفّي_وبيراتورس_صفّي_ديسكريبتيون` | `cosmic_ray.tools.filters.operators_filter.OperatorsFilter.description` | دالة |
| `كوسميك_ري_تولس_فيلتيرس_وبيراتورس_صفّي_وبيراتورس_صفّي_صفّي` | `cosmic_ray.tools.filters.operators_filter.OperatorsFilter.filter` | دالة |
| `كوسميك_ري_تولس_هتب_وركيرس_شغّل` | `cosmic_ray.tools.http_workers.run` | دالة |
| `كوسميك_ري_تولس_هتمل_بيتشارم_ورل` | `cosmic_ray.tools.html.pycharm_url` | دالة |
| `كوسميك_ري_تيمينج_تيمير` | `cosmic_ray.timing.Timer` | دالة |
| `كوسميك_ري_تيمينج_تيمير_ريسيت` | `cosmic_ray.timing.Timer.reset` | دالة |
| `كوسميك_ري_ديستريبوتيون_ديستريبوتور_ديستريبوتور` | `cosmic_ray.distribution.distributor.Distributor` | دالة |
| `كوسميك_ري_ديستريبوتيون_لوكال_لوكال_ديستريبوتور` | `cosmic_ray.distribution.local.LocalDistributor` | دالة |
| `كوسميك_ري_ديستريبوتيون_هتب_سيند_ريكويست` | `cosmic_ray.distribution.http.send_request` | دالة |
| `كوسميك_ري_ديستريبوتيون_هتب_شغّل_وركير` | `cosmic_ray.distribution.http.run_worker` | دالة |
| `كوسميك_ري_ديستريبوتيون_هتب_هاندل_موتات_اند_تيست` | `cosmic_ray.distribution.http.handle_mutate_and_test` | دالة |
| `كوسميك_ري_ديستريبوتيون_هتب_هتب_ديستريبوتور` | `cosmic_ray.distribution.http.HttpDistributor` | دالة |
| `كوسميك_ري_كلي_مين` | `cosmic_ray.cli.main` | دالة |
| `كوسميك_ري_موتاتينج_ابلي_موتاتيون` | `cosmic_ray.mutating.apply_mutation` | دالة |
| `كوسميك_ري_موتاتينج_موتات_اند_تيست` | `cosmic_ray.mutating.mutate_and_test` | دالة |
| `كوسميك_ري_موتاتينج_موتات_كود` | `cosmic_ray.mutating.mutate_code` | دالة |
| `كوسميك_ري_موتاتينج_موتاتيون_فيسيتور` | `cosmic_ray.mutating.MutationVisitor` | دالة |
| `كوسميك_ري_موتاتينج_موتاتيون_فيسيتور_فيسيت` | `cosmic_ray.mutating.MutationVisitor.visit` | دالة |
| `كوسميك_ري_موتاتينج_موتاتيون_فيسيتور_موتات_كود` | `cosmic_ray.mutating.MutationVisitor.mutate_code` | دالة |
| `كوسميك_ري_موتاتينج_موتاتيون_فيسيتور_موتات_مسار` | `cosmic_ray.mutating.MutationVisitor.mutate_path` | دالة |
| `كوسميك_ري_موتاتينج_وس_موتاتيون` | `cosmic_ray.mutating.use_mutation` | دالة |
| `كوسميك_ري_مودوليس_جد_مودوليس` | `cosmic_ray.modules.find_modules` | دالة |
| `كوسميك_ري_مودوليس_صفّي_باثس` | `cosmic_ray.modules.filter_paths` | دالة |
| `كوسميك_ري_وبيراتورس_احذف_مزخرف_احذف_مزخرف` | `cosmic_ray.operators.remove_decorator.RemoveDecorator` | دالة |
| `كوسميك_ري_وبيراتورس_احذف_مزخرف_احذف_مزخرف_موتات` | `cosmic_ray.operators.remove_decorator.RemoveDecorator.mutate` | دالة |
| `كوسميك_ري_وبيراتورس_احذف_مزخرف_احذف_مزخرف_موتاتيون_بوسيتيونس` | `cosmic_ray.operators.remove_decorator.RemoveDecorator.mutation_positions` | دالة |
| `كوسميك_ري_وبيراتورس_احذف_مزخرف_احذف_مزخرف_يكسامبليس` | `cosmic_ray.operators.remove_decorator.RemoveDecorator.examples` | دالة |
| `كوسميك_ري_وبيراتورس_استثناء_ريبلاسير_استثناء_ريبلاسير` | `cosmic_ray.operators.exception_replacer.ExceptionReplacer` | دالة |
| `كوسميك_ري_وبيراتورس_استثناء_ريبلاسير_استثناء_ريبلاسير_موتات` | `cosmic_ray.operators.exception_replacer.ExceptionReplacer.mutate` | دالة |
| `كوسميك_ري_وبيراتورس_استثناء_ريبلاسير_استثناء_ريبلاسير_موتاتيون_بوسيتيونس` | `cosmic_ray.operators.exception_replacer.ExceptionReplacer.mutation_positions` | دالة |
| `كوسميك_ري_وبيراتورس_استثناء_ريبلاسير_استثناء_ريبلاسير_يكسامبليس` | `cosmic_ray.operators.exception_replacer.ExceptionReplacer.examples` | دالة |
| `كوسميك_ري_وبيراتورس_بروفيدير_وبيراتور_بروفيدير` | `cosmic_ray.operators.provider.OperatorProvider` | دالة |
| `كوسميك_ري_وبيراتورس_بريك_كونتينوي_ريبلاك_بريك_ويث_كونتينوي` | `cosmic_ray.operators.break_continue.ReplaceBreakWithContinue` | دالة |
| `كوسميك_ري_وبيراتورس_بريك_كونتينوي_ريبلاك_كونتينوي_ويث_بريك` | `cosmic_ray.operators.break_continue.ReplaceContinueWithBreak` | دالة |
| `كوسميك_ري_وبيراتورس_بولين_ريبلاسير_أضف_نوت` | `cosmic_ray.operators.boolean_replacer.AddNot` | دالة |
| `كوسميك_ري_وبيراتورس_بولين_ريبلاسير_أضف_نوت_موتات` | `cosmic_ray.operators.boolean_replacer.AddNot.mutate` | دالة |
| `كوسميك_ري_وبيراتورس_بولين_ريبلاسير_أضف_نوت_موتاتيون_بوسيتيونس` | `cosmic_ray.operators.boolean_replacer.AddNot.mutation_positions` | دالة |
| `كوسميك_ري_وبيراتورس_بولين_ريبلاسير_أضف_نوت_يكسامبليس` | `cosmic_ray.operators.boolean_replacer.AddNot.examples` | دالة |
| `كوسميك_ري_وبيراتورس_بولين_ريبلاسير_ريبلاك_اند_ويث_ور` | `cosmic_ray.operators.boolean_replacer.ReplaceAndWithOr` | دالة |
| `كوسميك_ري_وبيراتورس_بولين_ريبلاسير_ريبلاك_اند_ويث_ور_يكسامبليس` | `cosmic_ray.operators.boolean_replacer.ReplaceAndWithOr.examples` | دالة |
| `كوسميك_ري_وبيراتورس_بولين_ريبلاسير_ريبلاك_خطأ_ويث_صحيح` | `cosmic_ray.operators.boolean_replacer.ReplaceFalseWithTrue` | دالة |
| `كوسميك_ري_وبيراتورس_بولين_ريبلاسير_ريبلاك_صحيح_ويث_خطأ` | `cosmic_ray.operators.boolean_replacer.ReplaceTrueWithFalse` | دالة |
| `كوسميك_ري_وبيراتورس_بولين_ريبلاسير_ريبلاك_ور_ويث_اند` | `cosmic_ray.operators.boolean_replacer.ReplaceOrWithAnd` | دالة |
| `كوسميك_ري_وبيراتورس_بولين_ريبلاسير_ريبلاك_ور_ويث_اند_يكسامبليس` | `cosmic_ray.operators.boolean_replacer.ReplaceOrWithAnd.examples` | دالة |
| `كوسميك_ري_وبيراتورس_بيناري_وبيراتور_ريبلاسيمينت_بيناري_وبيراتورس` | `cosmic_ray.operators.binary_operator_replacement.BinaryOperators` | دالة |
| `كوسميك_ري_وبيراتورس_بيناري_وبيراتور_ريبلاسيمينت_وبيراتورس` | `cosmic_ray.operators.binary_operator_replacement.operators` | دالة |
| `كوسميك_ري_وبيراتورس_رقم_ريبلاسير_رقم_ريبلاسير` | `cosmic_ray.operators.number_replacer.NumberReplacer` | دالة |
| `كوسميك_ري_وبيراتورس_رقم_ريبلاسير_رقم_ريبلاسير_موتات` | `cosmic_ray.operators.number_replacer.NumberReplacer.mutate` | دالة |
| `كوسميك_ري_وبيراتورس_رقم_ريبلاسير_رقم_ريبلاسير_موتاتيون_بوسيتيونس` | `cosmic_ray.operators.number_replacer.NumberReplacer.mutation_positions` | دالة |
| `كوسميك_ري_وبيراتورس_رقم_ريبلاسير_رقم_ريبلاسير_يكسامبليس` | `cosmic_ray.operators.number_replacer.NumberReplacer.examples` | دالة |
| `كوسميك_ري_وبيراتورس_زيرو_يتيراتيون_فور_لوب_زيرو_يتيراتيون_فور_لوب` | `cosmic_ray.operators.zero_iteration_for_loop.ZeroIterationForLoop` | دالة |
| `كوسميك_ري_وبيراتورس_زيرو_يتيراتيون_فور_لوب_زيرو_يتيراتيون_فور_لوب_موتات` | `cosmic_ray.operators.zero_iteration_for_loop.ZeroIterationForLoop.mutate` | دالة |
| `كوسميك_ري_وبيراتورس_زيرو_يتيراتيون_فور_لوب_زيرو_يتيراتيون_فور_لوب_موتاتيون_بوسيتيونس` | `cosmic_ray.operators.zero_iteration_for_loop.ZeroIterationForLoop.mutation_positions` | دالة |
| `كوسميك_ري_وبيراتورس_زيرو_يتيراتيون_فور_لوب_زيرو_يتيراتيون_فور_لوب_يكسامبليس` | `cosmic_ray.operators.zero_iteration_for_loop.ZeroIterationForLoop.examples` | دالة |
| `كوسميك_ري_وبيراتورس_فاريابل_ريبلاسير_فاريابل_ريبلاسير` | `cosmic_ray.operators.variable_replacer.VariableReplacer` | دالة |
| `كوسميك_ري_وبيراتورس_فاريابل_ريبلاسير_فاريابل_ريبلاسير_ارجومينتس` | `cosmic_ray.operators.variable_replacer.VariableReplacer.arguments` | دالة |
| `كوسميك_ري_وبيراتورس_فاريابل_ريبلاسير_فاريابل_ريبلاسير_موتات` | `cosmic_ray.operators.variable_replacer.VariableReplacer.mutate` | دالة |
| `كوسميك_ري_وبيراتورس_فاريابل_ريبلاسير_فاريابل_ريبلاسير_موتاتيون_بوسيتيونس` | `cosmic_ray.operators.variable_replacer.VariableReplacer.mutation_positions` | دالة |
| `كوسميك_ري_وبيراتورس_فاريابل_ريبلاسير_فاريابل_ريبلاسير_يكسامبليس` | `cosmic_ray.operators.variable_replacer.VariableReplacer.examples` | دالة |
| `كوسميك_ري_وبيراتورس_فاريابل_ينسيرتير_فاريابل_ينسيرتير` | `cosmic_ray.operators.variable_inserter.VariableInserter` | دالة |
| `كوسميك_ري_وبيراتورس_فاريابل_ينسيرتير_فاريابل_ينسيرتير_ارجومينتس` | `cosmic_ray.operators.variable_inserter.VariableInserter.arguments` | دالة |
| `كوسميك_ري_وبيراتورس_فاريابل_ينسيرتير_فاريابل_ينسيرتير_موتات` | `cosmic_ray.operators.variable_inserter.VariableInserter.mutate` | دالة |
| `كوسميك_ري_وبيراتورس_فاريابل_ينسيرتير_فاريابل_ينسيرتير_موتاتيون_بوسيتيونس` | `cosmic_ray.operators.variable_inserter.VariableInserter.mutation_positions` | دالة |
| `كوسميك_ري_وبيراتورس_فاريابل_ينسيرتير_فاريابل_ينسيرتير_يكسامبليس` | `cosmic_ray.operators.variable_inserter.VariableInserter.examples` | دالة |
| `كوسميك_ري_وبيراتورس_كومباريسون_وبيراتور_ريبلاسيمينت_كومباريسون_وبيراتورس` | `cosmic_ray.operators.comparison_operator_replacement.ComparisonOperators` | دالة |
| `كوسميك_ري_وبيراتورس_كومباريسون_وبيراتور_ريبلاسيمينت_وبيراتورس` | `cosmic_ray.operators.comparison_operator_replacement.operators` | دالة |
| `كوسميك_ري_وبيراتورس_كيورد_ريبلاسير_كيورد_ريبلاسيمينت_وبيراتور` | `cosmic_ray.operators.keyword_replacer.KeywordReplacementOperator` | دالة |
| `كوسميك_ري_وبيراتورس_كيورد_ريبلاسير_كيورد_ريبلاسيمينت_وبيراتور_موتات` | `cosmic_ray.operators.keyword_replacer.KeywordReplacementOperator.mutate` | دالة |
| `كوسميك_ري_وبيراتورس_كيورد_ريبلاسير_كيورد_ريبلاسيمينت_وبيراتور_موتاتيون_بوسيتيونس` | `cosmic_ray.operators.keyword_replacer.KeywordReplacementOperator.mutation_positions` | دالة |
| `كوسميك_ري_وبيراتورس_كيورد_ريبلاسير_كيورد_ريبلاسيمينت_وبيراتور_يكسامبليس` | `cosmic_ray.operators.keyword_replacer.KeywordReplacementOperator.examples` | دالة |
| `كوسميك_ري_وبيراتورس_نو_وب_نو_وب` | `cosmic_ray.operators.no_op.NoOp` | دالة |
| `كوسميك_ري_وبيراتورس_نو_وب_نو_وب_موتات` | `cosmic_ray.operators.no_op.NoOp.mutate` | دالة |
| `كوسميك_ري_وبيراتورس_نو_وب_نو_وب_موتاتيون_بوسيتيونس` | `cosmic_ray.operators.no_op.NoOp.mutation_positions` | دالة |
| `كوسميك_ري_وبيراتورس_نو_وب_نو_وب_يكسامبليس` | `cosmic_ray.operators.no_op.NoOp.examples` | دالة |
| `كوسميك_ري_وبيراتورس_وبيراتور_ارجومينت` | `cosmic_ray.operators.operator.Argument` | دالة |
| `كوسميك_ري_وبيراتورس_وبيراتور_وبيراتور` | `cosmic_ray.operators.operator.Operator` | دالة |
| `كوسميك_ري_وبيراتورس_وبيراتور_وبيراتور_ارجومينتس` | `cosmic_ray.operators.operator.Operator.arguments` | دالة |
| `كوسميك_ري_وبيراتورس_وبيراتور_وبيراتور_موتات` | `cosmic_ray.operators.operator.Operator.mutate` | دالة |
| `كوسميك_ري_وبيراتورس_وبيراتور_وبيراتور_موتاتيون_بوسيتيونس` | `cosmic_ray.operators.operator.Operator.mutation_positions` | دالة |
| `كوسميك_ري_وبيراتورس_وبيراتور_وبيراتور_يكسامبليس` | `cosmic_ray.operators.operator.Operator.examples` | دالة |
| `كوسميك_ري_وبيراتورس_وبيراتور_يكسامبل` | `cosmic_ray.operators.operator.Example` | دالة |
| `كوسميك_ري_وبيراتورس_وتيل_مدّد_اسم` | `cosmic_ray.operators.util.extend_name` | دالة |
| `كوسميك_ري_وبيراتورس_وناري_وبيراتور_ريبلاسيمينت_وبيراتورس` | `cosmic_ray.operators.unary_operator_replacement.operators` | دالة |
| `كوسميك_ري_وبيراتورس_وناري_وبيراتور_ريبلاسيمينت_وناري_وبيراتورس` | `cosmic_ray.operators.unary_operator_replacement.UnaryOperators` | دالة |
| `كوسميك_ري_وتيل_اقرأ_بيثون_ساورك` | `cosmic_ray.util.read_python_source` | دالة |
| `كوسميك_ري_وتيل_ريستور_كونتينتس` | `cosmic_ray.util.restore_contents` | دالة |
| `كوسميك_ري_ورك_دب_موتاتيون_سبيك_ستوراج` | `cosmic_ray.work_db.MutationSpecStorage` | دالة |
| `كوسميك_ري_ورك_دب_ورك_DB` | `cosmic_ray.work_db.WorkDB` | دالة |
| `كوسميك_ري_ورك_دب_ورك_DB_أضف_ورك_عناصر` | `cosmic_ray.work_db.WorkDB.add_work_items` | دالة |
| `كوسميك_ري_ورك_دب_ورك_DB_أضف_ورك_عنصر` | `cosmic_ray.work_db.WorkDB.add_work_item` | دالة |
| `كوسميك_ري_ورك_دب_ورك_DB_أغلق` | `cosmic_ray.work_db.WorkDB.close` | دالة |
| `كوسميك_ري_ورك_دب_ورك_DB_اسم` | `cosmic_ray.work_db.WorkDB.name` | دالة |
| `كوسميك_ري_ورك_دب_ورك_DB_امسح` | `cosmic_ray.work_db.WorkDB.clear` | دالة |
| `كوسميك_ري_ورك_دب_ورك_DB_ضبط_مولتيبل_ريسولتس` | `cosmic_ray.work_db.WorkDB.set_multiple_results` | دالة |
| `كوسميك_ري_ورك_دب_ورك_DB_ضبط_نتيجة` | `cosmic_ray.work_db.WorkDB.set_result` | دالة |
| `كوسميك_ري_ورك_دب_ورك_عنصر_ستوراج` | `cosmic_ray.work_db.WorkItemStorage` | دالة |
| `كوسميك_ري_ورك_دب_ورك_نتيجة_ستوراج` | `cosmic_ray.work_db.WorkResultStorage` | دالة |
| `كوسميك_ري_ورك_دب_وس_دب` | `cosmic_ray.work_db.use_db` | دالة |
| `كوسميك_ري_ورك_دب_ينفاليد_سيسيون_خطأ` | `cosmic_ray.work_db.InvalidSessionError` | دالة |
| `كوسميك_ري_ورك_عنصر_تيست_اوتكوم` | `cosmic_ray.work_item.TestOutcome` | دالة |
| `كوسميك_ري_ورك_عنصر_موتاتيون_سبيك` | `cosmic_ray.work_item.MutationSpec` | دالة |
| `كوسميك_ري_ورك_عنصر_نص_ينوم` | `cosmic_ray.work_item.StrEnum` | دالة |
| `كوسميك_ري_ورك_عنصر_ورك_عنصر` | `cosmic_ray.work_item.WorkItem` | دالة |
| `كوسميك_ري_ورك_عنصر_ورك_عنصر_سينجل` | `cosmic_ray.work_item.WorkItem.single` | دالة |
| `كوسميك_ري_ورك_عنصر_ورك_نتيجة` | `cosmic_ray.work_item.WorkResult` | دالة |
| `كوسميك_ري_ورك_عنصر_وركير_اوتكوم` | `cosmic_ray.work_item.WorkerOutcome` | دالة |
| `كوسميك_ري_يكسيبتيونس_كوسميك_ري_تيستينج_استثناء` | `cosmic_ray.exceptions.CosmicRayTestingException` | دالة |
| `كوسميك_ري_ورك_عنصر_تيست_اوتكوم_سورفيفيد` | `cosmic_ray.work_item.TestOutcome.SURVIVED` | ثابت |
| `كوسميك_ري_ورك_عنصر_تيست_اوتكوم_كيليد` | `cosmic_ray.work_item.TestOutcome.KILLED` | ثابت |
| `كوسميك_ري_ورك_عنصر_تيست_اوتكوم_ينكومبيتينت` | `cosmic_ray.work_item.TestOutcome.INCOMPETENT` | ثابت |
| `كوسميك_ري_ورك_عنصر_وركير_اوتكوم_NO_TEST` | `cosmic_ray.work_item.WorkerOutcome.NO_TEST` | ثابت |
| `كوسميك_ري_ورك_عنصر_وركير_اوتكوم_ابنورمال` | `cosmic_ray.work_item.WorkerOutcome.ABNORMAL` | ثابت |
| `كوسميك_ري_ورك_عنصر_وركير_اوتكوم_استثناء` | `cosmic_ray.work_item.WorkerOutcome.EXCEPTION` | ثابت |
| `كوسميك_ري_ورك_عنصر_وركير_اوتكوم_سكيبيد` | `cosmic_ray.work_item.WorkerOutcome.SKIPPED` | ثابت |
| `كوسميك_ري_ورك_عنصر_وركير_اوتكوم_نورمال` | `cosmic_ray.work_item.WorkerOutcome.NORMAL` | ثابت |

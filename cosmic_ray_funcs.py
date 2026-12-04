"""مولّد تلقائياً — مكتبة cosmic_ray لـ APL.

مكتبة cosmic_ray للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cosmic_ray، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COSMIC_RAY_FUNCS = {
    "كوسميك_ري_إعداد_إعداد_خطأ": "cosmic_ray.config.ConfigError",
    "كوسميك_ري_إعداد_إعداد_قاموس": "cosmic_ray.config.ConfigDict",
    "كوسميك_ري_إعداد_إعداد_قاموس_سوب": "cosmic_ray.config.ConfigDict.sub",
    "كوسميك_ري_إعداد_إعداد_قيمة_خطأ": "cosmic_ray.config.ConfigValueError",
    "كوسميك_ري_إعداد_إعداد_مفتاح_خطأ": "cosmic_ray.config.ConfigKeyError",
    "كوسميك_ري_إعداد_حمّل_إعداد": "cosmic_ray.config.load_config",
    "كوسميك_ري_إعداد_ديسيرياليز_إعداد": "cosmic_ray.config.deserialize_config",
    "كوسميك_ري_إعداد_سيرياليز_إعداد": "cosmic_ray.config.serialize_config",
    "كوسميك_ري_است_است_كويري_AST_كويري": "cosmic_ray.ast.ast_query.ASTQuery",
    "كوسميك_ري_است_است_كويري_AST_كويري_جلب_ديفينيتيون_اسم": "cosmic_ray.ast.ast_query.ASTQuery.get_definition_name",
    "كوسميك_ري_است_است_كويري_AST_كويري_طابق": "cosmic_ray.ast.ast_query.ASTQuery.match",
    "كوسميك_ري_است_است_كويري_AST_كويري_وبتيونال": "cosmic_ray.ast.ast_query.ASTQueryOptional",
    "كوسميك_ري_است_است_نوديس": "cosmic_ray.ast.ast_nodes",
    "كوسميك_ري_است_جلب_است": "cosmic_ray.ast.get_ast",
    "كوسميك_ري_است_جلب_است_فروم_مسار": "cosmic_ray.ast.get_ast_from_path",
    "كوسميك_ري_است_فرّغ_نود": "cosmic_ray.ast.dump_node",
    "كوسميك_ري_است_فيسيتور": "cosmic_ray.ast.Visitor",
    "كوسميك_ري_است_فيسيتور_فيسيت": "cosmic_ray.ast.Visitor.visit",
    "كوسميك_ري_است_فيسيتور_والك": "cosmic_ray.ast.Visitor.walk",
    "كوسميك_ري_است_هل_رقم": "cosmic_ray.ast.is_number",
    "كوسميك_ري_است_هل_لاشيء": "cosmic_ray.ast.is_none",
    "كوسميك_ري_بروجريس_بروجريس_ريبورتير": "cosmic_ray.progress.progress_reporter",
    "كوسميك_ري_بروجريس_ريبورت_بروجريس": "cosmic_ray.progress.report_progress",
    "كوسميك_ري_بروجريس_ريبورتس_بروجريس": "cosmic_ray.progress.reports_progress",
    "كوسميك_ري_بروجريس_ونينستال_بروجريس_ريبورتير": "cosmic_ray.progress.uninstall_progress_reporter",
    "كوسميك_ري_بروجريس_ينستال_بروجريس_ريبورتير": "cosmic_ray.progress.install_progress_reporter",
    "كوسميك_ري_بلوجينس_جلب_ديستريبوتور": "cosmic_ray.plugins.get_distributor",
    "كوسميك_ري_بلوجينس_جلب_وبيراتور": "cosmic_ray.plugins.get_operator",
    "كوسميك_ري_بلوجينس_ديستريبوتور_ناميس": "cosmic_ray.plugins.distributor_names",
    "كوسميك_ري_بلوجينس_وبيراتور_ناميس": "cosmic_ray.plugins.operator_names",
    "كوسميك_ري_تولس_ريبورت_ديسبلي_ورك_عنصر": "cosmic_ray.tools.report.display_work_item",
    "كوسميك_ري_تولس_سورفيفال_معدل_سورفيفال_معدل": "cosmic_ray.tools.survival_rate.survival_rate",
    "كوسميك_ري_تولس_سورفيفال_معدل_كيلس_عدد": "cosmic_ray.tools.survival_rate.kills_count",
    "كوسميك_ري_تولس_فيلتيرس_براجما_نو_موتات_براجما_نو_موتات_صفّي": "cosmic_ray.tools.filters.pragma_no_mutate.PragmaNoMutateFilter",
    "كوسميك_ري_تولس_فيلتيرس_براجما_نو_موتات_براجما_نو_موتات_صفّي_ديسكريبتيون": "cosmic_ray.tools.filters.pragma_no_mutate.PragmaNoMutateFilter.description",
    "كوسميك_ري_تولس_فيلتيرس_براجما_نو_موتات_براجما_نو_موتات_صفّي_صفّي": "cosmic_ray.tools.filters.pragma_no_mutate.PragmaNoMutateFilter.filter",
    "كوسميك_ري_تولس_فيلتيرس_براجما_نو_موتات_مين": "cosmic_ray.tools.filters.pragma_no_mutate.main",
    "كوسميك_ري_تولس_فيلتيرس_جيت_جيت_صفّي": "cosmic_ray.tools.filters.git.GitFilter",
    "كوسميك_ري_تولس_فيلتيرس_جيت_جيت_صفّي_أضف_ارجس": "cosmic_ray.tools.filters.git.GitFilter.add_args",
    "كوسميك_ري_تولس_فيلتيرس_جيت_جيت_صفّي_ديسكريبتيون": "cosmic_ray.tools.filters.git.GitFilter.description",
    "كوسميك_ري_تولس_فيلتيرس_جيت_جيت_صفّي_صفّي": "cosmic_ray.tools.filters.git.GitFilter.filter",
    "كوسميك_ري_تولس_فيلتيرس_جيت_مين": "cosmic_ray.tools.filters.git.main",
    "كوسميك_ري_تولس_فيلتيرس_سطر_صفّي_سطر_صفّي": "cosmic_ray.tools.filters.line_filter.LineFilter",
    "كوسميك_ري_تولس_فيلتيرس_سطر_صفّي_سطر_صفّي_أضف_ارجس": "cosmic_ray.tools.filters.line_filter.LineFilter.add_args",
    "كوسميك_ري_تولس_فيلتيرس_سطر_صفّي_سطر_صفّي_ديسكريبتيون": "cosmic_ray.tools.filters.line_filter.LineFilter.description",
    "كوسميك_ري_تولس_فيلتيرس_سطر_صفّي_سطر_صفّي_صفّي": "cosmic_ray.tools.filters.line_filter.LineFilter.filter",
    "كوسميك_ري_تولس_فيلتيرس_سطر_صفّي_مين": "cosmic_ray.tools.filters.line_filter.main",
    "كوسميك_ري_تولس_فيلتيرس_صفّي_اب_صفّي_اب": "cosmic_ray.tools.filters.filter_app.FilterApp",
    "كوسميك_ري_تولس_فيلتيرس_صفّي_اب_صفّي_اب_أضف_ارجس": "cosmic_ray.tools.filters.filter_app.FilterApp.add_args",
    "كوسميك_ري_تولس_فيلتيرس_صفّي_اب_صفّي_اب_ديسكريبتيون": "cosmic_ray.tools.filters.filter_app.FilterApp.description",
    "كوسميك_ري_تولس_فيلتيرس_صفّي_اب_صفّي_اب_صفّي": "cosmic_ray.tools.filters.filter_app.FilterApp.filter",
    "كوسميك_ري_تولس_فيلتيرس_صفّي_اب_صفّي_اب_مين": "cosmic_ray.tools.filters.filter_app.FilterApp.main",
    "كوسميك_ري_تولس_فيلتيرس_وبيراتورس_صفّي_مين": "cosmic_ray.tools.filters.operators_filter.main",
    "كوسميك_ري_تولس_فيلتيرس_وبيراتورس_صفّي_وبيراتورس_صفّي": "cosmic_ray.tools.filters.operators_filter.OperatorsFilter",
    "كوسميك_ري_تولس_فيلتيرس_وبيراتورس_صفّي_وبيراتورس_صفّي_أضف_ارجس": "cosmic_ray.tools.filters.operators_filter.OperatorsFilter.add_args",
    "كوسميك_ري_تولس_فيلتيرس_وبيراتورس_صفّي_وبيراتورس_صفّي_ديسكريبتيون": "cosmic_ray.tools.filters.operators_filter.OperatorsFilter.description",
    "كوسميك_ري_تولس_فيلتيرس_وبيراتورس_صفّي_وبيراتورس_صفّي_صفّي": "cosmic_ray.tools.filters.operators_filter.OperatorsFilter.filter",
    "كوسميك_ري_تولس_هتب_وركيرس_شغّل": "cosmic_ray.tools.http_workers.run",
    "كوسميك_ري_تولس_هتمل_بيتشارم_ورل": "cosmic_ray.tools.html.pycharm_url",
    "كوسميك_ري_تيمينج_تيمير": "cosmic_ray.timing.Timer",
    "كوسميك_ري_تيمينج_تيمير_ريسيت": "cosmic_ray.timing.Timer.reset",
    "كوسميك_ري_ديستريبوتيون_ديستريبوتور_ديستريبوتور": "cosmic_ray.distribution.distributor.Distributor",
    "كوسميك_ري_ديستريبوتيون_لوكال_لوكال_ديستريبوتور": "cosmic_ray.distribution.local.LocalDistributor",
    "كوسميك_ري_ديستريبوتيون_هتب_سيند_ريكويست": "cosmic_ray.distribution.http.send_request",
    "كوسميك_ري_ديستريبوتيون_هتب_شغّل_وركير": "cosmic_ray.distribution.http.run_worker",
    "كوسميك_ري_ديستريبوتيون_هتب_هاندل_موتات_اند_تيست": "cosmic_ray.distribution.http.handle_mutate_and_test",
    "كوسميك_ري_ديستريبوتيون_هتب_هتب_ديستريبوتور": "cosmic_ray.distribution.http.HttpDistributor",
    "كوسميك_ري_كلي_مين": "cosmic_ray.cli.main",
    "كوسميك_ري_موتاتينج_ابلي_موتاتيون": "cosmic_ray.mutating.apply_mutation",
    "كوسميك_ري_موتاتينج_موتات_اند_تيست": "cosmic_ray.mutating.mutate_and_test",
    "كوسميك_ري_موتاتينج_موتات_كود": "cosmic_ray.mutating.mutate_code",
    "كوسميك_ري_موتاتينج_موتاتيون_فيسيتور": "cosmic_ray.mutating.MutationVisitor",
    "كوسميك_ري_موتاتينج_موتاتيون_فيسيتور_فيسيت": "cosmic_ray.mutating.MutationVisitor.visit",
    "كوسميك_ري_موتاتينج_موتاتيون_فيسيتور_موتات_كود": "cosmic_ray.mutating.MutationVisitor.mutate_code",
    "كوسميك_ري_موتاتينج_موتاتيون_فيسيتور_موتات_مسار": "cosmic_ray.mutating.MutationVisitor.mutate_path",
    "كوسميك_ري_موتاتينج_وس_موتاتيون": "cosmic_ray.mutating.use_mutation",
    "كوسميك_ري_مودوليس_جد_مودوليس": "cosmic_ray.modules.find_modules",
    "كوسميك_ري_مودوليس_صفّي_باثس": "cosmic_ray.modules.filter_paths",
    "كوسميك_ري_وبيراتورس_احذف_مزخرف_احذف_مزخرف": "cosmic_ray.operators.remove_decorator.RemoveDecorator",
    "كوسميك_ري_وبيراتورس_احذف_مزخرف_احذف_مزخرف_موتات": "cosmic_ray.operators.remove_decorator.RemoveDecorator.mutate",
    "كوسميك_ري_وبيراتورس_احذف_مزخرف_احذف_مزخرف_موتاتيون_بوسيتيونس": "cosmic_ray.operators.remove_decorator.RemoveDecorator.mutation_positions",
    "كوسميك_ري_وبيراتورس_احذف_مزخرف_احذف_مزخرف_يكسامبليس": "cosmic_ray.operators.remove_decorator.RemoveDecorator.examples",
    "كوسميك_ري_وبيراتورس_استثناء_ريبلاسير_استثناء_ريبلاسير": "cosmic_ray.operators.exception_replacer.ExceptionReplacer",
    "كوسميك_ري_وبيراتورس_استثناء_ريبلاسير_استثناء_ريبلاسير_موتات": "cosmic_ray.operators.exception_replacer.ExceptionReplacer.mutate",
    "كوسميك_ري_وبيراتورس_استثناء_ريبلاسير_استثناء_ريبلاسير_موتاتيون_بوسيتيونس": "cosmic_ray.operators.exception_replacer.ExceptionReplacer.mutation_positions",
    "كوسميك_ري_وبيراتورس_استثناء_ريبلاسير_استثناء_ريبلاسير_يكسامبليس": "cosmic_ray.operators.exception_replacer.ExceptionReplacer.examples",
    "كوسميك_ري_وبيراتورس_بروفيدير_وبيراتور_بروفيدير": "cosmic_ray.operators.provider.OperatorProvider",
    "كوسميك_ري_وبيراتورس_بريك_كونتينوي_ريبلاك_بريك_ويث_كونتينوي": "cosmic_ray.operators.break_continue.ReplaceBreakWithContinue",
    "كوسميك_ري_وبيراتورس_بريك_كونتينوي_ريبلاك_كونتينوي_ويث_بريك": "cosmic_ray.operators.break_continue.ReplaceContinueWithBreak",
    "كوسميك_ري_وبيراتورس_بولين_ريبلاسير_أضف_نوت": "cosmic_ray.operators.boolean_replacer.AddNot",
    "كوسميك_ري_وبيراتورس_بولين_ريبلاسير_أضف_نوت_موتات": "cosmic_ray.operators.boolean_replacer.AddNot.mutate",
    "كوسميك_ري_وبيراتورس_بولين_ريبلاسير_أضف_نوت_موتاتيون_بوسيتيونس": "cosmic_ray.operators.boolean_replacer.AddNot.mutation_positions",
    "كوسميك_ري_وبيراتورس_بولين_ريبلاسير_أضف_نوت_يكسامبليس": "cosmic_ray.operators.boolean_replacer.AddNot.examples",
    "كوسميك_ري_وبيراتورس_بولين_ريبلاسير_ريبلاك_اند_ويث_ور": "cosmic_ray.operators.boolean_replacer.ReplaceAndWithOr",
    "كوسميك_ري_وبيراتورس_بولين_ريبلاسير_ريبلاك_اند_ويث_ور_يكسامبليس": "cosmic_ray.operators.boolean_replacer.ReplaceAndWithOr.examples",
    "كوسميك_ري_وبيراتورس_بولين_ريبلاسير_ريبلاك_خطأ_ويث_صحيح": "cosmic_ray.operators.boolean_replacer.ReplaceFalseWithTrue",
    "كوسميك_ري_وبيراتورس_بولين_ريبلاسير_ريبلاك_صحيح_ويث_خطأ": "cosmic_ray.operators.boolean_replacer.ReplaceTrueWithFalse",
    "كوسميك_ري_وبيراتورس_بولين_ريبلاسير_ريبلاك_ور_ويث_اند": "cosmic_ray.operators.boolean_replacer.ReplaceOrWithAnd",
    "كوسميك_ري_وبيراتورس_بولين_ريبلاسير_ريبلاك_ور_ويث_اند_يكسامبليس": "cosmic_ray.operators.boolean_replacer.ReplaceOrWithAnd.examples",
    "كوسميك_ري_وبيراتورس_بيناري_وبيراتور_ريبلاسيمينت_بيناري_وبيراتورس": "cosmic_ray.operators.binary_operator_replacement.BinaryOperators",
    "كوسميك_ري_وبيراتورس_بيناري_وبيراتور_ريبلاسيمينت_وبيراتورس": "cosmic_ray.operators.binary_operator_replacement.operators",
    "كوسميك_ري_وبيراتورس_رقم_ريبلاسير_رقم_ريبلاسير": "cosmic_ray.operators.number_replacer.NumberReplacer",
    "كوسميك_ري_وبيراتورس_رقم_ريبلاسير_رقم_ريبلاسير_موتات": "cosmic_ray.operators.number_replacer.NumberReplacer.mutate",
    "كوسميك_ري_وبيراتورس_رقم_ريبلاسير_رقم_ريبلاسير_موتاتيون_بوسيتيونس": "cosmic_ray.operators.number_replacer.NumberReplacer.mutation_positions",
    "كوسميك_ري_وبيراتورس_رقم_ريبلاسير_رقم_ريبلاسير_يكسامبليس": "cosmic_ray.operators.number_replacer.NumberReplacer.examples",
    "كوسميك_ري_وبيراتورس_زيرو_يتيراتيون_فور_لوب_زيرو_يتيراتيون_فور_لوب": "cosmic_ray.operators.zero_iteration_for_loop.ZeroIterationForLoop",
    "كوسميك_ري_وبيراتورس_زيرو_يتيراتيون_فور_لوب_زيرو_يتيراتيون_فور_لوب_موتات": "cosmic_ray.operators.zero_iteration_for_loop.ZeroIterationForLoop.mutate",
    "كوسميك_ري_وبيراتورس_زيرو_يتيراتيون_فور_لوب_زيرو_يتيراتيون_فور_لوب_موتاتيون_بوسيتيونس": "cosmic_ray.operators.zero_iteration_for_loop.ZeroIterationForLoop.mutation_positions",
    "كوسميك_ري_وبيراتورس_زيرو_يتيراتيون_فور_لوب_زيرو_يتيراتيون_فور_لوب_يكسامبليس": "cosmic_ray.operators.zero_iteration_for_loop.ZeroIterationForLoop.examples",
    "كوسميك_ري_وبيراتورس_فاريابل_ريبلاسير_فاريابل_ريبلاسير": "cosmic_ray.operators.variable_replacer.VariableReplacer",
    "كوسميك_ري_وبيراتورس_فاريابل_ريبلاسير_فاريابل_ريبلاسير_ارجومينتس": "cosmic_ray.operators.variable_replacer.VariableReplacer.arguments",
    "كوسميك_ري_وبيراتورس_فاريابل_ريبلاسير_فاريابل_ريبلاسير_موتات": "cosmic_ray.operators.variable_replacer.VariableReplacer.mutate",
    "كوسميك_ري_وبيراتورس_فاريابل_ريبلاسير_فاريابل_ريبلاسير_موتاتيون_بوسيتيونس": "cosmic_ray.operators.variable_replacer.VariableReplacer.mutation_positions",
    "كوسميك_ري_وبيراتورس_فاريابل_ريبلاسير_فاريابل_ريبلاسير_يكسامبليس": "cosmic_ray.operators.variable_replacer.VariableReplacer.examples",
    "كوسميك_ري_وبيراتورس_فاريابل_ينسيرتير_فاريابل_ينسيرتير": "cosmic_ray.operators.variable_inserter.VariableInserter",
    "كوسميك_ري_وبيراتورس_فاريابل_ينسيرتير_فاريابل_ينسيرتير_ارجومينتس": "cosmic_ray.operators.variable_inserter.VariableInserter.arguments",
    "كوسميك_ري_وبيراتورس_فاريابل_ينسيرتير_فاريابل_ينسيرتير_موتات": "cosmic_ray.operators.variable_inserter.VariableInserter.mutate",
    "كوسميك_ري_وبيراتورس_فاريابل_ينسيرتير_فاريابل_ينسيرتير_موتاتيون_بوسيتيونس": "cosmic_ray.operators.variable_inserter.VariableInserter.mutation_positions",
    "كوسميك_ري_وبيراتورس_فاريابل_ينسيرتير_فاريابل_ينسيرتير_يكسامبليس": "cosmic_ray.operators.variable_inserter.VariableInserter.examples",
    "كوسميك_ري_وبيراتورس_كومباريسون_وبيراتور_ريبلاسيمينت_كومباريسون_وبيراتورس": "cosmic_ray.operators.comparison_operator_replacement.ComparisonOperators",
    "كوسميك_ري_وبيراتورس_كومباريسون_وبيراتور_ريبلاسيمينت_وبيراتورس": "cosmic_ray.operators.comparison_operator_replacement.operators",
    "كوسميك_ري_وبيراتورس_كيورد_ريبلاسير_كيورد_ريبلاسيمينت_وبيراتور": "cosmic_ray.operators.keyword_replacer.KeywordReplacementOperator",
    "كوسميك_ري_وبيراتورس_كيورد_ريبلاسير_كيورد_ريبلاسيمينت_وبيراتور_موتات": "cosmic_ray.operators.keyword_replacer.KeywordReplacementOperator.mutate",
    "كوسميك_ري_وبيراتورس_كيورد_ريبلاسير_كيورد_ريبلاسيمينت_وبيراتور_موتاتيون_بوسيتيونس": "cosmic_ray.operators.keyword_replacer.KeywordReplacementOperator.mutation_positions",
    "كوسميك_ري_وبيراتورس_كيورد_ريبلاسير_كيورد_ريبلاسيمينت_وبيراتور_يكسامبليس": "cosmic_ray.operators.keyword_replacer.KeywordReplacementOperator.examples",
    "كوسميك_ري_وبيراتورس_نو_وب_نو_وب": "cosmic_ray.operators.no_op.NoOp",
    "كوسميك_ري_وبيراتورس_نو_وب_نو_وب_موتات": "cosmic_ray.operators.no_op.NoOp.mutate",
    "كوسميك_ري_وبيراتورس_نو_وب_نو_وب_موتاتيون_بوسيتيونس": "cosmic_ray.operators.no_op.NoOp.mutation_positions",
    "كوسميك_ري_وبيراتورس_نو_وب_نو_وب_يكسامبليس": "cosmic_ray.operators.no_op.NoOp.examples",
    "كوسميك_ري_وبيراتورس_وبيراتور_ارجومينت": "cosmic_ray.operators.operator.Argument",
    "كوسميك_ري_وبيراتورس_وبيراتور_وبيراتور": "cosmic_ray.operators.operator.Operator",
    "كوسميك_ري_وبيراتورس_وبيراتور_وبيراتور_ارجومينتس": "cosmic_ray.operators.operator.Operator.arguments",
    "كوسميك_ري_وبيراتورس_وبيراتور_وبيراتور_موتات": "cosmic_ray.operators.operator.Operator.mutate",
    "كوسميك_ري_وبيراتورس_وبيراتور_وبيراتور_موتاتيون_بوسيتيونس": "cosmic_ray.operators.operator.Operator.mutation_positions",
    "كوسميك_ري_وبيراتورس_وبيراتور_وبيراتور_يكسامبليس": "cosmic_ray.operators.operator.Operator.examples",
    "كوسميك_ري_وبيراتورس_وبيراتور_يكسامبل": "cosmic_ray.operators.operator.Example",
    "كوسميك_ري_وبيراتورس_وتيل_مدّد_اسم": "cosmic_ray.operators.util.extend_name",
    "كوسميك_ري_وبيراتورس_وناري_وبيراتور_ريبلاسيمينت_وبيراتورس": "cosmic_ray.operators.unary_operator_replacement.operators",
    "كوسميك_ري_وبيراتورس_وناري_وبيراتور_ريبلاسيمينت_وناري_وبيراتورس": "cosmic_ray.operators.unary_operator_replacement.UnaryOperators",
    "كوسميك_ري_وتيل_اقرأ_بيثون_ساورك": "cosmic_ray.util.read_python_source",
    "كوسميك_ري_وتيل_ريستور_كونتينتس": "cosmic_ray.util.restore_contents",
    "كوسميك_ري_ورك_دب_موتاتيون_سبيك_ستوراج": "cosmic_ray.work_db.MutationSpecStorage",
    "كوسميك_ري_ورك_دب_ورك_DB": "cosmic_ray.work_db.WorkDB",
    "كوسميك_ري_ورك_دب_ورك_DB_أضف_ورك_عناصر": "cosmic_ray.work_db.WorkDB.add_work_items",
    "كوسميك_ري_ورك_دب_ورك_DB_أضف_ورك_عنصر": "cosmic_ray.work_db.WorkDB.add_work_item",
    "كوسميك_ري_ورك_دب_ورك_DB_أغلق": "cosmic_ray.work_db.WorkDB.close",
    "كوسميك_ري_ورك_دب_ورك_DB_اسم": "cosmic_ray.work_db.WorkDB.name",
    "كوسميك_ري_ورك_دب_ورك_DB_امسح": "cosmic_ray.work_db.WorkDB.clear",
    "كوسميك_ري_ورك_دب_ورك_DB_ضبط_مولتيبل_ريسولتس": "cosmic_ray.work_db.WorkDB.set_multiple_results",
    "كوسميك_ري_ورك_دب_ورك_DB_ضبط_نتيجة": "cosmic_ray.work_db.WorkDB.set_result",
    "كوسميك_ري_ورك_دب_ورك_عنصر_ستوراج": "cosmic_ray.work_db.WorkItemStorage",
    "كوسميك_ري_ورك_دب_ورك_نتيجة_ستوراج": "cosmic_ray.work_db.WorkResultStorage",
    "كوسميك_ري_ورك_دب_وس_دب": "cosmic_ray.work_db.use_db",
    "كوسميك_ري_ورك_دب_ينفاليد_سيسيون_خطأ": "cosmic_ray.work_db.InvalidSessionError",
    "كوسميك_ري_ورك_عنصر_تيست_اوتكوم": "cosmic_ray.work_item.TestOutcome",
    "كوسميك_ري_ورك_عنصر_موتاتيون_سبيك": "cosmic_ray.work_item.MutationSpec",
    "كوسميك_ري_ورك_عنصر_نص_ينوم": "cosmic_ray.work_item.StrEnum",
    "كوسميك_ري_ورك_عنصر_ورك_عنصر": "cosmic_ray.work_item.WorkItem",
    "كوسميك_ري_ورك_عنصر_ورك_عنصر_سينجل": "cosmic_ray.work_item.WorkItem.single",
    "كوسميك_ري_ورك_عنصر_ورك_نتيجة": "cosmic_ray.work_item.WorkResult",
    "كوسميك_ري_ورك_عنصر_وركير_اوتكوم": "cosmic_ray.work_item.WorkerOutcome",
    "كوسميك_ري_يكسيبتيونس_كوسميك_ري_تيستينج_استثناء": "cosmic_ray.exceptions.CosmicRayTestingException",
}

COSMIC_RAY_CONSTS = {
    "كوسميك_ري_ورك_عنصر_تيست_اوتكوم_سورفيفيد": "cosmic_ray.work_item.TestOutcome.SURVIVED",
    "كوسميك_ري_ورك_عنصر_تيست_اوتكوم_كيليد": "cosmic_ray.work_item.TestOutcome.KILLED",
    "كوسميك_ري_ورك_عنصر_تيست_اوتكوم_ينكومبيتينت": "cosmic_ray.work_item.TestOutcome.INCOMPETENT",
    "كوسميك_ري_ورك_عنصر_وركير_اوتكوم_NO_TEST": "cosmic_ray.work_item.WorkerOutcome.NO_TEST",
    "كوسميك_ري_ورك_عنصر_وركير_اوتكوم_ابنورمال": "cosmic_ray.work_item.WorkerOutcome.ABNORMAL",
    "كوسميك_ري_ورك_عنصر_وركير_اوتكوم_استثناء": "cosmic_ray.work_item.WorkerOutcome.EXCEPTION",
    "كوسميك_ري_ورك_عنصر_وركير_اوتكوم_سكيبيد": "cosmic_ray.work_item.WorkerOutcome.SKIPPED",
    "كوسميك_ري_ورك_عنصر_وركير_اوتكوم_نورمال": "cosmic_ray.work_item.WorkerOutcome.NORMAL",
}

IMPORT_MODULES = ['cosmic_ray', 'cosmic_ray.ast', 'cosmic_ray.ast.ast_query', 'cosmic_ray.cli', 'cosmic_ray.commands.execute', 'cosmic_ray.commands.init', 'cosmic_ray.commands.new_config', 'cosmic_ray.config', 'cosmic_ray.distribution.distributor', 'cosmic_ray.distribution.http', 'cosmic_ray.distribution.local', 'cosmic_ray.exceptions', 'cosmic_ray.modules', 'cosmic_ray.mutating', 'cosmic_ray.operators.binary_operator_replacement', 'cosmic_ray.operators.boolean_replacer', 'cosmic_ray.operators.break_continue', 'cosmic_ray.operators.comparison_operator_replacement', 'cosmic_ray.operators.exception_replacer', 'cosmic_ray.operators.keyword_replacer', 'cosmic_ray.operators.no_op', 'cosmic_ray.operators.number_replacer', 'cosmic_ray.operators.operator', 'cosmic_ray.operators.provider', 'cosmic_ray.operators.remove_decorator', 'cosmic_ray.operators.unary_operator_replacement', 'cosmic_ray.operators.util', 'cosmic_ray.operators.variable_inserter', 'cosmic_ray.operators.variable_replacer', 'cosmic_ray.operators.zero_iteration_for_loop', 'cosmic_ray.plugins', 'cosmic_ray.progress', 'cosmic_ray.timing', 'cosmic_ray.tools.filters.filter_app', 'cosmic_ray.tools.filters.git', 'cosmic_ray.tools.filters.line_filter', 'cosmic_ray.tools.filters.operators_filter', 'cosmic_ray.tools.filters.pragma_no_mutate', 'cosmic_ray.tools.html', 'cosmic_ray.tools.http_workers', 'cosmic_ray.tools.report', 'cosmic_ray.tools.survival_rate', 'cosmic_ray.util', 'cosmic_ray.work_db', 'cosmic_ray.work_item']
IMPORT_CHECK = r"(?<![\w.])(?:cosmic_ray)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COSMIC_RAY_HELP = [
    "# cosmic_ray - مكتبة cosmic_ray للغة APL",
]

_COSMIC_RAY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cosmic_ray_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COSMIC_RAY_CONSTS:
        return COSMIC_RAY_CONSTS[word]
    if word in COSMIC_RAY_FUNCS:
        return COSMIC_RAY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COSMIC_RAY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COSMIC_RAY_TOKEN.sub(_cosmic_ray_replace, text)

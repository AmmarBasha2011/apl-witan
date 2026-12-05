"""مولّد تلقائياً — مكتبة witan لـ APL.

مكتبة witan للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية witan، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WITAN_FUNCS = {
    "ويتان_أنواع_اكتب_نتيجة": "witan.types.WriteResult",
    "ويتان_أنواع_اليجنمينت_ستيل": "witan.types.AlignmentStyle",
    "ويتان_أنواع_انسخ_مدى_نتيجة": "witan.types.CopyRangeResult",
    "ويتان_أنواع_اوتبوت_إحصاءات": "witan.types.OutputStats",
    "ويتان_أنواع_اوتو_فيت_رو_نتيجة": "witan.types.AutoFitRowResult",
    "ويتان_أنواع_اوتو_فيت_كولومن_نتيجة": "witan.types.AutoFitColumnResult",
    "ويتان_أنواع_باسيك_بيانات_فاليداتيون_رول": "witan.types.BasicDataValidationRule",
    "ويتان_أنواع_بروتيكتيون_ستيل": "witan.types.ProtectionStyle",
    "ويتان_أنواع_بوردير_ستيل": "witan.types.BorderStyle",
    "ويتان_أنواع_بوردير_يدج_ستيل": "witan.types.BorderEdgeStyle",
    "ويتان_أنواع_بيانات_تابل_ساورك_فورمولا": "witan.types.DataTableSourceFormula",
    "ويتان_أنواع_بيانات_تابل_موتاتيون_نتيجة": "witan.types.DataTableMutationResult",
    "ويتان_أنواع_بيانات_فاليداتيون_برومبت": "witan.types.DataValidationPrompt",
    "ويتان_أنواع_بيانات_فاليداتيون_خطأ_اليرت": "witan.types.DataValidationErrorAlert",
    "ويتان_أنواع_بيانات_فاليداتيون_رول_بيلود": "witan.types.DataValidationRulePayload",
    "ويتان_أنواع_بيانات_فاليداتيون_سبيك": "witan.types.DataValidationSpec",
    "ويتان_أنواع_بيانات_فاليداتيون_معلومات": "witan.types.DataValidationInfo",
    "ويتان_أنواع_تابل_لوكوب_نتيجة": "witan.types.TableLookupResult",
    "ويتان_أنواع_تراك_اوتبوت": "witan.types.TraceOutput",
    "ويتان_أنواع_تراك_ينبوت": "witan.types.TraceInput",
    "ويتان_أنواع_تشارت_اري_فورمات_سبيك": "witan.types.ChartAreaFormatSpec",
    "ويتان_أنواع_تشارت_اكسيس_سبيك": "witan.types.ChartAxesSpec",
    "ويتان_أنواع_تشارت_اكسيس_سبيك_2": "witan.types.ChartAxisSpec",
    "ويتان_أنواع_تشارت_بلوت_اري_سبيك": "witan.types.ChartPlotAreaSpec",
    "ويتان_أنواع_تشارت_بلوت_اري_فورمات_سبيك": "witan.types.ChartPlotAreaFormatSpec",
    "ويتان_أنواع_تشارت_بوردير_فورمات_سبيك": "witan.types.ChartBorderFormatSpec",
    "ويتان_أنواع_تشارت_بوسيتيون": "witan.types.ChartPosition",
    "ويتان_أنواع_تشارت_بوسيتيون_انتشور": "witan.types.ChartPositionAnchor",
    "ويتان_أنواع_تشارت_بوسيتيون_ينبوت": "witan.types.ChartPositionInput",
    "ويتان_أنواع_تشارت_بيانات_لابيل_فورمات_سبيك": "witan.types.ChartDataLabelFormatSpec",
    "ويتان_أنواع_تشارت_بيانات_لابيلس_سبيك": "witan.types.ChartDataLabelsSpec",
    "ويتان_أنواع_تشارت_بين_خيارات_سبيك": "witan.types.ChartBinOptionsSpec",
    "ويتان_أنواع_تشارت_تيتل_سبيك": "witan.types.ChartTitleSpec",
    "ويتان_أنواع_تشارت_جمّع_سبيك": "witan.types.ChartGroupSpec",
    "ويتان_أنواع_تشارت_جمّع_سوماري": "witan.types.ChartGroupSummary",
    "ويتان_أنواع_تشارت_سبيك": "witan.types.ChartSpec",
    "ويتان_أنواع_تشارت_سوماري": "witan.types.ChartSummary",
    "ويتان_أنواع_تشارت_سيريس_سبيك": "witan.types.ChartSeriesSpec",
    "ويتان_أنواع_تشارت_سيريس_فورمات_سبيك": "witan.types.ChartSeriesFormatSpec",
    "ويتان_أنواع_تشارت_فونت_فورمات_سبيك": "witan.types.ChartFontFormatSpec",
    "ويتان_أنواع_تشارت_فيل_فورمات_سبيك": "witan.types.ChartFillFormatSpec",
    "ويتان_أنواع_تشارت_ليجيند_سبيك": "witan.types.ChartLegendSpec",
    "ويتان_أنواع_تشارت_ماركير_سبيك": "witan.types.ChartMarkerSpec",
    "ويتان_أنواع_تشارت_معلومات": "witan.types.ChartInfo",
    "ويتان_أنواع_تشارت_نص_ساورك": "witan.types.ChartTextSource",
    "ويتان_أنواع_تو_فاريابل_بيانات_تابل": "witan.types.TwoVariableDataTable",
    "ويتان_أنواع_تو_فاريابل_بيانات_تابل_سبيك": "witan.types.TwoVariableDataTableSpec",
    "ويتان_أنواع_ثريد_كومينت": "witan.types.ThreadComment",
    "ويتان_أنواع_ثريد_معلومات": "witan.types.ThreadInfo",
    "ويتان_أنواع_ثيم_كولورس": "witan.types.ThemeColors",
    "ويتان_أنواع_جد_اند_ريبلاك_نتيجة": "witan.types.FindAndReplaceResult",
    "ويتان_أنواع_جرادينت_فيل": "witan.types.GradientFill",
    "ويتان_أنواع_دياجنوستيك": "witan.types.Diagnostic",
    "ويتان_أنواع_دياجونال_بوردير_ستيل": "witan.types.DiagonalBorderStyle",
    "ويتان_أنواع_ديبيندينسي_سيل": "witan.types.DependencyCell",
    "ويتان_أنواع_ديبيندينسي_نتيجة": "witan.types.DependencyResult",
    "ويتان_أنواع_ديتيكتيد_تابل": "witan.types.DetectedTable",
    "ويتان_أنواع_ديفينيد_اسم": "witan.types.DefinedName",
    "ويتان_أنواع_رو_بروبيرتيس": "witan.types.RowProperties",
    "ويتان_أنواع_رو_ديمينسيون": "witan.types.RowDimension",
    "ويتان_أنواع_ريتش_نص_شغّل": "witan.types.RichTextRun",
    "ويتان_أنواع_ريجيكس": "witan.types.Regex",
    "ويتان_أنواع_ريجيكس_فروم_باتيرن": "witan.types.regex_from_pattern",
    "ويتان_أنواع_ستيل": "witan.types.Style",
    "ويتان_أنواع_سويب_نتيجة": "witan.types.SweepResult",
    "ويتان_أنواع_سويب_ينتري": "witan.types.SweepEntry",
    "ويتان_أنواع_سيرتش_رو": "witan.types.SearchRow",
    "ويتان_أنواع_سيرتش_سيل": "witan.types.SearchCell",
    "ويتان_أنواع_سيل_اكتب": "witan.types.CellWrite",
    "ويتان_أنواع_سيل_كورديناتيس": "witan.types.CellCoordinates",
    "ويتان_أنواع_شيت_اوتلين_بروبيرتيس": "witan.types.SheetOutlineProperties",
    "ويتان_أنواع_شيت_اوتلين_بروبيرتيس_حدّث": "witan.types.SheetOutlinePropertiesUpdate",
    "ويتان_أنواع_شيت_بروبيرتيس": "witan.types.SheetProperties",
    "ويتان_أنواع_شيت_بروبيرتيس_حدّث": "witan.types.SheetPropertiesUpdate",
    "ويتان_أنواع_شيت_ديسكريبتيون": "witan.types.SheetDescription",
    "ويتان_أنواع_شيت_عرض_بروبيرتيس": "witan.types.SheetViewProperties",
    "ويتان_أنواع_شيت_عرض_بروبيرتيس_حدّث": "witan.types.SheetViewPropertiesUpdate",
    "ويتان_أنواع_شيت_فورمات_بروبيرتيس": "witan.types.SheetFormatProperties",
    "ويتان_أنواع_شيت_فورمات_بروبيرتيس_حدّث": "witan.types.SheetFormatPropertiesUpdate",
    "ويتان_أنواع_شيت_معلومات": "witan.types.SheetInfo",
    "ويتان_أنواع_عرض_مدى_باوندس": "witan.types.ViewRangeBounds",
    "ويتان_أنواع_فورمولا_نتيجة": "witan.types.FormulaResult",
    "ويتان_أنواع_فونت_خيارات": "witan.types.FontOptions",
    "ويتان_أنواع_فونت_ستيل": "witan.types.FontStyle",
    "ويتان_أنواع_فيل_ستيل": "witan.types.FillStyle",
    "ويتان_أنواع_قائمة_بيانات_فاليداتيون_رول": "witan.types.ListDataValidationRule",
    "ويتان_أنواع_قائمة_وبجيكت": "witan.types.ListObject",
    "ويتان_أنواع_قائمة_وبجيكت_حدّث": "witan.types.ListObjectUpdate",
    "ويتان_أنواع_قائمة_وبجيكت_سبيك": "witan.types.ListObjectSpec",
    "ويتان_أنواع_قائمة_وبجيكت_كولومن": "witan.types.ListObjectColumn",
    "ويتان_أنواع_قائمة_وبجيكت_موتاتيون_نتيجة": "witan.types.ListObjectMutationResult",
    "ويتان_أنواع_قيمة": "witan.types.Value",
    "ويتان_أنواع_كف_بيانات_بار_إعداد": "witan.types.CfDataBarConfig",
    "ويتان_أنواع_كف_بيانات_بار_ثريشولد": "witan.types.CfDataBarThreshold",
    "ويتان_أنواع_كف_كولور_سكال_بوينت": "witan.types.CfColorScalePoint",
    "ويتان_أنواع_كوستوم_بيانات_فاليداتيون_رول": "witan.types.CustomDataValidationRule",
    "ويتان_أنواع_كولومن_بروبيرتيس": "witan.types.ColumnProperties",
    "ويتان_أنواع_كولومن_ديمينسيون": "witan.types.ColumnDimension",
    "ويتان_أنواع_كونديتيونال_فورماتينج_رول": "witan.types.ConditionalFormattingRule",
    "ويتان_أنواع_لينت_دياجنوستيك": "witan.types.LintDiagnostic",
    "ويتان_أنواع_لينت_دياجنوستيك_وبجيكت": "witan.types.LintDiagnosticObject",
    "ويتان_أنواع_لينت_نتيجة": "witan.types.LintResult",
    "ويتان_أنواع_لينك": "witan.types.Link",
    "ويتان_أنواع_نوت": "witan.types.Note",
    "ويتان_أنواع_واحد_فاريابل_رو_بيانات_تابل": "witan.types.OneVariableRowDataTable",
    "ويتان_أنواع_واحد_فاريابل_رو_بيانات_تابل_سبيك": "witan.types.OneVariableRowDataTableSpec",
    "ويتان_أنواع_واحد_فاريابل_كولومن_بيانات_تابل": "witan.types.OneVariableColumnDataTable",
    "ويتان_أنواع_واحد_فاريابل_كولومن_بيانات_تابل_سبيك": "witan.types.OneVariableColumnDataTableSpec",
    "ويتان_أنواع_وبداتيد_شيت_معلومات": "witan.types.UpdatedSheetInfo",
    "ويتان_أنواع_وركبوك_افتراضي_فونت": "witan.types.WorkbookDefaultFont",
    "ويتان_أنواع_وركبوك_بروبيرتيس": "witan.types.WorkbookProperties",
    "ويتان_أنواع_وركبوك_بروبيرتيس_حدّث": "witan.types.WorkbookPropertiesUpdate",
    "ويتان_أنواع_وركبوك_ميتاداتا": "witan.types.WorkbookMetadata",
    "ويتان_أنواع_يتيراتيف_كالكولاتيون_سيتينجس": "witan.types.IterativeCalculationSettings",
    "ويتان_أنواع_يماج_بوسيتيون": "witan.types.ImagePosition",
    "ويتان_أنواع_يماج_بوسيتيون_انتشور": "witan.types.ImagePositionAnchor",
    "ويتان_أنواع_يماج_بوسيتيون_ينبوت": "witan.types.ImagePositionInput",
    "ويتان_أنواع_يماج_حدّث": "witan.types.ImageUpdate",
    "ويتان_أنواع_يماج_ساورك": "witan.types.ImageSource",
    "ويتان_أنواع_يماج_سبيك": "witan.types.ImageSpec",
    "ويتان_أنواع_يماج_معلومات": "witan.types.ImageInfo",
    "ويتان_أنواع_ينفاليداتيد_تيل": "witan.types.InvalidatedTile",
    "ويتان_جوجل_شيت_اسينك_جوجل_شيت": "witan.google_sheet.AsyncGoogleSheet",
    "ويتان_جوجل_شيت_اسينك_جوجل_شيت_أغلق": "witan.google_sheet.AsyncGoogleSheet.close",
    "ويتان_جوجل_شيت_اسينك_جوجل_شيت_إنشاء": "witan.google_sheet.AsyncGoogleSheet.create",
    "ويتان_جوجل_شيت_اسينك_جوجل_شيت_انتظار_ونتيل_اوثوريزيد": "witan.google_sheet.AsyncGoogleSheet.wait_until_authorized",
    "ويتان_جوجل_شيت_اسينك_جوجل_شيت_اوثوريز_ورل": "witan.google_sheet.AsyncGoogleSheet.authorize_url",
    "ويتان_جوجل_شيت_اسينك_جوجل_شيت_هل_اوثوريزيد": "witan.google_sheet.AsyncGoogleSheet.is_authorized",
    "ويتان_جوجل_شيت_جوجل_شيت": "witan.google_sheet.GoogleSheet",
    "ويتان_جوجل_شيت_جوجل_شيت_أغلق": "witan.google_sheet.GoogleSheet.close",
    "ويتان_جوجل_شيت_جوجل_شيت_إنشاء": "witan.google_sheet.GoogleSheet.create",
    "ويتان_جوجل_شيت_جوجل_شيت_انتظار_ونتيل_اوثوريزيد": "witan.google_sheet.GoogleSheet.wait_until_authorized",
    "ويتان_جوجل_شيت_جوجل_شيت_اوثوريز_ورل": "witan.google_sheet.GoogleSheet.authorize_url",
    "ويتان_جوجل_شيت_جوجل_شيت_هل_اوثوريزيد": "witan.google_sheet.GoogleSheet.is_authorized",
    "ويتان_وركبوك_اسينك_وركبوك": "witan.workbook.AsyncWorkbook",
    "ويتان_وركبوك_اسينك_وركبوك_أضف_بيانات_تابل": "witan.workbook.AsyncWorkbook.add_data_table",
    "ويتان_وركبوك_اسينك_وركبوك_أضف_قائمة_وبجيكت": "witan.workbook.AsyncWorkbook.add_list_object",
    "ويتان_وركبوك_اسينك_وركبوك_أضف_يماج": "witan.workbook.AsyncWorkbook.add_image",
    "ويتان_وركبوك_اسينك_وركبوك_أغلق": "witan.workbook.AsyncWorkbook.close",
    "ويتان_وركبوك_اسينك_وركبوك_احذف_بيانات_تابل": "witan.workbook.AsyncWorkbook.delete_data_table",
    "ويتان_وركبوك_اسينك_وركبوك_احذف_بيانات_فاليداتيونس": "witan.workbook.AsyncWorkbook.remove_data_validations",
    "ويتان_وركبوك_اسينك_وركبوك_احذف_قائمة_وبجيكت": "witan.workbook.AsyncWorkbook.delete_list_object",
    "ويتان_وركبوك_اسينك_وركبوك_احذف_يماج": "witan.workbook.AsyncWorkbook.delete_image",
    "ويتان_وركبوك_اسينك_وركبوك_جلب_بيانات_تابل": "witan.workbook.AsyncWorkbook.get_data_table",
    "ويتان_وركبوك_اسينك_وركبوك_جلب_بيانات_فاليداتيونس": "witan.workbook.AsyncWorkbook.get_data_validations",
    "ويتان_وركبوك_اسينك_وركبوك_جلب_قائمة_وبجيكت": "witan.workbook.AsyncWorkbook.get_list_object",
    "ويتان_وركبوك_اسينك_وركبوك_جلب_يماج": "witan.workbook.AsyncWorkbook.get_image",
    "ويتان_وركبوك_اسينك_وركبوك_ساف": "witan.workbook.AsyncWorkbook.save",
    "ويتان_وركبوك_اسينك_وركبوك_سويب_ينبوتس": "witan.workbook.AsyncWorkbook.sweep_inputs",
    "ويتان_وركبوك_اسينك_وركبوك_سيناريوس": "witan.workbook.AsyncWorkbook.scenarios",
    "ويتان_وركبوك_اسينك_وركبوك_ضبط_بيانات_فاليداتيونس": "witan.workbook.AsyncWorkbook.set_data_validations",
    "ويتان_وركبوك_اسينك_وركبوك_ضبط_قائمة_وبجيكت": "witan.workbook.AsyncWorkbook.set_list_object",
    "ويتان_وركبوك_اسينك_وركبوك_ضبط_يماج": "witan.workbook.AsyncWorkbook.set_image",
    "ويتان_وركبوك_اسينك_وركبوك_قائمة_يماجيس": "witan.workbook.AsyncWorkbook.list_images",
    "ويتان_وركبوك_اسينك_وركبوك_يفالوات_فورمولا": "witan.workbook.AsyncWorkbook.evaluate_formula",
    "ويتان_وركبوك_اسينك_وركبوك_يفالوات_فورمولاس": "witan.workbook.AsyncWorkbook.evaluate_formulas",
    "ويتان_وركبوك_وركبوك": "witan.workbook.Workbook",
    "ويتان_وركبوك_وركبوك_أضف_بيانات_تابل": "witan.workbook.Workbook.add_data_table",
    "ويتان_وركبوك_وركبوك_أضف_قائمة_وبجيكت": "witan.workbook.Workbook.add_list_object",
    "ويتان_وركبوك_وركبوك_أضف_يماج": "witan.workbook.Workbook.add_image",
    "ويتان_وركبوك_وركبوك_أغلق": "witan.workbook.Workbook.close",
    "ويتان_وركبوك_وركبوك_احذف_بيانات_تابل": "witan.workbook.Workbook.delete_data_table",
    "ويتان_وركبوك_وركبوك_احذف_بيانات_فاليداتيونس": "witan.workbook.Workbook.remove_data_validations",
    "ويتان_وركبوك_وركبوك_احذف_قائمة_وبجيكت": "witan.workbook.Workbook.delete_list_object",
    "ويتان_وركبوك_وركبوك_احذف_يماج": "witan.workbook.Workbook.delete_image",
    "ويتان_وركبوك_وركبوك_جلب_بيانات_تابل": "witan.workbook.Workbook.get_data_table",
    "ويتان_وركبوك_وركبوك_جلب_بيانات_فاليداتيونس": "witan.workbook.Workbook.get_data_validations",
    "ويتان_وركبوك_وركبوك_جلب_قائمة_وبجيكت": "witan.workbook.Workbook.get_list_object",
    "ويتان_وركبوك_وركبوك_جلب_يماج": "witan.workbook.Workbook.get_image",
    "ويتان_وركبوك_وركبوك_ساف": "witan.workbook.Workbook.save",
    "ويتان_وركبوك_وركبوك_سويب_ينبوتس": "witan.workbook.Workbook.sweep_inputs",
    "ويتان_وركبوك_وركبوك_سيناريوس": "witan.workbook.Workbook.scenarios",
    "ويتان_وركبوك_وركبوك_ضبط_بيانات_فاليداتيونس": "witan.workbook.Workbook.set_data_validations",
    "ويتان_وركبوك_وركبوك_ضبط_قائمة_وبجيكت": "witan.workbook.Workbook.set_list_object",
    "ويتان_وركبوك_وركبوك_ضبط_يماج": "witan.workbook.Workbook.set_image",
    "ويتان_وركبوك_وركبوك_قائمة_يماجيس": "witan.workbook.Workbook.list_images",
    "ويتان_وركبوك_وركبوك_يفالوات_فورمولا": "witan.workbook.Workbook.evaluate_formula",
    "ويتان_وركبوك_وركبوك_يفالوات_فورمولاس": "witan.workbook.Workbook.evaluate_formulas",
    "ويتان_يكسيبتيونس_هل_جوجل_اوث_ريكويريد": "witan.exceptions.is_google_auth_required",
    "ويتان_يكسيبتيونس_هل_نيدس_ملف_اوثوريزاتيون": "witan.exceptions.is_needs_file_authorization",
    "ويتان_يكسيبتيونس_ويتان_RPC_خطأ": "witan.exceptions.WitanRPCError",
    "ويتان_يكسيبتيونس_ويتان_بروسيس_خطأ": "witan.exceptions.WitanProcessError",
    "ويتان_يكسيبتيونس_ويتان_خطأ": "witan.exceptions.WitanError",
    "ويتان_يكسيبتيونس_ويتان_مهلة_خطأ": "witan.exceptions.WitanTimeoutError",
}

WITAN_CONSTS = {
}

IMPORT_MODULES = ['witan', 'witan.exceptions', 'witan.google_sheet', 'witan.types', 'witan.workbook']
IMPORT_CHECK = r"(?<![\w.])(?:witan)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WITAN_HELP = [
    "# witan - مكتبة witan للغة APL",
]

_WITAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _witan_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WITAN_CONSTS:
        return WITAN_CONSTS[word]
    if word in WITAN_FUNCS:
        return WITAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WITAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WITAN_TOKEN.sub(_witan_replace, text)

"""مولّد تلقائياً — مكتبة pytest_opentelemetry لـ APL.

مكتبة pytest_opentelemetry للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_opentelemetry، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_OPENTELEMETRY_FUNCS = {
    "مكتبة_اتريبوتيس_باراميتير_اتريبوت": "pytest_opentelemetry.attributes.parameter_attribute",
    "مكتبة_اتريبوتيس_ساف_ريبر": "pytest_opentelemetry.attributes.safe_repr",
    "مكتبة_بروفيدير_بويلد_تراسير_بروفيدير": "pytest_opentelemetry.provider.build_tracer_provider",
    "مكتبة_بروفيدير_سبان_يكسبورتيرس": "pytest_opentelemetry.provider.span_exporters",
    "مكتبة_بروفيدير_كونتينير_ريساورك_ديتيكتورس": "pytest_opentelemetry.provider.container_resource_detectors",
    "مكتبة_بلوجين_بيتيست_ادوبتيون": "pytest_opentelemetry.plugin.pytest_addoption",
    "مكتبة_بلوجين_بيتيست_كونفيجور": "pytest_opentelemetry.plugin.pytest_configure",
    "مكتبة_ريساورك_كوديباس_ريساورك_ديتيكتور": "pytest_opentelemetry.resource.CodebaseResourceDetector",
    "مكتبة_ريساورك_كوديباس_ريساورك_ديتيكتور_جلب_سويت_اسم": "pytest_opentelemetry.resource.CodebaseResourceDetector.get_suite_name",
    "مكتبة_ريساورك_كوديباس_ريساورك_ديتيكتور_جلب_كوديباس_اسم": "pytest_opentelemetry.resource.CodebaseResourceDetector.get_codebase_name",
    "مكتبة_ريساورك_كوديباس_ريساورك_ديتيكتور_جلب_كوديباس_فيرسيون": "pytest_opentelemetry.resource.CodebaseResourceDetector.get_codebase_version",
    "مكتبة_ريساورك_كوديباس_ريساورك_ديتيكتور_ديتيكت": "pytest_opentelemetry.resource.CodebaseResourceDetector.detect",
    "مكتبة_عناصر_ريكورد_خطأ": "pytest_opentelemetry.items.record_error",
    "مكتبة_عناصر_سبان_اسم": "pytest_opentelemetry.items.span_name",
    "مكتبة_عناصر_عنصر_اتريبوتيس": "pytest_opentelemetry.items.item_attributes",
    "مكتبة_عناصر_عنصر_باراميتيرس": "pytest_opentelemetry.items.item_parameters",
    "مكتبة_عناصر_عنصر_سبانس": "pytest_opentelemetry.items.ItemSpans",
    "مكتبة_عناصر_عنصر_سبانس_بدء_ديفيريد": "pytest_opentelemetry.items.ItemSpans.start_deferred",
    "مكتبة_عناصر_عنصر_سبانس_بوستبون": "pytest_opentelemetry.items.ItemSpans.postpone",
    "مكتبة_عناصر_عنصر_سبانس_تيرينج_دون": "pytest_opentelemetry.items.ItemSpans.tearing_down",
    "مكتبة_عناصر_عنصر_سبانس_رونينج": "pytest_opentelemetry.items.ItemSpans.running",
    "مكتبة_عناصر_عنصر_سبانس_سيتينج_وب": "pytest_opentelemetry.items.ItemSpans.setting_up",
    "مكتبة_عناصر_عنصر_سبانس_كالينج": "pytest_opentelemetry.items.ItemSpans.calling",
    "مكتبة_عناصر_عنصر_سبانس_مارك_تيردون": "pytest_opentelemetry.items.ItemSpans.mark_teardown",
    "مكتبة_عناصر_عنصر_سبانس_نهاية_تيردون": "pytest_opentelemetry.items.ItemSpans.end_teardown",
    "مكتبة_عناصر_فونكتيون_اسم": "pytest_opentelemetry.items.function_name",
    "مكتبة_عناصر_وس_كونتيكست": "pytest_opentelemetry.items.use_context",
    "مكتبة_فيكستوريس_تراك_فيكستور": "pytest_opentelemetry.fixtures.trace_fixture",
    "مكتبة_فيكستوريس_فيكستور_اتريبوتيس": "pytest_opentelemetry.fixtures.fixture_attributes",
    "مكتبة_فيكستوريس_كود_فروم_فيكستوريديف": "pytest_opentelemetry.fixtures.code_from_fixturedef",
    "مكتبة_ينسترومينتاتيون_افتح_تيليميتري_بلوجين": "pytest_opentelemetry.instrumentation.OpenTelemetryPlugin",
    "مكتبة_ينسترومينتاتيون_افتح_تيليميتري_بلوجين_بيتيست_رونتيست_لوجريبورت": "pytest_opentelemetry.instrumentation.OpenTelemetryPlugin.pytest_runtest_logreport",
    "مكتبة_ينسترومينتاتيون_افتح_تيليميتري_بلوجين_بيتيست_سيسيونستارت": "pytest_opentelemetry.instrumentation.OpenTelemetryPlugin.pytest_sessionstart",
    "مكتبة_ينسترومينتاتيون_افتح_تيليميتري_بلوجين_بيتيست_كوليكتريبورت": "pytest_opentelemetry.instrumentation.OpenTelemetryPlugin.pytest_collectreport",
    "مكتبة_ينسترومينتاتيون_افتح_تيليميتري_بلوجين_بيتيست_كوليكتيون": "pytest_opentelemetry.instrumentation.OpenTelemetryPlugin.pytest_collection",
    "مكتبة_ينسترومينتاتيون_افتح_تيليميتري_بلوجين_نهاية_شغّل": "pytest_opentelemetry.instrumentation.OpenTelemetryPlugin.end_run",
    "مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين": "pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin",
    "مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_اوتسيد_تيستس": "pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.outside_tests",
    "مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_بيتيست_استثناء_ينتيراكت": "pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.pytest_exception_interact",
    "مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_بيتيست_رونتيست_استدعاء": "pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.pytest_runtest_call",
    "مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_بيتيست_رونتيست_بروتوكول": "pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.pytest_runtest_protocol",
    "مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_بيتيست_رونتيست_تيردون": "pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.pytest_runtest_teardown",
    "مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_بيتيست_رونتيست_سيتوب": "pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.pytest_runtest_setup",
    "مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_بيتيست_رونتيست_لوجريبورت": "pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.pytest_runtest_logreport",
    "مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_بيتيست_سيسيونفينيش": "pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.pytest_sessionfinish",
    "مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_بيتيست_فيكستور_سيتوب": "pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.pytest_fixture_setup",
    "مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_بيتيست_كونفيجور": "pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.pytest_configure",
    "مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_تري_فورك_فلوش": "pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.try_force_flush",
    "مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_جلب_تراك_بارينت": "pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.get_trace_parent",
    "مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_نهاية_شغّل": "pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.end_run",
    "مكتبة_ينسترومينتاتيون_كسديست_افتح_تيليميتري_بلوجين": "pytest_opentelemetry.instrumentation.XdistOpenTelemetryPlugin",
    "مكتبة_ينسترومينتاتيون_كسديست_افتح_تيليميتري_بلوجين_بيتيست_كسديست_نود_كوليكتيون_فينيشيد": "pytest_opentelemetry.instrumentation.XdistOpenTelemetryPlugin.pytest_xdist_node_collection_finished",
    "مكتبة_ينسترومينتاتيون_كسديست_افتح_تيليميتري_بلوجين_بيتيست_كوليكتيون": "pytest_opentelemetry.instrumentation.XdistOpenTelemetryPlugin.pytest_collection",
    "مكتبة_ينسترومينتاتيون_كسديست_افتح_تيليميتري_بلوجين_بيتيست_كونفيجور": "pytest_opentelemetry.instrumentation.XdistOpenTelemetryPlugin.pytest_configure",
    "مكتبة_ينسترومينتاتيون_كسديست_افتح_تيليميتري_بلوجين_بيتيست_كونفيجور_نود": "pytest_opentelemetry.instrumentation.XdistOpenTelemetryPlugin.pytest_configure_node",
    "مكتبة_ينسترومينتاتيون_كسديست_افتح_تيليميتري_بلوجين_جلب_تراك_بارينت": "pytest_opentelemetry.instrumentation.XdistOpenTelemetryPlugin.get_trace_parent",
    "مكتبة_ينسترومينتاتيون_وس_ريل_وقت_وندير_فريزيجون": "pytest_opentelemetry.instrumentation.use_real_time_under_freezegun",
}

PYTEST_OPENTELEMETRY_CONSTS = {
    "مكتبة_اتريبوتيس_MAX_باراميتير_طول": "pytest_opentelemetry.attributes.MAX_PARAMETER_LENGTH",
    "مكتبة_بروفيدير_OTEL_تراسيس_يكسبورتير": "pytest_opentelemetry.provider.OTEL_TRACES_EXPORTER",
    "مكتبة_بروفيدير_OTEL_يكسبورتير_OTLP_بروتوكول": "pytest_opentelemetry.provider.OTEL_EXPORTER_OTLP_PROTOCOL",
    "مكتبة_بروفيدير_OTEL_يكسبورتير_OTLP_تراسيس_بروتوكول": "pytest_opentelemetry.provider.OTEL_EXPORTER_OTLP_TRACES_PROTOCOL",
    "مكتبة_ريساورك_JUNIT_SUITE_NAME_افتراضي": "pytest_opentelemetry.resource.JUNIT_SUITE_NAME_DEFAULT",
    "مكتبة_ريساورك_سيرفيك_NAME": "pytest_opentelemetry.resource.SERVICE_NAME",
    "مكتبة_ريساورك_سيرفيك_فيرسيون": "pytest_opentelemetry.resource.SERVICE_VERSION",
    "مكتبة_عناصر_CODE_فونكتيون": "pytest_opentelemetry.items.CODE_FUNCTION",
    "مكتبة_عناصر_CODE_فيليباث": "pytest_opentelemetry.items.CODE_FILEPATH",
    "مكتبة_عناصر_CODE_لينينو": "pytest_opentelemetry.items.CODE_LINENO",
    "مكتبة_فيكستوريس_CODE_فونكتيون": "pytest_opentelemetry.fixtures.CODE_FUNCTION",
    "مكتبة_فيكستوريس_CODE_فيليباث": "pytest_opentelemetry.fixtures.CODE_FILEPATH",
    "مكتبة_فيكستوريس_CODE_لينينو": "pytest_opentelemetry.fixtures.CODE_LINENO",
    "مكتبة_ينسترومينتاتيون_TYPE_تشيكينج": "pytest_opentelemetry.instrumentation.TYPE_CHECKING",
    "مكتبة_ينسترومينتاتيون_استثناء_ستاكتراك": "pytest_opentelemetry.instrumentation.EXCEPTION_STACKTRACE",
}

IMPORT_MODULES = ['pytest_opentelemetry', 'pytest_opentelemetry.attributes', 'pytest_opentelemetry.fixtures', 'pytest_opentelemetry.instrumentation', 'pytest_opentelemetry.items', 'pytest_opentelemetry.plugin', 'pytest_opentelemetry.provider', 'pytest_opentelemetry.resource']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_opentelemetry)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_OPENTELEMETRY_HELP = [
    "# pytest_opentelemetry - مكتبة pytest_opentelemetry للغة APL",
]

_PYTEST_OPENTELEMETRY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_opentelemetry_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_OPENTELEMETRY_CONSTS:
        return PYTEST_OPENTELEMETRY_CONSTS[word]
    if word in PYTEST_OPENTELEMETRY_FUNCS:
        return PYTEST_OPENTELEMETRY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_OPENTELEMETRY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_OPENTELEMETRY_TOKEN.sub(_pytest_opentelemetry_replace, text)

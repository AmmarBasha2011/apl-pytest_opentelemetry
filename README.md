Last updated: 2026-12-25

# مكتبة pytest_opentelemetry للغة APL

مكتبة pytest_opentelemetry للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_opentelemetry`.

## التثبيت

```
عمار مكتبة تحميل pytest_opentelemetry
```

أو من داخل مشروعك:

```apl
استورد pytest_opentelemetry
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_opentelemetry`، فلازم تكون متسطبة:

```
pip install pytest-opentelemetry
```

## الكلمات اللي بتضيفها

**72 عنصراً عربياً** (الدوال: 57، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_اتريبوتيس_باراميتير_اتريبوت` | `pytest_opentelemetry.attributes.parameter_attribute` | دالة |
| `مكتبة_اتريبوتيس_ساف_ريبر` | `pytest_opentelemetry.attributes.safe_repr` | دالة |
| `مكتبة_بروفيدير_بويلد_تراسير_بروفيدير` | `pytest_opentelemetry.provider.build_tracer_provider` | دالة |
| `مكتبة_بروفيدير_سبان_يكسبورتيرس` | `pytest_opentelemetry.provider.span_exporters` | دالة |
| `مكتبة_بروفيدير_كونتينير_ريساورك_ديتيكتورس` | `pytest_opentelemetry.provider.container_resource_detectors` | دالة |
| `مكتبة_بلوجين_بيتيست_ادوبتيون` | `pytest_opentelemetry.plugin.pytest_addoption` | دالة |
| `مكتبة_بلوجين_بيتيست_كونفيجور` | `pytest_opentelemetry.plugin.pytest_configure` | دالة |
| `مكتبة_ريساورك_كوديباس_ريساورك_ديتيكتور` | `pytest_opentelemetry.resource.CodebaseResourceDetector` | دالة |
| `مكتبة_ريساورك_كوديباس_ريساورك_ديتيكتور_جلب_سويت_اسم` | `pytest_opentelemetry.resource.CodebaseResourceDetector.get_suite_name` | دالة |
| `مكتبة_ريساورك_كوديباس_ريساورك_ديتيكتور_جلب_كوديباس_اسم` | `pytest_opentelemetry.resource.CodebaseResourceDetector.get_codebase_name` | دالة |
| `مكتبة_ريساورك_كوديباس_ريساورك_ديتيكتور_جلب_كوديباس_فيرسيون` | `pytest_opentelemetry.resource.CodebaseResourceDetector.get_codebase_version` | دالة |
| `مكتبة_ريساورك_كوديباس_ريساورك_ديتيكتور_ديتيكت` | `pytest_opentelemetry.resource.CodebaseResourceDetector.detect` | دالة |
| `مكتبة_عناصر_ريكورد_خطأ` | `pytest_opentelemetry.items.record_error` | دالة |
| `مكتبة_عناصر_سبان_اسم` | `pytest_opentelemetry.items.span_name` | دالة |
| `مكتبة_عناصر_عنصر_اتريبوتيس` | `pytest_opentelemetry.items.item_attributes` | دالة |
| `مكتبة_عناصر_عنصر_باراميتيرس` | `pytest_opentelemetry.items.item_parameters` | دالة |
| `مكتبة_عناصر_عنصر_سبانس` | `pytest_opentelemetry.items.ItemSpans` | دالة |
| `مكتبة_عناصر_عنصر_سبانس_بدء_ديفيريد` | `pytest_opentelemetry.items.ItemSpans.start_deferred` | دالة |
| `مكتبة_عناصر_عنصر_سبانس_بوستبون` | `pytest_opentelemetry.items.ItemSpans.postpone` | دالة |
| `مكتبة_عناصر_عنصر_سبانس_تيرينج_دون` | `pytest_opentelemetry.items.ItemSpans.tearing_down` | دالة |
| `مكتبة_عناصر_عنصر_سبانس_رونينج` | `pytest_opentelemetry.items.ItemSpans.running` | دالة |
| `مكتبة_عناصر_عنصر_سبانس_سيتينج_وب` | `pytest_opentelemetry.items.ItemSpans.setting_up` | دالة |
| `مكتبة_عناصر_عنصر_سبانس_كالينج` | `pytest_opentelemetry.items.ItemSpans.calling` | دالة |
| `مكتبة_عناصر_عنصر_سبانس_مارك_تيردون` | `pytest_opentelemetry.items.ItemSpans.mark_teardown` | دالة |
| `مكتبة_عناصر_عنصر_سبانس_نهاية_تيردون` | `pytest_opentelemetry.items.ItemSpans.end_teardown` | دالة |
| `مكتبة_عناصر_فونكتيون_اسم` | `pytest_opentelemetry.items.function_name` | دالة |
| `مكتبة_عناصر_وس_كونتيكست` | `pytest_opentelemetry.items.use_context` | دالة |
| `مكتبة_فيكستوريس_تراك_فيكستور` | `pytest_opentelemetry.fixtures.trace_fixture` | دالة |
| `مكتبة_فيكستوريس_فيكستور_اتريبوتيس` | `pytest_opentelemetry.fixtures.fixture_attributes` | دالة |
| `مكتبة_فيكستوريس_كود_فروم_فيكستوريديف` | `pytest_opentelemetry.fixtures.code_from_fixturedef` | دالة |
| `مكتبة_ينسترومينتاتيون_افتح_تيليميتري_بلوجين` | `pytest_opentelemetry.instrumentation.OpenTelemetryPlugin` | دالة |
| `مكتبة_ينسترومينتاتيون_افتح_تيليميتري_بلوجين_بيتيست_رونتيست_لوجريبورت` | `pytest_opentelemetry.instrumentation.OpenTelemetryPlugin.pytest_runtest_logreport` | دالة |
| `مكتبة_ينسترومينتاتيون_افتح_تيليميتري_بلوجين_بيتيست_سيسيونستارت` | `pytest_opentelemetry.instrumentation.OpenTelemetryPlugin.pytest_sessionstart` | دالة |
| `مكتبة_ينسترومينتاتيون_افتح_تيليميتري_بلوجين_بيتيست_كوليكتريبورت` | `pytest_opentelemetry.instrumentation.OpenTelemetryPlugin.pytest_collectreport` | دالة |
| `مكتبة_ينسترومينتاتيون_افتح_تيليميتري_بلوجين_بيتيست_كوليكتيون` | `pytest_opentelemetry.instrumentation.OpenTelemetryPlugin.pytest_collection` | دالة |
| `مكتبة_ينسترومينتاتيون_افتح_تيليميتري_بلوجين_نهاية_شغّل` | `pytest_opentelemetry.instrumentation.OpenTelemetryPlugin.end_run` | دالة |
| `مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين` | `pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin` | دالة |
| `مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_اوتسيد_تيستس` | `pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.outside_tests` | دالة |
| `مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_بيتيست_استثناء_ينتيراكت` | `pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.pytest_exception_interact` | دالة |
| `مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_بيتيست_رونتيست_استدعاء` | `pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.pytest_runtest_call` | دالة |
| `مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_بيتيست_رونتيست_بروتوكول` | `pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.pytest_runtest_protocol` | دالة |
| `مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_بيتيست_رونتيست_تيردون` | `pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.pytest_runtest_teardown` | دالة |
| `مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_بيتيست_رونتيست_سيتوب` | `pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.pytest_runtest_setup` | دالة |
| `مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_بيتيست_رونتيست_لوجريبورت` | `pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.pytest_runtest_logreport` | دالة |
| `مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_بيتيست_سيسيونفينيش` | `pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.pytest_sessionfinish` | دالة |
| `مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_بيتيست_فيكستور_سيتوب` | `pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.pytest_fixture_setup` | دالة |
| `مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_بيتيست_كونفيجور` | `pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.pytest_configure` | دالة |
| `مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_تري_فورك_فلوش` | `pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.try_force_flush` | دالة |
| `مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_جلب_تراك_بارينت` | `pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.get_trace_parent` | دالة |
| `مكتبة_ينسترومينتاتيون_بير_تيست_افتح_تيليميتري_بلوجين_نهاية_شغّل` | `pytest_opentelemetry.instrumentation.PerTestOpenTelemetryPlugin.end_run` | دالة |
| `مكتبة_ينسترومينتاتيون_كسديست_افتح_تيليميتري_بلوجين` | `pytest_opentelemetry.instrumentation.XdistOpenTelemetryPlugin` | دالة |
| `مكتبة_ينسترومينتاتيون_كسديست_افتح_تيليميتري_بلوجين_بيتيست_كسديست_نود_كوليكتيون_فينيشيد` | `pytest_opentelemetry.instrumentation.XdistOpenTelemetryPlugin.pytest_xdist_node_collection_finished` | دالة |
| `مكتبة_ينسترومينتاتيون_كسديست_افتح_تيليميتري_بلوجين_بيتيست_كوليكتيون` | `pytest_opentelemetry.instrumentation.XdistOpenTelemetryPlugin.pytest_collection` | دالة |
| `مكتبة_ينسترومينتاتيون_كسديست_افتح_تيليميتري_بلوجين_بيتيست_كونفيجور` | `pytest_opentelemetry.instrumentation.XdistOpenTelemetryPlugin.pytest_configure` | دالة |
| `مكتبة_ينسترومينتاتيون_كسديست_افتح_تيليميتري_بلوجين_بيتيست_كونفيجور_نود` | `pytest_opentelemetry.instrumentation.XdistOpenTelemetryPlugin.pytest_configure_node` | دالة |
| `مكتبة_ينسترومينتاتيون_كسديست_افتح_تيليميتري_بلوجين_جلب_تراك_بارينت` | `pytest_opentelemetry.instrumentation.XdistOpenTelemetryPlugin.get_trace_parent` | دالة |
| `مكتبة_ينسترومينتاتيون_وس_ريل_وقت_وندير_فريزيجون` | `pytest_opentelemetry.instrumentation.use_real_time_under_freezegun` | دالة |
| `مكتبة_اتريبوتيس_MAX_باراميتير_طول` | `pytest_opentelemetry.attributes.MAX_PARAMETER_LENGTH` | ثابت |
| `مكتبة_بروفيدير_OTEL_تراسيس_يكسبورتير` | `pytest_opentelemetry.provider.OTEL_TRACES_EXPORTER` | ثابت |
| `مكتبة_بروفيدير_OTEL_يكسبورتير_OTLP_بروتوكول` | `pytest_opentelemetry.provider.OTEL_EXPORTER_OTLP_PROTOCOL` | ثابت |
| `مكتبة_بروفيدير_OTEL_يكسبورتير_OTLP_تراسيس_بروتوكول` | `pytest_opentelemetry.provider.OTEL_EXPORTER_OTLP_TRACES_PROTOCOL` | ثابت |
| `مكتبة_ريساورك_JUNIT_SUITE_NAME_افتراضي` | `pytest_opentelemetry.resource.JUNIT_SUITE_NAME_DEFAULT` | ثابت |
| `مكتبة_ريساورك_سيرفيك_NAME` | `pytest_opentelemetry.resource.SERVICE_NAME` | ثابت |
| `مكتبة_ريساورك_سيرفيك_فيرسيون` | `pytest_opentelemetry.resource.SERVICE_VERSION` | ثابت |
| `مكتبة_عناصر_CODE_فونكتيون` | `pytest_opentelemetry.items.CODE_FUNCTION` | ثابت |
| `مكتبة_عناصر_CODE_فيليباث` | `pytest_opentelemetry.items.CODE_FILEPATH` | ثابت |
| `مكتبة_عناصر_CODE_لينينو` | `pytest_opentelemetry.items.CODE_LINENO` | ثابت |
| `مكتبة_فيكستوريس_CODE_فونكتيون` | `pytest_opentelemetry.fixtures.CODE_FUNCTION` | ثابت |
| `مكتبة_فيكستوريس_CODE_فيليباث` | `pytest_opentelemetry.fixtures.CODE_FILEPATH` | ثابت |
| `مكتبة_فيكستوريس_CODE_لينينو` | `pytest_opentelemetry.fixtures.CODE_LINENO` | ثابت |
| `مكتبة_ينسترومينتاتيون_TYPE_تشيكينج` | `pytest_opentelemetry.instrumentation.TYPE_CHECKING` | ثابت |
| `مكتبة_ينسترومينتاتيون_استثناء_ستاكتراك` | `pytest_opentelemetry.instrumentation.EXCEPTION_STACKTRACE` | ثابت |

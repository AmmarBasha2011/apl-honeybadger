Last updated: 2026-12-05

# مكتبة honeybadger للغة APL

مكتبة honeybadger للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `honeybadger`.

## التثبيت

```
عمار مكتبة تحميل honeybadger
```

أو من داخل مشروعك:

```apl
استورد honeybadger
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `honeybadger`، فلازم تكون متسطبة:

```
pip install honeybadger
```

## الكلمات اللي بتضيفها

**125 عنصراً عربياً** (الدوال: 119، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هونيبادجير_أنواع_يفينتس_سيند_ستاتوس` | `honeybadger.types.EventsSendStatus` | دالة |
| `هونيبادجير_أنواع_يفينتس_سيند_نتيجة` | `honeybadger.types.EventsSendResult` | دالة |
| `هونيبادجير_إعداد_ASGI_إعداد` | `honeybadger.config.ASGIConfig` | دالة |
| `هونيبادجير_إعداد_DB_إعداد` | `honeybadger.config.DBConfig` | دالة |
| `هونيبادجير_إعداد_أساس_إعداد` | `honeybadger.config.BaseConfig` | دالة |
| `هونيبادجير_إعداد_أساس_إعداد_قبل_نوتيفي` | `honeybadger.config.BaseConfig.before_notify` | دالة |
| `هونيبادجير_إعداد_أساس_إعداد_قبل_يفينت` | `honeybadger.config.BaseConfig.before_event` | دالة |
| `هونيبادجير_إعداد_افتراضي_يكسكلوديد_كويريس` | `honeybadger.config.default_excluded_queries` | دالة |
| `هونيبادجير_إعداد_داتاكلاس_فروم_قاموس` | `honeybadger.config.dataclass_from_dict` | دالة |
| `هونيبادجير_إعداد_دجانجو_إعداد` | `honeybadger.config.DjangoConfig` | دالة |
| `هونيبادجير_إعداد_سيليري_إعداد` | `honeybadger.config.CeleryConfig` | دالة |
| `هونيبادجير_إعداد_صفّي_اند_وارن_ونكنون` | `honeybadger.config.filter_and_warn_unknown` | دالة |
| `هونيبادجير_إعداد_فلاسك_إعداد` | `honeybadger.config.FlaskConfig` | دالة |
| `هونيبادجير_إعداد_كونفيجوراتيون` | `honeybadger.config.Configuration` | دالة |
| `هونيبادجير_إعداد_كونفيجوراتيون_ضبط_12_عامل_إعداد` | `honeybadger.config.Configuration.set_12factor_config` | دالة |
| `هونيبادجير_إعداد_كونفيجوراتيون_ضبط_إعداد_فروم_قاموس` | `honeybadger.config.Configuration.set_config_from_dict` | دالة |
| `هونيبادجير_إعداد_كونفيجوراتيون_هل_ديف` | `honeybadger.config.Configuration.is_dev` | دالة |
| `هونيبادجير_إعداد_وبان_إعداد` | `honeybadger.config.ObanConfig` | دالة |
| `هونيبادجير_إعداد_ينسيغتس_إعداد` | `honeybadger.config.InsightsConfig` | دالة |
| `هونيبادجير_بروتوكولس_كونيكتيون` | `honeybadger.protocols.Connection` | دالة |
| `هونيبادجير_بروتوكولس_كونيكتيون_سيند_نوتيك` | `honeybadger.protocols.Connection.send_notice` | دالة |
| `هونيبادجير_بروتوكولس_كونيكتيون_سيند_يفينتس` | `honeybadger.protocols.Connection.send_events` | دالة |
| `هونيبادجير_بلوجينس_بلوجين` | `honeybadger.plugins.Plugin` | دالة |
| `هونيبادجير_بلوجينس_بلوجين_جينيرات_بيلود` | `honeybadger.plugins.Plugin.generate_payload` | دالة |
| `هونيبادجير_بلوجينس_بلوجين_سوبورتس` | `honeybadger.plugins.Plugin.supports` | دالة |
| `هونيبادجير_بلوجينس_بلوجين_ماناجير` | `honeybadger.plugins.PluginManager` | دالة |
| `هونيبادجير_بلوجينس_بلوجين_ماناجير_جينيرات_بيلود` | `honeybadger.plugins.PluginManager.generate_payload` | دالة |
| `هونيبادجير_بلوجينس_بلوجين_ماناجير_ريجيستير` | `honeybadger.plugins.PluginManager.register` | دالة |
| `هونيبادجير_بيلود_إحصاءات_بيلود` | `honeybadger.payload.stats_payload` | دالة |
| `هونيبادجير_بيلود_إنشاء_بيلود` | `honeybadger.payload.create_payload` | دالة |
| `هونيبادجير_بيلود_اقرأ_ساورك` | `honeybadger.payload.read_source` | دالة |
| `هونيبادجير_بيلود_خطأ_بيلود` | `honeybadger.payload.error_payload` | دالة |
| `هونيبادجير_بيلود_سيرفير_بيلود` | `honeybadger.payload.server_payload` | دالة |
| `هونيبادجير_فاك_كونيكتيون_سيند_نوتيك` | `honeybadger.fake_connection.send_notice` | دالة |
| `هونيبادجير_فاك_كونيكتيون_سيند_يفينتس` | `honeybadger.fake_connection.send_events` | دالة |
| `هونيبادجير_كور_هونيبادجير` | `honeybadger.core.Honeybadger` | دالة |
| `هونيبادجير_كور_هونيبادجير_استثناء_هوك` | `honeybadger.core.Honeybadger.exception_hook` | دالة |
| `هونيبادجير_كور_هونيبادجير_اوتو_ديسكوفير_بلوجينس` | `honeybadger.core.Honeybadger.auto_discover_plugins` | دالة |
| `هونيبادجير_كور_هونيبادجير_بداية_ريكويست` | `honeybadger.core.Honeybadger.begin_request` | دالة |
| `هونيبادجير_كور_هونيبادجير_ريسيت_كونتيكست` | `honeybadger.core.Honeybadger.reset_context` | دالة |
| `هونيبادجير_كور_هونيبادجير_ريسيت_يفينت_كونتيكست` | `honeybadger.core.Honeybadger.reset_event_context` | دالة |
| `هونيبادجير_كور_هونيبادجير_شوتدون` | `honeybadger.core.Honeybadger.shutdown` | دالة |
| `هونيبادجير_كور_هونيبادجير_ضبط_كونتيكست` | `honeybadger.core.Honeybadger.set_context` | دالة |
| `هونيبادجير_كور_هونيبادجير_ضبط_يفينت_كونتيكست` | `honeybadger.core.Honeybadger.set_event_context` | دالة |
| `هونيبادجير_كور_هونيبادجير_كونتيكست` | `honeybadger.core.Honeybadger.context` | دالة |
| `هونيبادجير_كور_هونيبادجير_كونفيجور` | `honeybadger.core.Honeybadger.configure` | دالة |
| `هونيبادجير_كور_هونيبادجير_نوتيفي` | `honeybadger.core.Honeybadger.notify` | دالة |
| `هونيبادجير_كور_هونيبادجير_وراب_يكسيبثوك` | `honeybadger.core.Honeybadger.wrap_excepthook` | دالة |
| `هونيبادجير_كور_هونيبادجير_يفينت` | `honeybadger.core.Honeybadger.event` | دالة |
| `هونيبادجير_كور_هونيبادجير_يفينت_كونتيكست` | `honeybadger.core.Honeybadger.event_context` | دالة |
| `هونيبادجير_كونتريب_اسجي_ASGI_هونيبادجير` | `honeybadger.contrib.asgi.ASGIHoneybadger` | دالة |
| `هونيبادجير_كونتريب_اسجي_ASGI_هونيبادجير_جينيرات_بيلود` | `honeybadger.contrib.asgi.ASGIHoneybadger.generate_payload` | دالة |
| `هونيبادجير_كونتريب_اسجي_ASGI_هونيبادجير_سوبورتس` | `honeybadger.contrib.asgi.ASGIHoneybadger.supports` | دالة |
| `هونيبادجير_كونتريب_اوس_لامبدا_AWS_لامبدا_بلوجين` | `honeybadger.contrib.aws_lambda.AWSLambdaPlugin` | دالة |
| `هونيبادجير_كونتريب_اوس_لامبدا_AWS_لامبدا_بلوجين_جينيرات_بيلود` | `honeybadger.contrib.aws_lambda.AWSLambdaPlugin.generate_payload` | دالة |
| `هونيبادجير_كونتريب_اوس_لامبدا_AWS_لامبدا_بلوجين_سوبورتس` | `honeybadger.contrib.aws_lambda.AWSLambdaPlugin.supports` | دالة |
| `هونيبادجير_كونتريب_اوس_لامبدا_AWS_لامبدا_بلوجين_ينيتياليز_ريكويست_هاندلير` | `honeybadger.contrib.aws_lambda.AWSLambdaPlugin.initialize_request_handler` | دالة |
| `هونيبادجير_كونتريب_اوس_لامبدا_امسح_يفينت` | `honeybadger.contrib.aws_lambda.clear_event` | دالة |
| `هونيبادجير_كونتريب_اوس_لامبدا_جلب_لامبدا_بوتستراب` | `honeybadger.contrib.aws_lambda.get_lambda_bootstrap` | دالة |
| `هونيبادجير_كونتريب_اوس_لامبدا_ريريس` | `honeybadger.contrib.aws_lambda.reraise` | دالة |
| `هونيبادجير_كونتريب_اوس_لامبدا_ضبط_يفينت` | `honeybadger.contrib.aws_lambda.set_event` | دالة |
| `هونيبادجير_كونتريب_اوس_لامبدا_كورينت_يفينت` | `honeybadger.contrib.aws_lambda.current_event` | دالة |
| `هونيبادجير_كونتريب_دب_DB_هونيبادجير` | `honeybadger.contrib.db.DBHoneybadger` | دالة |
| `هونيبادجير_كونتريب_دب_DB_هونيبادجير_دجانجو_يكسيكوت` | `honeybadger.contrib.db.DBHoneybadger.django_execute` | دالة |
| `هونيبادجير_كونتريب_دب_DB_هونيبادجير_يكسيكوت` | `honeybadger.contrib.db.DBHoneybadger.execute` | دالة |
| `هونيبادجير_كونتريب_دجانجو_امسح_ريكويست` | `honeybadger.contrib.django.clear_request` | دالة |
| `هونيبادجير_كونتريب_دجانجو_دجانجو_بلوجين` | `honeybadger.contrib.django.DjangoPlugin` | دالة |
| `هونيبادجير_كونتريب_دجانجو_دجانجو_بلوجين_جينيرات_بيلود` | `honeybadger.contrib.django.DjangoPlugin.generate_payload` | دالة |
| `هونيبادجير_كونتريب_دجانجو_دجانجو_بلوجين_سوبورتس` | `honeybadger.contrib.django.DjangoPlugin.supports` | دالة |
| `هونيبادجير_كونتريب_دجانجو_دجانجو_هونيبادجير_ميدليوار` | `honeybadger.contrib.django.DjangoHoneybadgerMiddleware` | دالة |
| `هونيبادجير_كونتريب_دجانجو_دجانجو_هونيبادجير_ميدليوار_بروسيس_استثناء` | `honeybadger.contrib.django.DjangoHoneybadgerMiddleware.process_exception` | دالة |
| `هونيبادجير_كونتريب_دجانجو_ضبط_ريكويست` | `honeybadger.contrib.django.set_request` | دالة |
| `هونيبادجير_كونتريب_دجانجو_كورينت_ريكويست` | `honeybadger.contrib.django.current_request` | دالة |
| `هونيبادجير_كونتريب_سيليري_سيليري_بلوجين` | `honeybadger.contrib.celery.CeleryPlugin` | دالة |
| `هونيبادجير_كونتريب_سيليري_سيليري_بلوجين_جينيرات_بيلود` | `honeybadger.contrib.celery.CeleryPlugin.generate_payload` | دالة |
| `هونيبادجير_كونتريب_سيليري_سيليري_بلوجين_سوبورتس` | `honeybadger.contrib.celery.CeleryPlugin.supports` | دالة |
| `هونيبادجير_كونتريب_سيليري_سيليري_هونيبادجير` | `honeybadger.contrib.celery.CeleryHoneybadger` | دالة |
| `هونيبادجير_كونتريب_سيليري_سيليري_هونيبادجير_تير_دوم` | `honeybadger.contrib.celery.CeleryHoneybadger.tearDowm` | دالة |
| `هونيبادجير_كونتريب_سيليري_سيليري_هونيبادجير_تير_دون` | `honeybadger.contrib.celery.CeleryHoneybadger.tearDown` | دالة |
| `هونيبادجير_كونتريب_سيليري_سيليري_هونيبادجير_ينيت_اب` | `honeybadger.contrib.celery.CeleryHoneybadger.init_app` | دالة |
| `هونيبادجير_كونتريب_فاستابي_هونيبادجير_راوت` | `honeybadger.contrib.fastapi.HoneybadgerRoute` | دالة |
| `هونيبادجير_كونتريب_فاستابي_هونيبادجير_راوت_جلب_راوت_هاندلير` | `honeybadger.contrib.fastapi.HoneybadgerRoute.get_route_handler` | دالة |
| `هونيبادجير_كونتريب_فلاسك_فلاسك_بلوجين` | `honeybadger.contrib.flask.FlaskPlugin` | دالة |
| `هونيبادجير_كونتريب_فلاسك_فلاسك_بلوجين_جينيرات_بيلود` | `honeybadger.contrib.flask.FlaskPlugin.generate_payload` | دالة |
| `هونيبادجير_كونتريب_فلاسك_فلاسك_بلوجين_سوبورتس` | `honeybadger.contrib.flask.FlaskPlugin.supports` | دالة |
| `هونيبادجير_كونتريب_فلاسك_فلاسك_هونيبادجير` | `honeybadger.contrib.flask.FlaskHoneybadger` | دالة |
| `هونيبادجير_كونتريب_فلاسك_فلاسك_هونيبادجير_ينيت_اب` | `honeybadger.contrib.flask.FlaskHoneybadger.init_app` | دالة |
| `هونيبادجير_كونتريب_لوجير_هونيبادجير_هاندلير` | `honeybadger.contrib.logger.HoneybadgerHandler` | دالة |
| `هونيبادجير_كونتريب_لوجير_هونيبادجير_هاندلير_يميت` | `honeybadger.contrib.logger.HoneybadgerHandler.emit` | دالة |
| `هونيبادجير_كونتريب_وبان_وبان_بلوجين` | `honeybadger.contrib.oban.ObanPlugin` | دالة |
| `هونيبادجير_كونتريب_وبان_وبان_بلوجين_جينيرات_بيلود` | `honeybadger.contrib.oban.ObanPlugin.generate_payload` | دالة |
| `هونيبادجير_كونتريب_وبان_وبان_بلوجين_سوبورتس` | `honeybadger.contrib.oban.ObanPlugin.supports` | دالة |
| `هونيبادجير_كونتريب_وبان_وبان_هونيبادجير` | `honeybadger.contrib.oban.ObanHoneybadger` | دالة |
| `هونيبادجير_كونتريب_وبان_وبان_هونيبادجير_تير_دون` | `honeybadger.contrib.oban.ObanHoneybadger.tearDown` | دالة |
| `هونيبادجير_كونتريب_وبان_وبان_هونيبادجير_ينيت` | `honeybadger.contrib.oban.ObanHoneybadger.init` | دالة |
| `هونيبادجير_كونتيكست_ستور_كونتيكست_ستور` | `honeybadger.context_store.ContextStore` | دالة |
| `هونيبادجير_كونتيكست_ستور_كونتيكست_ستور_امسح` | `honeybadger.context_store.ContextStore.clear` | دالة |
| `هونيبادجير_كونتيكست_ستور_كونتيكست_ستور_جلب` | `honeybadger.context_store.ContextStore.get` | دالة |
| `هونيبادجير_كونتيكست_ستور_كونتيكست_ستور_حدّث` | `honeybadger.context_store.ContextStore.update` | دالة |
| `هونيبادجير_كونتيكست_ستور_كونتيكست_ستور_وفيريد` | `honeybadger.context_store.ContextStore.override` | دالة |
| `هونيبادجير_كونيكتيون_سيند_نوتيك` | `honeybadger.connection.send_notice` | دالة |
| `هونيبادجير_كونيكتيون_سيند_يفينتس` | `honeybadger.connection.send_events` | دالة |
| `هونيبادجير_ميدليوار_دجانجو_هونيبادجير_ميدليوار` | `honeybadger.middleware.DjangoHoneybadgerMiddleware` | دالة |
| `هونيبادجير_نوتيك_نوتيك` | `honeybadger.notice.Notice` | دالة |
| `هونيبادجير_نوتيك_نوتيك_بيلود` | `honeybadger.notice.Notice.payload` | دالة |
| `هونيبادجير_نوتيك_نوتيك_يكسكلوديد_استثناء` | `honeybadger.notice.Notice.excluded_exception` | دالة |
| `هونيبادجير_وتيلس_جلب_دوراتيون` | `honeybadger.utils.get_duration` | دالة |
| `هونيبادجير_وتيلس_سانيتيز_ريكويست_يد` | `honeybadger.utils.sanitize_request_id` | دالة |
| `هونيبادجير_وتيلس_صفّي_قاموس` | `honeybadger.utils.filter_dict` | دالة |
| `هونيبادجير_وتيلس_صفّي_ينف_فارس` | `honeybadger.utils.filter_env_vars` | دالة |
| `هونيبادجير_وتيلس_مطابقات_أي_باتيرن` | `honeybadger.utils.matches_any_pattern` | دالة |
| `هونيبادجير_وتيلس_نص_ريبر_JSON_ينكودير` | `honeybadger.utils.StringReprJSONEncoder` | دالة |
| `هونيبادجير_وتيلس_نص_ريبر_JSON_ينكودير_افتراضي` | `honeybadger.utils.StringReprJSONEncoder.default` | دالة |
| `هونيبادجير_وتيلس_يكستراكت_هونيبادجير_إعداد` | `honeybadger.utils.extract_honeybadger_config` | دالة |
| `هونيبادجير_يفينتس_وركير_يفينتس_وركير` | `honeybadger.events_worker.EventsWorker` | دالة |
| `هونيبادجير_يفينتس_وركير_يفينتس_وركير_بوش` | `honeybadger.events_worker.EventsWorker.push` | دالة |
| `هونيبادجير_يفينتس_وركير_يفينتس_وركير_جلب_إحصاءات` | `honeybadger.events_worker.EventsWorker.get_stats` | دالة |
| `هونيبادجير_يفينتس_وركير_يفينتس_وركير_ريستارت` | `honeybadger.events_worker.EventsWorker.restart` | دالة |
| `هونيبادجير_يفينتس_وركير_يفينتس_وركير_شوتدون` | `honeybadger.events_worker.EventsWorker.shutdown` | دالة |
| `هونيبادجير_بيلود_MAX_CAUSE_DEPTH` | `honeybadger.payload.MAX_CAUSE_DEPTH` | ثابت |
| `هونيبادجير_كور_هونيبادجير_TS_فورمات` | `honeybadger.core.Honeybadger.TS_FORMAT` | ثابت |
| `هونيبادجير_كونتريب_اوس_لامبدا_ريكويست_LOCAL_KEY` | `honeybadger.contrib.aws_lambda.REQUEST_LOCAL_KEY` | ثابت |
| `هونيبادجير_كونتريب_دجانجو_ريكويست_LOCAL_KEY` | `honeybadger.contrib.django.REQUEST_LOCAL_KEY` | ثابت |
| `هونيبادجير_كونتريب_وبان_TYPE_تشيكينج` | `honeybadger.contrib.oban.TYPE_CHECKING` | ثابت |
| `هونيبادجير_وتيلس_بريفيكس` | `honeybadger.utils.PREFIX` | ثابت |

"""مولّد تلقائياً — مكتبة honeybadger لـ APL.

مكتبة honeybadger للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية honeybadger، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HONEYBADGER_FUNCS = {
    "هونيبادجير_أنواع_يفينتس_سيند_ستاتوس": "honeybadger.types.EventsSendStatus",
    "هونيبادجير_أنواع_يفينتس_سيند_نتيجة": "honeybadger.types.EventsSendResult",
    "هونيبادجير_إعداد_ASGI_إعداد": "honeybadger.config.ASGIConfig",
    "هونيبادجير_إعداد_DB_إعداد": "honeybadger.config.DBConfig",
    "هونيبادجير_إعداد_أساس_إعداد": "honeybadger.config.BaseConfig",
    "هونيبادجير_إعداد_أساس_إعداد_قبل_نوتيفي": "honeybadger.config.BaseConfig.before_notify",
    "هونيبادجير_إعداد_أساس_إعداد_قبل_يفينت": "honeybadger.config.BaseConfig.before_event",
    "هونيبادجير_إعداد_افتراضي_يكسكلوديد_كويريس": "honeybadger.config.default_excluded_queries",
    "هونيبادجير_إعداد_داتاكلاس_فروم_قاموس": "honeybadger.config.dataclass_from_dict",
    "هونيبادجير_إعداد_دجانجو_إعداد": "honeybadger.config.DjangoConfig",
    "هونيبادجير_إعداد_سيليري_إعداد": "honeybadger.config.CeleryConfig",
    "هونيبادجير_إعداد_صفّي_اند_وارن_ونكنون": "honeybadger.config.filter_and_warn_unknown",
    "هونيبادجير_إعداد_فلاسك_إعداد": "honeybadger.config.FlaskConfig",
    "هونيبادجير_إعداد_كونفيجوراتيون": "honeybadger.config.Configuration",
    "هونيبادجير_إعداد_كونفيجوراتيون_ضبط_12_عامل_إعداد": "honeybadger.config.Configuration.set_12factor_config",
    "هونيبادجير_إعداد_كونفيجوراتيون_ضبط_إعداد_فروم_قاموس": "honeybadger.config.Configuration.set_config_from_dict",
    "هونيبادجير_إعداد_كونفيجوراتيون_هل_ديف": "honeybadger.config.Configuration.is_dev",
    "هونيبادجير_إعداد_وبان_إعداد": "honeybadger.config.ObanConfig",
    "هونيبادجير_إعداد_ينسيغتس_إعداد": "honeybadger.config.InsightsConfig",
    "هونيبادجير_بروتوكولس_كونيكتيون": "honeybadger.protocols.Connection",
    "هونيبادجير_بروتوكولس_كونيكتيون_سيند_نوتيك": "honeybadger.protocols.Connection.send_notice",
    "هونيبادجير_بروتوكولس_كونيكتيون_سيند_يفينتس": "honeybadger.protocols.Connection.send_events",
    "هونيبادجير_بلوجينس_بلوجين": "honeybadger.plugins.Plugin",
    "هونيبادجير_بلوجينس_بلوجين_جينيرات_بيلود": "honeybadger.plugins.Plugin.generate_payload",
    "هونيبادجير_بلوجينس_بلوجين_سوبورتس": "honeybadger.plugins.Plugin.supports",
    "هونيبادجير_بلوجينس_بلوجين_ماناجير": "honeybadger.plugins.PluginManager",
    "هونيبادجير_بلوجينس_بلوجين_ماناجير_جينيرات_بيلود": "honeybadger.plugins.PluginManager.generate_payload",
    "هونيبادجير_بلوجينس_بلوجين_ماناجير_ريجيستير": "honeybadger.plugins.PluginManager.register",
    "هونيبادجير_بيلود_إحصاءات_بيلود": "honeybadger.payload.stats_payload",
    "هونيبادجير_بيلود_إنشاء_بيلود": "honeybadger.payload.create_payload",
    "هونيبادجير_بيلود_اقرأ_ساورك": "honeybadger.payload.read_source",
    "هونيبادجير_بيلود_خطأ_بيلود": "honeybadger.payload.error_payload",
    "هونيبادجير_بيلود_سيرفير_بيلود": "honeybadger.payload.server_payload",
    "هونيبادجير_فاك_كونيكتيون_سيند_نوتيك": "honeybadger.fake_connection.send_notice",
    "هونيبادجير_فاك_كونيكتيون_سيند_يفينتس": "honeybadger.fake_connection.send_events",
    "هونيبادجير_كور_هونيبادجير": "honeybadger.core.Honeybadger",
    "هونيبادجير_كور_هونيبادجير_استثناء_هوك": "honeybadger.core.Honeybadger.exception_hook",
    "هونيبادجير_كور_هونيبادجير_اوتو_ديسكوفير_بلوجينس": "honeybadger.core.Honeybadger.auto_discover_plugins",
    "هونيبادجير_كور_هونيبادجير_بداية_ريكويست": "honeybadger.core.Honeybadger.begin_request",
    "هونيبادجير_كور_هونيبادجير_ريسيت_كونتيكست": "honeybadger.core.Honeybadger.reset_context",
    "هونيبادجير_كور_هونيبادجير_ريسيت_يفينت_كونتيكست": "honeybadger.core.Honeybadger.reset_event_context",
    "هونيبادجير_كور_هونيبادجير_شوتدون": "honeybadger.core.Honeybadger.shutdown",
    "هونيبادجير_كور_هونيبادجير_ضبط_كونتيكست": "honeybadger.core.Honeybadger.set_context",
    "هونيبادجير_كور_هونيبادجير_ضبط_يفينت_كونتيكست": "honeybadger.core.Honeybadger.set_event_context",
    "هونيبادجير_كور_هونيبادجير_كونتيكست": "honeybadger.core.Honeybadger.context",
    "هونيبادجير_كور_هونيبادجير_كونفيجور": "honeybadger.core.Honeybadger.configure",
    "هونيبادجير_كور_هونيبادجير_نوتيفي": "honeybadger.core.Honeybadger.notify",
    "هونيبادجير_كور_هونيبادجير_وراب_يكسيبثوك": "honeybadger.core.Honeybadger.wrap_excepthook",
    "هونيبادجير_كور_هونيبادجير_يفينت": "honeybadger.core.Honeybadger.event",
    "هونيبادجير_كور_هونيبادجير_يفينت_كونتيكست": "honeybadger.core.Honeybadger.event_context",
    "هونيبادجير_كونتريب_اسجي_ASGI_هونيبادجير": "honeybadger.contrib.asgi.ASGIHoneybadger",
    "هونيبادجير_كونتريب_اسجي_ASGI_هونيبادجير_جينيرات_بيلود": "honeybadger.contrib.asgi.ASGIHoneybadger.generate_payload",
    "هونيبادجير_كونتريب_اسجي_ASGI_هونيبادجير_سوبورتس": "honeybadger.contrib.asgi.ASGIHoneybadger.supports",
    "هونيبادجير_كونتريب_اوس_لامبدا_AWS_لامبدا_بلوجين": "honeybadger.contrib.aws_lambda.AWSLambdaPlugin",
    "هونيبادجير_كونتريب_اوس_لامبدا_AWS_لامبدا_بلوجين_جينيرات_بيلود": "honeybadger.contrib.aws_lambda.AWSLambdaPlugin.generate_payload",
    "هونيبادجير_كونتريب_اوس_لامبدا_AWS_لامبدا_بلوجين_سوبورتس": "honeybadger.contrib.aws_lambda.AWSLambdaPlugin.supports",
    "هونيبادجير_كونتريب_اوس_لامبدا_AWS_لامبدا_بلوجين_ينيتياليز_ريكويست_هاندلير": "honeybadger.contrib.aws_lambda.AWSLambdaPlugin.initialize_request_handler",
    "هونيبادجير_كونتريب_اوس_لامبدا_امسح_يفينت": "honeybadger.contrib.aws_lambda.clear_event",
    "هونيبادجير_كونتريب_اوس_لامبدا_جلب_لامبدا_بوتستراب": "honeybadger.contrib.aws_lambda.get_lambda_bootstrap",
    "هونيبادجير_كونتريب_اوس_لامبدا_ريريس": "honeybadger.contrib.aws_lambda.reraise",
    "هونيبادجير_كونتريب_اوس_لامبدا_ضبط_يفينت": "honeybadger.contrib.aws_lambda.set_event",
    "هونيبادجير_كونتريب_اوس_لامبدا_كورينت_يفينت": "honeybadger.contrib.aws_lambda.current_event",
    "هونيبادجير_كونتريب_دب_DB_هونيبادجير": "honeybadger.contrib.db.DBHoneybadger",
    "هونيبادجير_كونتريب_دب_DB_هونيبادجير_دجانجو_يكسيكوت": "honeybadger.contrib.db.DBHoneybadger.django_execute",
    "هونيبادجير_كونتريب_دب_DB_هونيبادجير_يكسيكوت": "honeybadger.contrib.db.DBHoneybadger.execute",
    "هونيبادجير_كونتريب_دجانجو_امسح_ريكويست": "honeybadger.contrib.django.clear_request",
    "هونيبادجير_كونتريب_دجانجو_دجانجو_بلوجين": "honeybadger.contrib.django.DjangoPlugin",
    "هونيبادجير_كونتريب_دجانجو_دجانجو_بلوجين_جينيرات_بيلود": "honeybadger.contrib.django.DjangoPlugin.generate_payload",
    "هونيبادجير_كونتريب_دجانجو_دجانجو_بلوجين_سوبورتس": "honeybadger.contrib.django.DjangoPlugin.supports",
    "هونيبادجير_كونتريب_دجانجو_دجانجو_هونيبادجير_ميدليوار": "honeybadger.contrib.django.DjangoHoneybadgerMiddleware",
    "هونيبادجير_كونتريب_دجانجو_دجانجو_هونيبادجير_ميدليوار_بروسيس_استثناء": "honeybadger.contrib.django.DjangoHoneybadgerMiddleware.process_exception",
    "هونيبادجير_كونتريب_دجانجو_ضبط_ريكويست": "honeybadger.contrib.django.set_request",
    "هونيبادجير_كونتريب_دجانجو_كورينت_ريكويست": "honeybadger.contrib.django.current_request",
    "هونيبادجير_كونتريب_سيليري_سيليري_بلوجين": "honeybadger.contrib.celery.CeleryPlugin",
    "هونيبادجير_كونتريب_سيليري_سيليري_بلوجين_جينيرات_بيلود": "honeybadger.contrib.celery.CeleryPlugin.generate_payload",
    "هونيبادجير_كونتريب_سيليري_سيليري_بلوجين_سوبورتس": "honeybadger.contrib.celery.CeleryPlugin.supports",
    "هونيبادجير_كونتريب_سيليري_سيليري_هونيبادجير": "honeybadger.contrib.celery.CeleryHoneybadger",
    "هونيبادجير_كونتريب_سيليري_سيليري_هونيبادجير_تير_دوم": "honeybadger.contrib.celery.CeleryHoneybadger.tearDowm",
    "هونيبادجير_كونتريب_سيليري_سيليري_هونيبادجير_تير_دون": "honeybadger.contrib.celery.CeleryHoneybadger.tearDown",
    "هونيبادجير_كونتريب_سيليري_سيليري_هونيبادجير_ينيت_اب": "honeybadger.contrib.celery.CeleryHoneybadger.init_app",
    "هونيبادجير_كونتريب_فاستابي_هونيبادجير_راوت": "honeybadger.contrib.fastapi.HoneybadgerRoute",
    "هونيبادجير_كونتريب_فاستابي_هونيبادجير_راوت_جلب_راوت_هاندلير": "honeybadger.contrib.fastapi.HoneybadgerRoute.get_route_handler",
    "هونيبادجير_كونتريب_فلاسك_فلاسك_بلوجين": "honeybadger.contrib.flask.FlaskPlugin",
    "هونيبادجير_كونتريب_فلاسك_فلاسك_بلوجين_جينيرات_بيلود": "honeybadger.contrib.flask.FlaskPlugin.generate_payload",
    "هونيبادجير_كونتريب_فلاسك_فلاسك_بلوجين_سوبورتس": "honeybadger.contrib.flask.FlaskPlugin.supports",
    "هونيبادجير_كونتريب_فلاسك_فلاسك_هونيبادجير": "honeybadger.contrib.flask.FlaskHoneybadger",
    "هونيبادجير_كونتريب_فلاسك_فلاسك_هونيبادجير_ينيت_اب": "honeybadger.contrib.flask.FlaskHoneybadger.init_app",
    "هونيبادجير_كونتريب_لوجير_هونيبادجير_هاندلير": "honeybadger.contrib.logger.HoneybadgerHandler",
    "هونيبادجير_كونتريب_لوجير_هونيبادجير_هاندلير_يميت": "honeybadger.contrib.logger.HoneybadgerHandler.emit",
    "هونيبادجير_كونتريب_وبان_وبان_بلوجين": "honeybadger.contrib.oban.ObanPlugin",
    "هونيبادجير_كونتريب_وبان_وبان_بلوجين_جينيرات_بيلود": "honeybadger.contrib.oban.ObanPlugin.generate_payload",
    "هونيبادجير_كونتريب_وبان_وبان_بلوجين_سوبورتس": "honeybadger.contrib.oban.ObanPlugin.supports",
    "هونيبادجير_كونتريب_وبان_وبان_هونيبادجير": "honeybadger.contrib.oban.ObanHoneybadger",
    "هونيبادجير_كونتريب_وبان_وبان_هونيبادجير_تير_دون": "honeybadger.contrib.oban.ObanHoneybadger.tearDown",
    "هونيبادجير_كونتريب_وبان_وبان_هونيبادجير_ينيت": "honeybadger.contrib.oban.ObanHoneybadger.init",
    "هونيبادجير_كونتيكست_ستور_كونتيكست_ستور": "honeybadger.context_store.ContextStore",
    "هونيبادجير_كونتيكست_ستور_كونتيكست_ستور_امسح": "honeybadger.context_store.ContextStore.clear",
    "هونيبادجير_كونتيكست_ستور_كونتيكست_ستور_جلب": "honeybadger.context_store.ContextStore.get",
    "هونيبادجير_كونتيكست_ستور_كونتيكست_ستور_حدّث": "honeybadger.context_store.ContextStore.update",
    "هونيبادجير_كونتيكست_ستور_كونتيكست_ستور_وفيريد": "honeybadger.context_store.ContextStore.override",
    "هونيبادجير_كونيكتيون_سيند_نوتيك": "honeybadger.connection.send_notice",
    "هونيبادجير_كونيكتيون_سيند_يفينتس": "honeybadger.connection.send_events",
    "هونيبادجير_ميدليوار_دجانجو_هونيبادجير_ميدليوار": "honeybadger.middleware.DjangoHoneybadgerMiddleware",
    "هونيبادجير_نوتيك_نوتيك": "honeybadger.notice.Notice",
    "هونيبادجير_نوتيك_نوتيك_بيلود": "honeybadger.notice.Notice.payload",
    "هونيبادجير_نوتيك_نوتيك_يكسكلوديد_استثناء": "honeybadger.notice.Notice.excluded_exception",
    "هونيبادجير_وتيلس_جلب_دوراتيون": "honeybadger.utils.get_duration",
    "هونيبادجير_وتيلس_سانيتيز_ريكويست_يد": "honeybadger.utils.sanitize_request_id",
    "هونيبادجير_وتيلس_صفّي_قاموس": "honeybadger.utils.filter_dict",
    "هونيبادجير_وتيلس_صفّي_ينف_فارس": "honeybadger.utils.filter_env_vars",
    "هونيبادجير_وتيلس_مطابقات_أي_باتيرن": "honeybadger.utils.matches_any_pattern",
    "هونيبادجير_وتيلس_نص_ريبر_JSON_ينكودير": "honeybadger.utils.StringReprJSONEncoder",
    "هونيبادجير_وتيلس_نص_ريبر_JSON_ينكودير_افتراضي": "honeybadger.utils.StringReprJSONEncoder.default",
    "هونيبادجير_وتيلس_يكستراكت_هونيبادجير_إعداد": "honeybadger.utils.extract_honeybadger_config",
    "هونيبادجير_يفينتس_وركير_يفينتس_وركير": "honeybadger.events_worker.EventsWorker",
    "هونيبادجير_يفينتس_وركير_يفينتس_وركير_بوش": "honeybadger.events_worker.EventsWorker.push",
    "هونيبادجير_يفينتس_وركير_يفينتس_وركير_جلب_إحصاءات": "honeybadger.events_worker.EventsWorker.get_stats",
    "هونيبادجير_يفينتس_وركير_يفينتس_وركير_ريستارت": "honeybadger.events_worker.EventsWorker.restart",
    "هونيبادجير_يفينتس_وركير_يفينتس_وركير_شوتدون": "honeybadger.events_worker.EventsWorker.shutdown",
}

HONEYBADGER_CONSTS = {
    "هونيبادجير_بيلود_MAX_CAUSE_DEPTH": "honeybadger.payload.MAX_CAUSE_DEPTH",
    "هونيبادجير_كور_هونيبادجير_TS_فورمات": "honeybadger.core.Honeybadger.TS_FORMAT",
    "هونيبادجير_كونتريب_اوس_لامبدا_ريكويست_LOCAL_KEY": "honeybadger.contrib.aws_lambda.REQUEST_LOCAL_KEY",
    "هونيبادجير_كونتريب_دجانجو_ريكويست_LOCAL_KEY": "honeybadger.contrib.django.REQUEST_LOCAL_KEY",
    "هونيبادجير_كونتريب_وبان_TYPE_تشيكينج": "honeybadger.contrib.oban.TYPE_CHECKING",
    "هونيبادجير_وتيلس_بريفيكس": "honeybadger.utils.PREFIX",
}

IMPORT_MODULES = ['honeybadger', 'honeybadger.config', 'honeybadger.connection', 'honeybadger.context_store', 'honeybadger.contrib.asgi', 'honeybadger.contrib.aws_lambda', 'honeybadger.contrib.celery', 'honeybadger.contrib.db', 'honeybadger.contrib.django', 'honeybadger.contrib.fastapi', 'honeybadger.contrib.flask', 'honeybadger.contrib.logger', 'honeybadger.contrib.oban', 'honeybadger.core', 'honeybadger.events_worker', 'honeybadger.fake_connection', 'honeybadger.middleware', 'honeybadger.notice', 'honeybadger.payload', 'honeybadger.plugins', 'honeybadger.protocols', 'honeybadger.types', 'honeybadger.utils']
IMPORT_CHECK = r"(?<![\w.])(?:honeybadger)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HONEYBADGER_HELP = [
    "# honeybadger - مكتبة honeybadger للغة APL",
]

_HONEYBADGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _honeybadger_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HONEYBADGER_CONSTS:
        return HONEYBADGER_CONSTS[word]
    if word in HONEYBADGER_FUNCS:
        return HONEYBADGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HONEYBADGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HONEYBADGER_TOKEN.sub(_honeybadger_replace, text)

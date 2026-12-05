"""مولّد تلقائياً — مكتبة fhaviary لـ APL.

مكتبة aviary للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aviary، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FHAVIARY_FUNCS = {
    "افياري_تولس_أساس_باراميتيرس": "aviary.tools.base.Parameters",
    "افياري_تولس_أساس_تول": "aviary.tools.base.Tool",
    "افياري_تولس_أساس_تول_استدعاء": "aviary.tools.base.ToolCall",
    "افياري_تولس_أساس_تول_استدعاء_جينيرات_يد": "aviary.tools.base.ToolCall.generate_id",
    "افياري_تولس_أساس_تول_استدعاء_فروم_اسم": "aviary.tools.base.ToolCall.from_name",
    "افياري_تولس_أساس_تول_استدعاء_فروم_تول": "aviary.tools.base.ToolCall.from_tool",
    "افياري_تولس_أساس_تول_استدعاء_فونكتيون": "aviary.tools.base.ToolCallFunction",
    "افياري_تولس_أساس_تول_استدعاء_فونكتيون_ديسيرياليز_ارجس": "aviary.tools.base.ToolCallFunction.deserialize_args",
    "افياري_تولس_أساس_تول_استدعاء_فونكتيون_سيرياليز_ارجومينتس": "aviary.tools.base.ToolCallFunction.serialize_arguments",
    "افياري_تولس_أساس_تول_ريسبونس_ميساج": "aviary.tools.base.ToolResponseMessage",
    "افياري_تولس_أساس_تول_ريسبونس_ميساج_فروم_استدعاء": "aviary.tools.base.ToolResponseMessage.from_call",
    "افياري_تولس_أساس_تول_ريسبونس_ميساج_فروم_ريكويست": "aviary.tools.base.ToolResponseMessage.from_request",
    "افياري_تولس_أساس_تول_ريكويست_ميساج": "aviary.tools.base.ToolRequestMessage",
    "افياري_تولس_أساس_تول_فروم_فونكتيون": "aviary.tools.base.Tool.from_function",
    "افياري_تولس_أساس_فونكتيون_معلومات": "aviary.tools.base.FunctionInfo",
    "افياري_تولس_أساس_فونكتيون_معلومات_جلب_بروبيرتيس": "aviary.tools.base.FunctionInfo.get_properties",
    "افياري_تولس_أساس_فونكتيون_معلومات_ديسكريب_جسون": "aviary.tools.base.FunctionInfo.describe_json",
    "افياري_تولس_أساس_فونكتيون_معلومات_ديسكريب_كسمل": "aviary.tools.base.FunctionInfo.describe_xml",
    "افياري_تولس_أساس_فونكتيون_معلومات_ديسكريب_نص": "aviary.tools.base.FunctionInfo.describe_str",
    "افياري_تولس_أساس_فونكتيون_معلومات_ريسولف_ستشيما": "aviary.tools.base.FunctionInfo.resolve_schema",
    "افياري_تولس_أساس_قاموس_سيرياليز_استثناء_لاشيء": "aviary.tools.base.dict_serialize_exclude_none",
    "افياري_تولس_أساس_يغلف_دوك_فقط": "aviary.tools.base.wraps_doc_only",
    "افياري_تولس_ارجريف_ارجريف_حسب_اسم": "aviary.tools.argref.argref_by_name",
    "افياري_تولس_ارجريف_ارجريف_غلاف": "aviary.tools.argref.argref_wrapper",
    "افياري_تولس_ارجريف_ماك_بريتي_يد": "aviary.tools.argref.make_pretty_id",
    "افياري_تولس_سيرفير_ماك_تول_سيرفير": "aviary.tools.server.make_tool_server",
    "افياري_تولس_وتيلس_تول_سيليكتور": "aviary.tools.utils.ToolSelector",
    "افياري_تولس_وتيلس_تول_سيليكتور_ليدجير": "aviary.tools.utils.ToolSelectorLedger",
    "افياري_داتاسيت_سيرفير_بدء_ريكويست": "aviary.dataset_server.StartRequest",
    "افياري_داتاسيت_سيرفير_بدء_ريكويست_ماك_ينف": "aviary.dataset_server.StartRequest.make_env",
    "افياري_داتاسيت_سيرفير_تاسك_داتاسيت_سيرفير": "aviary.dataset_server.TaskDatasetServer",
    "افياري_داتاسيت_سيرفير_تاسك_داتاسيت_سيرفير_أغلق": "aviary.dataset_server.TaskDatasetServer.close",
    "افياري_داتاسيت_سيرفير_تاسك_داتاسيت_سيرفير_استارت": "aviary.dataset_server.TaskDatasetServer.astart",
    "افياري_داتاسيت_سيرفير_تاسك_داتاسيت_سيرفير_بدء": "aviary.dataset_server.TaskDatasetServer.start",
    "افياري_داتاسيت_سيرفير_ستيب_ريكويست": "aviary.dataset_server.StepRequest",
    "افياري_داتاسيت_سيرفير_فلوش_ريكويست": "aviary.dataset_server.FlushRequest",
    "افياري_داتاسيت_سيرفير_هاندل_يكسك_اس_هتب_يكسك": "aviary.dataset_server.handle_exc_as_http_exc",
    "افياري_داتاسيت_سيرفير_ينف_ريكويست": "aviary.dataset_server.EnvRequest",
    "افياري_ريندير_رينديرير": "aviary.render.Renderer",
    "افياري_ريندير_رينديرير_ألحق": "aviary.render.Renderer.append",
    "افياري_ريندير_رينديرير_بويلد": "aviary.render.Renderer.build",
    "افياري_ريندير_رينديرير_تشيك_بريفيكس_هل_الفانوم": "aviary.render.Renderer.check_prefix_is_alphanum",
    "افياري_فونكتيونال_ديناميك_حالة": "aviary.functional.DynamicState",
    "افياري_فونكتيونال_فونكتيونال_ينفيرونمينت": "aviary.functional.FunctionalEnvironment",
    "افياري_فونكتيونال_فونكتيونال_ينفيرونمينت_ريسيت": "aviary.functional.FunctionalEnvironment.reset",
    "افياري_فونكتيونال_فونكتيونال_ينفيرونمينت_ستيب": "aviary.functional.FunctionalEnvironment.step",
    "افياري_فونكتيونال_فونكتيونال_ينفيرونمينت_يكسبورت_فرام": "aviary.functional.FunctionalEnvironment.export_frame",
    "افياري_فونكتيونال_فينف": "aviary.functional.fenv",
    "افياري_فونكتيونال_فينف_بدء": "aviary.functional.fenv.start",
    "افياري_فونكتيونال_ينفيرونمينت_بويلدير": "aviary.functional.EnvironmentBuilder",
    "افياري_فونكتيونال_ينفيرونمينت_بويلدير_تول": "aviary.functional.EnvironmentBuilder.tool",
    "افياري_ميساج_اربط": "aviary.message.join",
    "افياري_ميساج_مالفورميد_ميساج_خطأ": "aviary.message.MalformedMessageError",
    "افياري_ميساج_مالفورميد_ميساج_خطأ_كومون_ريتريابل_يرورس_سجل_صفّي": "aviary.message.MalformedMessageError.common_retryable_errors_log_filter",
    "افياري_ميساج_ميساج": "aviary.message.Message",
    "افياري_ميساج_ميساج_ألحق_نص": "aviary.message.Message.append_text",
    "افياري_ميساج_ميساج_إنشاء_ميساج": "aviary.message.Message.create_message",
    "افياري_ميساج_ميساج_بريبيند_نص": "aviary.message.Message.prepend_text",
    "افياري_ميساج_ميساج_تشيك_رول": "aviary.message.Message.check_role",
    "افياري_ميساج_ميساج_سيرياليز_كونتينت": "aviary.message.Message.serialize_content",
    "افياري_ميساج_ينف_حالة_ميساج": "aviary.message.EnvStateMessage",
    "افياري_وتيلس_بارتيال_فورمات": "aviary.utils.partial_format",
    "افياري_وتيلس_ريدير_وريتير_قفل": "aviary.utils.ReaderWriterLock",
    "افياري_وتيلس_ريدير_وريتير_قفل_اقرأ_قفل": "aviary.utils.ReaderWriterLock.read_lock",
    "افياري_وتيلس_ريدير_وريتير_قفل_اكتب_قفل": "aviary.utils.ReaderWriterLock.write_lock",
    "افياري_وتيلس_شغّل_برومبت": "aviary.utils.run_prompt",
    "افياري_وتيلس_شوفل": "aviary.utils.shuffle",
    "افياري_وتيلس_عشوائي_انوتاتيون": "aviary.utils.RandomAnnotation",
    "افياري_وتيلس_فاليدات_أساس_64_يماج": "aviary.utils.validate_base64_image",
    "افياري_وتيلس_فورمات_يكسك": "aviary.utils.format_exc",
    "افياري_وتيلس_مولتيبل_تشويك_كويستيون": "aviary.utils.MultipleChoiceQuestion",
    "افياري_وتيلس_مولتيبل_تشويك_كويستيون_أضف_انسويرس_اند_شوفل": "aviary.utils.MultipleChoiceQuestion.add_answers_and_shuffle",
    "افياري_وتيلس_مولتيبل_تشويك_كويستيون_جراد": "aviary.utils.MultipleChoiceQuestion.grade",
    "افياري_وتيلس_مولتيبل_تشويك_كويستيون_قسّم_خيارات": "aviary.utils.MultipleChoiceQuestion.split_options",
    "افياري_وتيلس_مولتيبل_تشويك_يفالواتيون": "aviary.utils.MultipleChoiceEvaluation",
    "افياري_وتيلس_مولتيبل_تشويك_يفالواتيون_فروم_انسوير": "aviary.utils.MultipleChoiceEvaluation.from_answer",
    "افياري_وتيلس_مولتيبل_تشويك_يفالواتيون_كالكولات_اكوراسي_بريسيسيون": "aviary.utils.MultipleChoiceEvaluation.calculate_accuracy_precision",
    "افياري_وتيلس_هل_كوراوتين_كالابل": "aviary.utils.is_coroutine_callable",
    "افياري_وتيلس_يفال_انسوير": "aviary.utils.eval_answer",
    "افياري_وتيلس_يفال_انسوير_نمط": "aviary.utils.EvalAnswerMode",
    "افياري_وتيلس_يفال_انسوير_نمط_جلب_افتراضي_إعداد": "aviary.utils.EvalAnswerMode.get_default_config",
    "افياري_وتيلس_يكستراكت_انسوير": "aviary.utils.extract_answer",
    "افياري_وتيلس_ينكود_يماج_إلى_أساس_64": "aviary.utils.encode_image_to_base64",
    "افياري_ينف_تاسك_إعداد": "aviary.env.TaskConfig",
    "افياري_ينف_تاسك_إعداد_ماك_داتاسيت": "aviary.env.TaskConfig.make_dataset",
    "افياري_ينف_تاسك_داتاسيت": "aviary.env.TaskDataset",
    "افياري_ينف_تاسك_داتاسيت_تكرار_باتشيس": "aviary.env.TaskDataset.iter_batches",
    "افياري_ينف_تاسك_داتاسيت_جلب_جديد_ينف": "aviary.env.TaskDataset.get_new_env",
    "افياري_ينف_تاسك_داتاسيت_جلب_جديد_ينف_حسب_ارجس": "aviary.env.TaskDataset.get_new_env_by_args",
    "افياري_ينف_تاسك_داتاسيت_جلب_جديد_ينف_حسب_يدكس": "aviary.env.TaskDataset.get_new_env_by_idx",
    "افياري_ينف_تاسك_داتاسيت_فروم_اسم": "aviary.env.TaskDataset.from_name",
    "افياري_ينف_دومي_تاسك_داتاسيت": "aviary.env.DummyTaskDataset",
    "افياري_ينف_دومي_تاسك_داتاسيت_جلب_جديد_ينف": "aviary.env.DummyTaskDataset.get_new_env",
    "افياري_ينف_دومي_ينف": "aviary.env.DummyEnv",
    "افياري_ينف_دومي_ينف_جلب_يد": "aviary.env.DummyEnv.get_id",
    "افياري_ينف_دومي_ينف_حالة": "aviary.env.DummyEnvState",
    "افياري_ينف_دومي_ينف_ريسيت": "aviary.env.DummyEnv.reset",
    "افياري_ينف_دومي_ينف_ستيب": "aviary.env.DummyEnv.step",
    "افياري_ينف_دومي_ينف_فروم_تاسك": "aviary.env.DummyEnv.from_task",
    "افياري_ينف_دومي_ينف_يكسبورت_فرام": "aviary.env.DummyEnv.export_frame",
    "افياري_ينف_فرام": "aviary.env.Frame",
    "افياري_ينف_فرام_ماك_ديبكوبي": "aviary.env.Frame.make_deepcopy",
    "افياري_ينف_كلينت_تاسك_داتاسيت_كلينت": "aviary.env_client.TaskDatasetClient",
    "افياري_ينف_كلينت_تاسك_داتاسيت_كلينت_جلب_جديد_ينف": "aviary.env_client.TaskDatasetClient.get_new_env",
    "افياري_ينف_كلينت_تاسك_داتاسيت_كلينت_جلب_جديد_ينف_حسب_يدكس": "aviary.env_client.TaskDatasetClient.get_new_env_by_idx",
    "افياري_ينف_كلينت_تاسك_ينف_كلينت_حالة": "aviary.env_client.TaskEnvClientState",
    "افياري_ينف_كلينت_تاسك_ينفيرونمينت_كلينت": "aviary.env_client.TaskEnvironmentClient",
    "افياري_ينف_كلينت_تاسك_ينفيرونمينت_كلينت_أغلق": "aviary.env_client.TaskEnvironmentClient.close",
    "افياري_ينف_كلينت_تاسك_ينفيرونمينت_كلينت_ريسيت": "aviary.env_client.TaskEnvironmentClient.reset",
    "افياري_ينف_كلينت_ينفيرونمينت_كلينت": "aviary.env_client.EnvironmentClient",
    "افياري_ينف_كلينت_ينفيرونمينت_كلينت_ريسيت": "aviary.env_client.EnvironmentClient.reset",
    "افياري_ينف_كلينت_ينفيرونمينت_كلينت_ستيب": "aviary.env_client.EnvironmentClient.step",
    "افياري_ينف_ميب_انتظار_فور": "aviary.env.maybe_wait_for",
    "افياري_ينف_ينفس_تاسك_داتاسيت": "aviary.env.EnvsTaskDataset",
    "افياري_ينف_ينفس_تاسك_داتاسيت_جلب_جديد_ينف_حسب_يدكس": "aviary.env.EnvsTaskDataset.get_new_env_by_idx",
    "افياري_ينف_ينفيرونمينت": "aviary.env.Environment",
    "افياري_ينف_ينفيرونمينت_أغلق": "aviary.env.Environment.close",
    "افياري_ينف_ينفيرونمينت_افيلابل": "aviary.env.Environment.available",
    "افياري_ينف_ينفيرونمينت_جلب_يد": "aviary.env.Environment.get_id",
    "افياري_ينف_ينفيرونمينت_ريسيت": "aviary.env.Environment.reset",
    "افياري_ينف_ينفيرونمينت_ستيب": "aviary.env.Environment.step",
    "افياري_ينف_ينفيرونمينت_صفّي_ينفاليد_تول_كالس": "aviary.env.Environment.filter_invalid_tool_calls",
    "افياري_ينف_ينفيرونمينت_فروم_اسم": "aviary.env.Environment.from_name",
    "افياري_ينف_ينفيرونمينت_فروم_تاسك": "aviary.env.Environment.from_task",
    "افياري_ينف_ينفيرونمينت_يكسبورت_فرام": "aviary.env.Environment.export_frame",
    "افياري_ينف_ينفيرونمينت_يكسيك_تول_كالس": "aviary.env.Environment.exec_tool_calls",
}

FHAVIARY_CONSTS = {
    "افياري_تولس_أساس_ينفاليد_TOOL_NAME": "aviary.tools.base.INVALID_TOOL_NAME",
    "افياري_تولس_ارجريف_LIST_ارجريف_NOTE": "aviary.tools.argref.LIST_ARGREF_NOTE",
    "افياري_تولس_ارجريف_افتراضي_ارجريف_NOTE": "aviary.tools.argref.DEFAULT_ARGREF_NOTE",
    "افياري_تولس_وتيلس_TYPE_تشيكينج": "aviary.tools.utils.TYPE_CHECKING",
    "افياري_تولس_وتيلس_تول_سيليكتور_TOOL_تشويك_ريكويريد": "aviary.tools.utils.ToolSelector.TOOL_CHOICE_REQUIRED",
    "افياري_تولس_ينفاليد_TOOL_NAME": "aviary.tools.INVALID_TOOL_NAME",
    "افياري_داتاسيت_سيرفير_BIND_ALL_HOST": "aviary.dataset_server.BIND_ALL_HOST",
    "افياري_داتاسيت_سيرفير_افتراضي_سيرفير_PORT": "aviary.dataset_server.DEFAULT_SERVER_PORT",
    "افياري_كور_ENV_STATE_INFO_KEY": "aviary.core.ENV_STATE_INFO_KEY",
    "افياري_كور_افتراضي_EVAL_MODEL_NAME": "aviary.core.DEFAULT_EVAL_MODEL_NAME",
    "افياري_كور_ينفاليد_TOOL_NAME": "aviary.core.INVALID_TOOL_NAME",
    "افياري_ميساج_EMPTY_كونتينت_BASE_MSG": "aviary.message.EMPTY_CONTENT_BASE_MSG",
    "افياري_ميساج_ENV_STATE_INFO_KEY": "aviary.message.ENV_STATE_INFO_KEY",
    "افياري_ميساج_TYPE_تشيكينج": "aviary.message.TYPE_CHECKING",
    "افياري_ميساج_ميساج_افتراضي_ROLE": "aviary.message.Message.DEFAULT_ROLE",
    "افياري_وتيلس_TYPE_تشيكينج": "aviary.utils.TYPE_CHECKING",
    "افياري_وتيلس_افتراضي_EVAL_MODEL_NAME": "aviary.utils.DEFAULT_EVAL_MODEL_NAME",
    "افياري_وتيلس_مولتيبل_تشويك_كويستيون_MC_كويستيون_برومبت_تيمبلات": "aviary.utils.MultipleChoiceQuestion.MC_QUESTION_PROMPT_TEMPLATE",
    "افياري_وتيلس_مولتيبل_تشويك_كويستيون_SEED_USING_كويستيون": "aviary.utils.MultipleChoiceQuestion.SEED_USING_QUESTION",
    "افياري_وتيلس_مولتيبل_تشويك_كويستيون_افتراضي_ونسور_خيار": "aviary.utils.MultipleChoiceQuestion.DEFAULT_UNSURE_OPTION",
    "افياري_وتيلس_مولتيبل_تشويك_كويستيون_كويستيون_برومبت_تيمبلات": "aviary.utils.MultipleChoiceQuestion.QUESTION_PROMPT_TEMPLATE",
    "افياري_وتيلس_مولتيبل_تشويك_يفالواتيون_كوريكت": "aviary.utils.MultipleChoiceEvaluation.CORRECT",
    "افياري_وتيلس_مولتيبل_تشويك_يفالواتيون_ونسور": "aviary.utils.MultipleChoiceEvaluation.UNSURE",
    "افياري_وتيلس_مولتيبل_تشويك_يفالواتيون_ينكوريكت": "aviary.utils.MultipleChoiceEvaluation.INCORRECT",
    "افياري_وتيلس_يفال_انسوير_نمط_EXACT": "aviary.utils.EvalAnswerMode.EXACT",
    "افياري_وتيلس_يفال_انسوير_نمط_LLM": "aviary.utils.EvalAnswerMode.LLM",
    "افياري_وتيلس_يفال_انسوير_نمط_LLM_SCORE": "aviary.utils.EvalAnswerMode.LLM_SCORE",
    "افياري_وتيلس_يفال_انسوير_نمط_يحتوي": "aviary.utils.EvalAnswerMode.CONTAINS",
    "افياري_ينف_كلينت_فيليد_RESET_ميساج": "aviary.env_client.FAILED_RESET_MESSAGE",
    "افياري_ينف_ينفيرونمينت_TOOL_CALL_EXC_LOG_TB_نونديبوج": "aviary.env.Environment.TOOL_CALL_EXC_LOG_TB_NONDEBUG",
}

IMPORT_MODULES = ['aviary', 'aviary.core', 'aviary.dataset_server', 'aviary.env', 'aviary.env_client', 'aviary.functional', 'aviary.message', 'aviary.render', 'aviary.tools', 'aviary.tools.argref', 'aviary.tools.base', 'aviary.tools.server', 'aviary.tools.utils', 'aviary.utils']
IMPORT_CHECK = r"(?<![\w.])(?:aviary)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FHAVIARY_HELP = [
    "# fhaviary - مكتبة aviary للغة APL",
]

_FHAVIARY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fhaviary_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FHAVIARY_CONSTS:
        return FHAVIARY_CONSTS[word]
    if word in FHAVIARY_FUNCS:
        return FHAVIARY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FHAVIARY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FHAVIARY_TOKEN.sub(_fhaviary_replace, text)

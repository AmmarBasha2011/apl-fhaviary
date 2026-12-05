# مكتبة fhaviary للغة APL

مكتبة aviary للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aviary`.

## التثبيت

```
عمار مكتبة تحميل fhaviary
```

أو من داخل مشروعك:

```apl
استورد aviary
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aviary`، فلازم تكون متسطبة:

```
pip install fhaviary
```

## الكلمات اللي بتضيفها

**156 عنصراً عربياً** (الدوال: 126، الثوابت: 30).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `افياري_تولس_أساس_باراميتيرس` | `aviary.tools.base.Parameters` | دالة |
| `افياري_تولس_أساس_تول` | `aviary.tools.base.Tool` | دالة |
| `افياري_تولس_أساس_تول_استدعاء` | `aviary.tools.base.ToolCall` | دالة |
| `افياري_تولس_أساس_تول_استدعاء_جينيرات_يد` | `aviary.tools.base.ToolCall.generate_id` | دالة |
| `افياري_تولس_أساس_تول_استدعاء_فروم_اسم` | `aviary.tools.base.ToolCall.from_name` | دالة |
| `افياري_تولس_أساس_تول_استدعاء_فروم_تول` | `aviary.tools.base.ToolCall.from_tool` | دالة |
| `افياري_تولس_أساس_تول_استدعاء_فونكتيون` | `aviary.tools.base.ToolCallFunction` | دالة |
| `افياري_تولس_أساس_تول_استدعاء_فونكتيون_ديسيرياليز_ارجس` | `aviary.tools.base.ToolCallFunction.deserialize_args` | دالة |
| `افياري_تولس_أساس_تول_استدعاء_فونكتيون_سيرياليز_ارجومينتس` | `aviary.tools.base.ToolCallFunction.serialize_arguments` | دالة |
| `افياري_تولس_أساس_تول_ريسبونس_ميساج` | `aviary.tools.base.ToolResponseMessage` | دالة |
| `افياري_تولس_أساس_تول_ريسبونس_ميساج_فروم_استدعاء` | `aviary.tools.base.ToolResponseMessage.from_call` | دالة |
| `افياري_تولس_أساس_تول_ريسبونس_ميساج_فروم_ريكويست` | `aviary.tools.base.ToolResponseMessage.from_request` | دالة |
| `افياري_تولس_أساس_تول_ريكويست_ميساج` | `aviary.tools.base.ToolRequestMessage` | دالة |
| `افياري_تولس_أساس_تول_فروم_فونكتيون` | `aviary.tools.base.Tool.from_function` | دالة |
| `افياري_تولس_أساس_فونكتيون_معلومات` | `aviary.tools.base.FunctionInfo` | دالة |
| `افياري_تولس_أساس_فونكتيون_معلومات_جلب_بروبيرتيس` | `aviary.tools.base.FunctionInfo.get_properties` | دالة |
| `افياري_تولس_أساس_فونكتيون_معلومات_ديسكريب_جسون` | `aviary.tools.base.FunctionInfo.describe_json` | دالة |
| `افياري_تولس_أساس_فونكتيون_معلومات_ديسكريب_كسمل` | `aviary.tools.base.FunctionInfo.describe_xml` | دالة |
| `افياري_تولس_أساس_فونكتيون_معلومات_ديسكريب_نص` | `aviary.tools.base.FunctionInfo.describe_str` | دالة |
| `افياري_تولس_أساس_فونكتيون_معلومات_ريسولف_ستشيما` | `aviary.tools.base.FunctionInfo.resolve_schema` | دالة |
| `افياري_تولس_أساس_قاموس_سيرياليز_استثناء_لاشيء` | `aviary.tools.base.dict_serialize_exclude_none` | دالة |
| `افياري_تولس_أساس_يغلف_دوك_فقط` | `aviary.tools.base.wraps_doc_only` | دالة |
| `افياري_تولس_ارجريف_ارجريف_حسب_اسم` | `aviary.tools.argref.argref_by_name` | دالة |
| `افياري_تولس_ارجريف_ارجريف_غلاف` | `aviary.tools.argref.argref_wrapper` | دالة |
| `افياري_تولس_ارجريف_ماك_بريتي_يد` | `aviary.tools.argref.make_pretty_id` | دالة |
| `افياري_تولس_سيرفير_ماك_تول_سيرفير` | `aviary.tools.server.make_tool_server` | دالة |
| `افياري_تولس_وتيلس_تول_سيليكتور` | `aviary.tools.utils.ToolSelector` | دالة |
| `افياري_تولس_وتيلس_تول_سيليكتور_ليدجير` | `aviary.tools.utils.ToolSelectorLedger` | دالة |
| `افياري_داتاسيت_سيرفير_بدء_ريكويست` | `aviary.dataset_server.StartRequest` | دالة |
| `افياري_داتاسيت_سيرفير_بدء_ريكويست_ماك_ينف` | `aviary.dataset_server.StartRequest.make_env` | دالة |
| `افياري_داتاسيت_سيرفير_تاسك_داتاسيت_سيرفير` | `aviary.dataset_server.TaskDatasetServer` | دالة |
| `افياري_داتاسيت_سيرفير_تاسك_داتاسيت_سيرفير_أغلق` | `aviary.dataset_server.TaskDatasetServer.close` | دالة |
| `افياري_داتاسيت_سيرفير_تاسك_داتاسيت_سيرفير_استارت` | `aviary.dataset_server.TaskDatasetServer.astart` | دالة |
| `افياري_داتاسيت_سيرفير_تاسك_داتاسيت_سيرفير_بدء` | `aviary.dataset_server.TaskDatasetServer.start` | دالة |
| `افياري_داتاسيت_سيرفير_ستيب_ريكويست` | `aviary.dataset_server.StepRequest` | دالة |
| `افياري_داتاسيت_سيرفير_فلوش_ريكويست` | `aviary.dataset_server.FlushRequest` | دالة |
| `افياري_داتاسيت_سيرفير_هاندل_يكسك_اس_هتب_يكسك` | `aviary.dataset_server.handle_exc_as_http_exc` | دالة |
| `افياري_داتاسيت_سيرفير_ينف_ريكويست` | `aviary.dataset_server.EnvRequest` | دالة |
| `افياري_ريندير_رينديرير` | `aviary.render.Renderer` | دالة |
| `افياري_ريندير_رينديرير_ألحق` | `aviary.render.Renderer.append` | دالة |
| `افياري_ريندير_رينديرير_بويلد` | `aviary.render.Renderer.build` | دالة |
| `افياري_ريندير_رينديرير_تشيك_بريفيكس_هل_الفانوم` | `aviary.render.Renderer.check_prefix_is_alphanum` | دالة |
| `افياري_فونكتيونال_ديناميك_حالة` | `aviary.functional.DynamicState` | دالة |
| `افياري_فونكتيونال_فونكتيونال_ينفيرونمينت` | `aviary.functional.FunctionalEnvironment` | دالة |
| `افياري_فونكتيونال_فونكتيونال_ينفيرونمينت_ريسيت` | `aviary.functional.FunctionalEnvironment.reset` | دالة |
| `افياري_فونكتيونال_فونكتيونال_ينفيرونمينت_ستيب` | `aviary.functional.FunctionalEnvironment.step` | دالة |
| `افياري_فونكتيونال_فونكتيونال_ينفيرونمينت_يكسبورت_فرام` | `aviary.functional.FunctionalEnvironment.export_frame` | دالة |
| `افياري_فونكتيونال_فينف` | `aviary.functional.fenv` | دالة |
| `افياري_فونكتيونال_فينف_بدء` | `aviary.functional.fenv.start` | دالة |
| `افياري_فونكتيونال_ينفيرونمينت_بويلدير` | `aviary.functional.EnvironmentBuilder` | دالة |
| `افياري_فونكتيونال_ينفيرونمينت_بويلدير_تول` | `aviary.functional.EnvironmentBuilder.tool` | دالة |
| `افياري_ميساج_اربط` | `aviary.message.join` | دالة |
| `افياري_ميساج_مالفورميد_ميساج_خطأ` | `aviary.message.MalformedMessageError` | دالة |
| `افياري_ميساج_مالفورميد_ميساج_خطأ_كومون_ريتريابل_يرورس_سجل_صفّي` | `aviary.message.MalformedMessageError.common_retryable_errors_log_filter` | دالة |
| `افياري_ميساج_ميساج` | `aviary.message.Message` | دالة |
| `افياري_ميساج_ميساج_ألحق_نص` | `aviary.message.Message.append_text` | دالة |
| `افياري_ميساج_ميساج_إنشاء_ميساج` | `aviary.message.Message.create_message` | دالة |
| `افياري_ميساج_ميساج_بريبيند_نص` | `aviary.message.Message.prepend_text` | دالة |
| `افياري_ميساج_ميساج_تشيك_رول` | `aviary.message.Message.check_role` | دالة |
| `افياري_ميساج_ميساج_سيرياليز_كونتينت` | `aviary.message.Message.serialize_content` | دالة |
| `افياري_ميساج_ينف_حالة_ميساج` | `aviary.message.EnvStateMessage` | دالة |
| `افياري_وتيلس_بارتيال_فورمات` | `aviary.utils.partial_format` | دالة |
| `افياري_وتيلس_ريدير_وريتير_قفل` | `aviary.utils.ReaderWriterLock` | دالة |
| `افياري_وتيلس_ريدير_وريتير_قفل_اقرأ_قفل` | `aviary.utils.ReaderWriterLock.read_lock` | دالة |
| `افياري_وتيلس_ريدير_وريتير_قفل_اكتب_قفل` | `aviary.utils.ReaderWriterLock.write_lock` | دالة |
| `افياري_وتيلس_شغّل_برومبت` | `aviary.utils.run_prompt` | دالة |
| `افياري_وتيلس_شوفل` | `aviary.utils.shuffle` | دالة |
| `افياري_وتيلس_عشوائي_انوتاتيون` | `aviary.utils.RandomAnnotation` | دالة |
| `افياري_وتيلس_فاليدات_أساس_64_يماج` | `aviary.utils.validate_base64_image` | دالة |
| `افياري_وتيلس_فورمات_يكسك` | `aviary.utils.format_exc` | دالة |
| `افياري_وتيلس_مولتيبل_تشويك_كويستيون` | `aviary.utils.MultipleChoiceQuestion` | دالة |
| `افياري_وتيلس_مولتيبل_تشويك_كويستيون_أضف_انسويرس_اند_شوفل` | `aviary.utils.MultipleChoiceQuestion.add_answers_and_shuffle` | دالة |
| `افياري_وتيلس_مولتيبل_تشويك_كويستيون_جراد` | `aviary.utils.MultipleChoiceQuestion.grade` | دالة |
| `افياري_وتيلس_مولتيبل_تشويك_كويستيون_قسّم_خيارات` | `aviary.utils.MultipleChoiceQuestion.split_options` | دالة |
| `افياري_وتيلس_مولتيبل_تشويك_يفالواتيون` | `aviary.utils.MultipleChoiceEvaluation` | دالة |
| `افياري_وتيلس_مولتيبل_تشويك_يفالواتيون_فروم_انسوير` | `aviary.utils.MultipleChoiceEvaluation.from_answer` | دالة |
| `افياري_وتيلس_مولتيبل_تشويك_يفالواتيون_كالكولات_اكوراسي_بريسيسيون` | `aviary.utils.MultipleChoiceEvaluation.calculate_accuracy_precision` | دالة |
| `افياري_وتيلس_هل_كوراوتين_كالابل` | `aviary.utils.is_coroutine_callable` | دالة |
| `افياري_وتيلس_يفال_انسوير` | `aviary.utils.eval_answer` | دالة |
| `افياري_وتيلس_يفال_انسوير_نمط` | `aviary.utils.EvalAnswerMode` | دالة |
| `افياري_وتيلس_يفال_انسوير_نمط_جلب_افتراضي_إعداد` | `aviary.utils.EvalAnswerMode.get_default_config` | دالة |
| `افياري_وتيلس_يكستراكت_انسوير` | `aviary.utils.extract_answer` | دالة |
| `افياري_وتيلس_ينكود_يماج_إلى_أساس_64` | `aviary.utils.encode_image_to_base64` | دالة |
| `افياري_ينف_تاسك_إعداد` | `aviary.env.TaskConfig` | دالة |
| `افياري_ينف_تاسك_إعداد_ماك_داتاسيت` | `aviary.env.TaskConfig.make_dataset` | دالة |
| `افياري_ينف_تاسك_داتاسيت` | `aviary.env.TaskDataset` | دالة |
| `افياري_ينف_تاسك_داتاسيت_تكرار_باتشيس` | `aviary.env.TaskDataset.iter_batches` | دالة |
| `افياري_ينف_تاسك_داتاسيت_جلب_جديد_ينف` | `aviary.env.TaskDataset.get_new_env` | دالة |
| `افياري_ينف_تاسك_داتاسيت_جلب_جديد_ينف_حسب_ارجس` | `aviary.env.TaskDataset.get_new_env_by_args` | دالة |
| `افياري_ينف_تاسك_داتاسيت_جلب_جديد_ينف_حسب_يدكس` | `aviary.env.TaskDataset.get_new_env_by_idx` | دالة |
| `افياري_ينف_تاسك_داتاسيت_فروم_اسم` | `aviary.env.TaskDataset.from_name` | دالة |
| `افياري_ينف_دومي_تاسك_داتاسيت` | `aviary.env.DummyTaskDataset` | دالة |
| `افياري_ينف_دومي_تاسك_داتاسيت_جلب_جديد_ينف` | `aviary.env.DummyTaskDataset.get_new_env` | دالة |
| `افياري_ينف_دومي_ينف` | `aviary.env.DummyEnv` | دالة |
| `افياري_ينف_دومي_ينف_جلب_يد` | `aviary.env.DummyEnv.get_id` | دالة |
| `افياري_ينف_دومي_ينف_حالة` | `aviary.env.DummyEnvState` | دالة |
| `افياري_ينف_دومي_ينف_ريسيت` | `aviary.env.DummyEnv.reset` | دالة |
| `افياري_ينف_دومي_ينف_ستيب` | `aviary.env.DummyEnv.step` | دالة |
| `افياري_ينف_دومي_ينف_فروم_تاسك` | `aviary.env.DummyEnv.from_task` | دالة |
| `افياري_ينف_دومي_ينف_يكسبورت_فرام` | `aviary.env.DummyEnv.export_frame` | دالة |
| `افياري_ينف_فرام` | `aviary.env.Frame` | دالة |
| `افياري_ينف_فرام_ماك_ديبكوبي` | `aviary.env.Frame.make_deepcopy` | دالة |
| `افياري_ينف_كلينت_تاسك_داتاسيت_كلينت` | `aviary.env_client.TaskDatasetClient` | دالة |
| `افياري_ينف_كلينت_تاسك_داتاسيت_كلينت_جلب_جديد_ينف` | `aviary.env_client.TaskDatasetClient.get_new_env` | دالة |
| `افياري_ينف_كلينت_تاسك_داتاسيت_كلينت_جلب_جديد_ينف_حسب_يدكس` | `aviary.env_client.TaskDatasetClient.get_new_env_by_idx` | دالة |
| `افياري_ينف_كلينت_تاسك_ينف_كلينت_حالة` | `aviary.env_client.TaskEnvClientState` | دالة |
| `افياري_ينف_كلينت_تاسك_ينفيرونمينت_كلينت` | `aviary.env_client.TaskEnvironmentClient` | دالة |
| `افياري_ينف_كلينت_تاسك_ينفيرونمينت_كلينت_أغلق` | `aviary.env_client.TaskEnvironmentClient.close` | دالة |
| `افياري_ينف_كلينت_تاسك_ينفيرونمينت_كلينت_ريسيت` | `aviary.env_client.TaskEnvironmentClient.reset` | دالة |
| `افياري_ينف_كلينت_ينفيرونمينت_كلينت` | `aviary.env_client.EnvironmentClient` | دالة |
| `افياري_ينف_كلينت_ينفيرونمينت_كلينت_ريسيت` | `aviary.env_client.EnvironmentClient.reset` | دالة |
| `افياري_ينف_كلينت_ينفيرونمينت_كلينت_ستيب` | `aviary.env_client.EnvironmentClient.step` | دالة |
| `افياري_ينف_ميب_انتظار_فور` | `aviary.env.maybe_wait_for` | دالة |
| `افياري_ينف_ينفس_تاسك_داتاسيت` | `aviary.env.EnvsTaskDataset` | دالة |
| `افياري_ينف_ينفس_تاسك_داتاسيت_جلب_جديد_ينف_حسب_يدكس` | `aviary.env.EnvsTaskDataset.get_new_env_by_idx` | دالة |
| `افياري_ينف_ينفيرونمينت` | `aviary.env.Environment` | دالة |
| `افياري_ينف_ينفيرونمينت_أغلق` | `aviary.env.Environment.close` | دالة |
| `افياري_ينف_ينفيرونمينت_افيلابل` | `aviary.env.Environment.available` | دالة |
| `افياري_ينف_ينفيرونمينت_جلب_يد` | `aviary.env.Environment.get_id` | دالة |
| `افياري_ينف_ينفيرونمينت_ريسيت` | `aviary.env.Environment.reset` | دالة |
| `افياري_ينف_ينفيرونمينت_ستيب` | `aviary.env.Environment.step` | دالة |
| `افياري_ينف_ينفيرونمينت_صفّي_ينفاليد_تول_كالس` | `aviary.env.Environment.filter_invalid_tool_calls` | دالة |
| `افياري_ينف_ينفيرونمينت_فروم_اسم` | `aviary.env.Environment.from_name` | دالة |
| `افياري_ينف_ينفيرونمينت_فروم_تاسك` | `aviary.env.Environment.from_task` | دالة |
| `افياري_ينف_ينفيرونمينت_يكسبورت_فرام` | `aviary.env.Environment.export_frame` | دالة |
| `افياري_ينف_ينفيرونمينت_يكسيك_تول_كالس` | `aviary.env.Environment.exec_tool_calls` | دالة |
| `افياري_تولس_أساس_ينفاليد_TOOL_NAME` | `aviary.tools.base.INVALID_TOOL_NAME` | ثابت |
| `افياري_تولس_ارجريف_LIST_ارجريف_NOTE` | `aviary.tools.argref.LIST_ARGREF_NOTE` | ثابت |
| `افياري_تولس_ارجريف_افتراضي_ارجريف_NOTE` | `aviary.tools.argref.DEFAULT_ARGREF_NOTE` | ثابت |
| `افياري_تولس_وتيلس_TYPE_تشيكينج` | `aviary.tools.utils.TYPE_CHECKING` | ثابت |
| `افياري_تولس_وتيلس_تول_سيليكتور_TOOL_تشويك_ريكويريد` | `aviary.tools.utils.ToolSelector.TOOL_CHOICE_REQUIRED` | ثابت |
| `افياري_تولس_ينفاليد_TOOL_NAME` | `aviary.tools.INVALID_TOOL_NAME` | ثابت |
| `افياري_داتاسيت_سيرفير_BIND_ALL_HOST` | `aviary.dataset_server.BIND_ALL_HOST` | ثابت |
| `افياري_داتاسيت_سيرفير_افتراضي_سيرفير_PORT` | `aviary.dataset_server.DEFAULT_SERVER_PORT` | ثابت |
| `افياري_كور_ENV_STATE_INFO_KEY` | `aviary.core.ENV_STATE_INFO_KEY` | ثابت |
| `افياري_كور_افتراضي_EVAL_MODEL_NAME` | `aviary.core.DEFAULT_EVAL_MODEL_NAME` | ثابت |
| `افياري_كور_ينفاليد_TOOL_NAME` | `aviary.core.INVALID_TOOL_NAME` | ثابت |
| `افياري_ميساج_EMPTY_كونتينت_BASE_MSG` | `aviary.message.EMPTY_CONTENT_BASE_MSG` | ثابت |
| `افياري_ميساج_ENV_STATE_INFO_KEY` | `aviary.message.ENV_STATE_INFO_KEY` | ثابت |
| `افياري_ميساج_TYPE_تشيكينج` | `aviary.message.TYPE_CHECKING` | ثابت |
| `افياري_ميساج_ميساج_افتراضي_ROLE` | `aviary.message.Message.DEFAULT_ROLE` | ثابت |
| `افياري_وتيلس_TYPE_تشيكينج` | `aviary.utils.TYPE_CHECKING` | ثابت |
| `افياري_وتيلس_افتراضي_EVAL_MODEL_NAME` | `aviary.utils.DEFAULT_EVAL_MODEL_NAME` | ثابت |
| `افياري_وتيلس_مولتيبل_تشويك_كويستيون_MC_كويستيون_برومبت_تيمبلات` | `aviary.utils.MultipleChoiceQuestion.MC_QUESTION_PROMPT_TEMPLATE` | ثابت |
| `افياري_وتيلس_مولتيبل_تشويك_كويستيون_SEED_USING_كويستيون` | `aviary.utils.MultipleChoiceQuestion.SEED_USING_QUESTION` | ثابت |
| `افياري_وتيلس_مولتيبل_تشويك_كويستيون_افتراضي_ونسور_خيار` | `aviary.utils.MultipleChoiceQuestion.DEFAULT_UNSURE_OPTION` | ثابت |
| `افياري_وتيلس_مولتيبل_تشويك_كويستيون_كويستيون_برومبت_تيمبلات` | `aviary.utils.MultipleChoiceQuestion.QUESTION_PROMPT_TEMPLATE` | ثابت |
| `افياري_وتيلس_مولتيبل_تشويك_يفالواتيون_كوريكت` | `aviary.utils.MultipleChoiceEvaluation.CORRECT` | ثابت |
| `افياري_وتيلس_مولتيبل_تشويك_يفالواتيون_ونسور` | `aviary.utils.MultipleChoiceEvaluation.UNSURE` | ثابت |
| `افياري_وتيلس_مولتيبل_تشويك_يفالواتيون_ينكوريكت` | `aviary.utils.MultipleChoiceEvaluation.INCORRECT` | ثابت |
| `افياري_وتيلس_يفال_انسوير_نمط_EXACT` | `aviary.utils.EvalAnswerMode.EXACT` | ثابت |
| `افياري_وتيلس_يفال_انسوير_نمط_LLM` | `aviary.utils.EvalAnswerMode.LLM` | ثابت |
| `افياري_وتيلس_يفال_انسوير_نمط_LLM_SCORE` | `aviary.utils.EvalAnswerMode.LLM_SCORE` | ثابت |
| `افياري_وتيلس_يفال_انسوير_نمط_يحتوي` | `aviary.utils.EvalAnswerMode.CONTAINS` | ثابت |
| `افياري_ينف_كلينت_فيليد_RESET_ميساج` | `aviary.env_client.FAILED_RESET_MESSAGE` | ثابت |
| `افياري_ينف_ينفيرونمينت_TOOL_CALL_EXC_LOG_TB_نونديبوج` | `aviary.env.Environment.TOOL_CALL_EXC_LOG_TB_NONDEBUG` | ثابت |

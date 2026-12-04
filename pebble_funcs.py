"""مولّد تلقائياً — مكتبة pebble لـ APL.

مكتبة pebble للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pebble، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PEBBLE_FUNCS = {
    "بيبل_بول_أساس_بول_أساس_بول": "pebble.pool.base_pool.BasePool",
    "بيبل_بول_أساس_بول_أساس_بول_أغلق": "pebble.pool.base_pool.BasePool.close",
    "بيبل_بول_أساس_بول_أساس_بول_إيقاف": "pebble.pool.base_pool.BasePool.stop",
    "بيبل_بول_أساس_بول_أساس_بول_اربط": "pebble.pool.base_pool.BasePool.join",
    "بيبل_بول_أساس_بول_بروسيس_طبّق_فوتور": "pebble.pool.base_pool.ProcessMapFuture",
    "بيبل_بول_أساس_بول_بروسيس_طبّق_فوتور_كانسيل": "pebble.pool.base_pool.ProcessMapFuture.cancel",
    "بيبل_بول_أساس_بول_بول_ستاتوس": "pebble.pool.base_pool.PoolStatus",
    "بيبل_بول_أساس_بول_بول_كونتيكست": "pebble.pool.base_pool.PoolContext",
    "بيبل_بول_أساس_بول_تاسك": "pebble.pool.base_pool.Task",
    "بيبل_بول_أساس_بول_تاسك_بيلود": "pebble.pool.base_pool.TaskPayload",
    "بيبل_بول_أساس_بول_تاسك_ضبط_رونينج_ور_نوتيفي_كانسيل": "pebble.pool.base_pool.Task.set_running_or_notify_cancel",
    "بيبل_بول_أساس_بول_تكرار_تشونكس": "pebble.pool.base_pool.iter_chunks",
    "بيبل_بول_أساس_بول_شغّل_ينيتياليزير": "pebble.pool.base_pool.run_initializer",
    "بيبل_بول_أساس_بول_طبّق_ريسولتس": "pebble.pool.base_pool.MapResults",
    "بيبل_بول_أساس_بول_طبّق_ريسولتس_2": "pebble.pool.base_pool.map_results",
    "بيبل_بول_أساس_بول_طبّق_ريسولتس_التالي": "pebble.pool.base_pool.MapResults.next",
    "بيبل_بول_أساس_بول_طبّق_فوتور": "pebble.pool.base_pool.MapFuture",
    "بيبل_بول_أساس_بول_طبّق_فوتور_كانسيل": "pebble.pool.base_pool.MapFuture.cancel",
    "بيبل_بول_أساس_بول_مقطع_نتيجة": "pebble.pool.base_pool.chunk_result",
    "بيبل_بول_أساس_بول_وركير": "pebble.pool.base_pool.Worker",
    "بيبل_بول_بروسيس_اكنوليدجيمينت": "pebble.pool.process.Acknowledgement",
    "بيبل_بول_بروسيس_بروسيس_بول": "pebble.pool.process.ProcessPool",
    "بيبل_بول_بروسيس_بروسيس_بول_ستشيدول": "pebble.pool.process.ProcessPool.schedule",
    "بيبل_بول_بروسيس_بروسيس_بول_سوبميت": "pebble.pool.process.ProcessPool.submit",
    "بيبل_بول_بروسيس_بروسيس_بول_طبّق": "pebble.pool.process.ProcessPool.map",
    "بيبل_بول_بروسيس_بروسيس_تاسكس": "pebble.pool.process.process_tasks",
    "بيبل_بول_بروسيس_بروسيس_مقطع": "pebble.pool.process.process_chunk",
    "بيبل_بول_بروسيس_بول_ماناجير": "pebble.pool.process.PoolManager",
    "بيبل_بول_بروسيس_بول_ماناجير_إيقاف": "pebble.pool.process.PoolManager.stop",
    "بيبل_بول_بروسيس_بول_ماناجير_بدء": "pebble.pool.process.PoolManager.start",
    "بيبل_بول_بروسيس_بول_ماناجير_بروسيس_التالي_ميساج": "pebble.pool.process.PoolManager.process_next_message",
    "بيبل_بول_بروسيس_بول_ماناجير_جد_منتهي_تاسك": "pebble.pool.process.PoolManager.find_expired_task",
    "بيبل_بول_بروسيس_بول_ماناجير_حدّث_تاسكس": "pebble.pool.process.PoolManager.update_tasks",
    "بيبل_بول_بروسيس_بول_ماناجير_حدّث_ستاتوس": "pebble.pool.process.PoolManager.update_status",
    "بيبل_بول_بروسيس_بول_ماناجير_حدّث_وركيرس": "pebble.pool.process.PoolManager.update_workers",
    "بيبل_بول_بروسيس_بول_ماناجير_ستشيدول": "pebble.pool.process.PoolManager.schedule",
    "بيبل_بول_بروسيس_بول_ماناجير_لوب": "pebble.pool.process.pool_manager_loop",
    "بيبل_بول_بروسيس_بول_ماناجير_هاندل_بروكين_بول": "pebble.pool.process.PoolManager.handle_broken_pool",
    "بيبل_بول_بروسيس_بول_ماناجير_هاندل_وركير_يكسبيراتيون": "pebble.pool.process.PoolManager.handle_worker_expiration",
    "بيبل_بول_بروسيس_تاسك_بروبليم": "pebble.pool.process.TaskProblem",
    "بيبل_بول_بروسيس_تاسك_ترانساكتيون": "pebble.pool.process.task_transaction",
    "بيبل_بول_بروسيس_تاسك_ستشيدولير_لوب": "pebble.pool.process.task_scheduler_loop",
    "بيبل_بول_بروسيس_تاسك_ماناجير": "pebble.pool.process.TaskManager",
    "بيبل_بول_بروسيس_تاسك_ماناجير_تاسك_بدء": "pebble.pool.process.TaskManager.task_start",
    "بيبل_بول_بروسيس_تاسك_ماناجير_تاسك_بروبليم": "pebble.pool.process.TaskManager.task_problem",
    "بيبل_بول_بروسيس_تاسك_ماناجير_تاسك_دون": "pebble.pool.process.TaskManager.task_done",
    "بيبل_بول_بروسيس_تاسك_ماناجير_تاسكس_ابورت": "pebble.pool.process.TaskManager.tasks_abort",
    "بيبل_بول_بروسيس_تاسك_ماناجير_ريجيستير": "pebble.pool.process.TaskManager.register",
    "بيبل_بول_بروسيس_تاسك_ماناجير_كانسيليد_تاسكس": "pebble.pool.process.TaskManager.cancelled_tasks",
    "بيبل_بول_بروسيس_تاسك_ماناجير_مهلة": "pebble.pool.process.TaskManager.timeout",
    "بيبل_بول_بروسيس_تاسك_ماناجير_مهلة_تاسكس": "pebble.pool.process.TaskManager.timeout_tasks",
    "بيبل_بول_بروسيس_تاسك_نتيجة": "pebble.pool.process.TaskResult",
    "بيبل_بول_بروسيس_تاسك_وركير_لوكوب": "pebble.pool.process.task_worker_lookup",
    "بيبل_بول_بروسيس_ديكتيوناري_قيم": "pebble.pool.process.dictionary_values",
    "بيبل_بول_بروسيس_ديكتيوناري_مفاتيح": "pebble.pool.process.dictionary_keys",
    "بيبل_بول_بروسيس_سيند_نتيجة": "pebble.pool.process.send_result",
    "بيبل_بول_بروسيس_فيتش_تاسك": "pebble.pool.process.fetch_task",
    "بيبل_بول_بروسيس_ميساج_ماناجير_لوب": "pebble.pool.process.message_manager_loop",
    "بيبل_بول_بروسيس_نو_ميساج": "pebble.pool.process.NoMessage",
    "بيبل_بول_بروسيس_وركير_بروسيس": "pebble.pool.process.worker_process",
    "بيبل_بول_بروسيس_وركير_تاسك": "pebble.pool.process.WorkerTask",
    "بيبل_بول_بروسيس_وركير_جلب_التالي_تاسك": "pebble.pool.process.worker_get_next_task",
    "بيبل_بول_بروسيس_وركير_ماناجير": "pebble.pool.process.WorkerManager",
    "بيبل_بول_بروسيس_وركير_ماناجير_أغلق_تشانيلس": "pebble.pool.process.WorkerManager.close_channels",
    "بيبل_بول_بروسيس_وركير_ماناجير_إنشاء_تشانيلس": "pebble.pool.process.WorkerManager.create_channels",
    "بيبل_بول_بروسيس_وركير_ماناجير_إنشاء_وركيرس": "pebble.pool.process.WorkerManager.create_workers",
    "بيبل_بول_بروسيس_وركير_ماناجير_جديد_وركير": "pebble.pool.process.WorkerManager.new_worker",
    "بيبل_بول_بروسيس_وركير_ماناجير_ديسباتش": "pebble.pool.process.WorkerManager.dispatch",
    "بيبل_بول_بروسيس_وركير_ماناجير_ريسيف": "pebble.pool.process.WorkerManager.receive",
    "بيبل_بول_بروسيس_وركير_ماناجير_فورك_إيقاف_وركيرس": "pebble.pool.process.WorkerManager.force_stop_workers",
    "بيبل_بول_بروسيس_وركير_ماناجير_ميب_إيقاف_وركير": "pebble.pool.process.WorkerManager.maybe_stop_worker",
    "بيبل_بول_بروسيس_وركير_ماناجير_ينسبيكت_وركيرس": "pebble.pool.process.WorkerManager.inspect_workers",
    "بيبل_بول_بروسيس_ينتيربريتير_شوتدون": "pebble.pool.process.interpreter_shutdown",
    "بيبل_بول_تشانيل_تشانيل": "pebble.pool.channel.Channel",
    "بيبل_بول_تشانيل_تشانيل_أغلق": "pebble.pool.channel.Channel.close",
    "بيبل_بول_تشانيل_تشانيل_خطأ": "pebble.pool.channel.ChannelError",
    "بيبل_بول_تشانيل_تشانيل_ريكف": "pebble.pool.channel.Channel.recv",
    "بيبل_بول_تشانيل_تشانيل_سيند": "pebble.pool.channel.Channel.send",
    "بيبل_بول_تشانيل_تشانيل_موتيكس": "pebble.pool.channel.ChannelMutex",
    "بيبل_بول_تشانيل_تشانيل_موتيكس_ونلينك": "pebble.pool.channel.ChannelMutex.unlink",
    "بيبل_بول_تشانيل_تشانيلس": "pebble.pool.channel.channels",
    "بيبل_بول_تشانيل_وركير_تشانيل": "pebble.pool.channel.WorkerChannel",
    "بيبل_بول_تشانيل_وركير_تشانيل_أغلق": "pebble.pool.channel.WorkerChannel.close",
    "بيبل_بول_تشانيل_وركير_تشانيل_قفل": "pebble.pool.channel.WorkerChannel.lock",
    "بيبل_بول_تشانيل_وركير_تشانيل_ينيتياليز": "pebble.pool.channel.WorkerChannel.initialize",
    "بيبل_بول_ثريد_بروسيس_مقطع": "pebble.pool.thread.process_chunk",
    "بيبل_بول_ثريد_بول_ماناجير": "pebble.pool.thread.PoolManager",
    "بيبل_بول_ثريد_بول_ماناجير_إنشاء_وركيرس": "pebble.pool.thread.PoolManager.create_workers",
    "بيبل_بول_ثريد_بول_ماناجير_إيقاف": "pebble.pool.thread.PoolManager.stop",
    "بيبل_بول_ثريد_بول_ماناجير_اربط_وركير": "pebble.pool.thread.PoolManager.join_worker",
    "بيبل_بول_ثريد_بول_ماناجير_بدء": "pebble.pool.thread.PoolManager.start",
    "بيبل_بول_ثريد_بول_ماناجير_حدّث_ستاتوس": "pebble.pool.thread.PoolManager.update_status",
    "بيبل_بول_ثريد_بول_ماناجير_لوب": "pebble.pool.thread.pool_manager_loop",
    "بيبل_بول_ثريد_بول_ماناجير_ينسبيكت_وركيرس": "pebble.pool.thread.PoolManager.inspect_workers",
    "بيبل_بول_ثريد_ثريد_بول": "pebble.pool.thread.ThreadPool",
    "بيبل_بول_ثريد_ثريد_بول_ستشيدول": "pebble.pool.thread.ThreadPool.schedule",
    "بيبل_بول_ثريد_ثريد_بول_سوبميت": "pebble.pool.thread.ThreadPool.submit",
    "بيبل_بول_ثريد_ثريد_بول_طبّق": "pebble.pool.thread.ThreadPool.map",
    "بيبل_بول_ثريد_جلب_التالي_تاسك": "pebble.pool.thread.get_next_task",
    "بيبل_بول_ثريد_وركير_ثريد": "pebble.pool.thread.worker_thread",
    "بيبل_بول_ثريد_يكسيكوت_التالي_تاسك": "pebble.pool.thread.execute_next_task",
    "بيبل_ديكوراتورس_ديكورات_سينتشرونيزيد": "pebble.decorators.decorate_synchronized",
    "بيبل_ديكوراتورس_سيغاندلير": "pebble.decorators.sighandler",
    "بيبل_ديكوراتورس_سينتشرونيزيد": "pebble.decorators.synchronized",
    "بيبل_ديكوراتورس_ضبط_سيجنال_هاندليرس": "pebble.decorators.set_signal_handlers",
    "بيبل_فونكتيونس_انتظار_ثريدس": "pebble.functions.wait_threads",
    "بيبل_فونكتيونس_انتظار_كويويس": "pebble.functions.wait_queues",
    "بيبل_فونكتيونس_بريبار_ثريدس": "pebble.functions.prepare_threads",
    "بيبل_فونكتيونس_بريبار_كويويس": "pebble.functions.prepare_queues",
    "بيبل_فونكتيونس_جديد_ميثود": "pebble.functions.new_method",
    "بيبل_فونكتيونس_ريسيت_ثريدس": "pebble.functions.reset_threads",
    "بيبل_فونكتيونس_ريسيت_كويويس": "pebble.functions.reset_queues",
    "بيبل_فونكتيونس_ويتفورثريدس": "pebble.functions.waitforthreads",
    "بيبل_فونكتيونس_ويتفوركويويس": "pebble.functions.waitforqueues",
    "بيبل_كومون_أنواع_بروسيس_فوتور": "pebble.common.types.ProcessFuture",
    "بيبل_كومون_أنواع_بروسيس_فوتور_ضبط_رونينج_ور_نوتيفي_كانسيل": "pebble.common.types.ProcessFuture.set_running_or_notify_cancel",
    "بيبل_كومون_أنواع_بروسيس_فوتور_كانسيل": "pebble.common.types.ProcessFuture.cancel",
    "بيبل_كومون_أنواع_بروسيس_منتهي": "pebble.common.types.ProcessExpired",
    "بيبل_كومون_أنواع_ريموت_استثناء": "pebble.common.types.RemoteException",
    "بيبل_كومون_أنواع_ريموت_استثناء_ريبويلد_استثناء": "pebble.common.types.RemoteException.rebuild_exception",
    "بيبل_كومون_أنواع_ريموت_تراسيباك": "pebble.common.types.RemoteTraceback",
    "بيبل_كومون_أنواع_فوتور_ستاتوس": "pebble.common.types.FutureStatus",
    "بيبل_كومون_أنواع_كونستس": "pebble.common.types.Consts",
    "بيبل_كومون_أنواع_مولتيبروسيسينج_كونتيكست": "pebble.common.types.MultiprocessingContext",
    "بيبل_كومون_أنواع_مولتيبروسيسينج_كونتيكست_R_قفل": "pebble.common.types.MultiprocessingContext.RLock",
    "بيبل_كومون_أنواع_مولتيبروسيسينج_كونتيكست_بيب": "pebble.common.types.MultiprocessingContext.Pipe",
    "بيبل_كومون_أنواع_مولتيبروسيسينج_كونتيكست_جلب_بدء_ميثود": "pebble.common.types.MultiprocessingContext.get_start_method",
    "بيبل_كومون_أنواع_نتيجة": "pebble.common.types.Result",
    "بيبل_كومون_أنواع_نتيجة_ستاتوس": "pebble.common.types.ResultStatus",
    "بيبل_كومون_بروسيس_إيقاف_بروسيس": "pebble.common.process.stop_process",
    "بيبل_كومون_بروسيس_بروسيس_يكسيت": "pebble.common.process.process_exit",
    "بيبل_كومون_بروسيس_بروسيس_يكسيكوت": "pebble.common.process.process_execute",
    "بيبل_كومون_بروسيس_ريجيستير_فونكتيون": "pebble.common.process.register_function",
    "بيبل_كومون_بروسيس_سيند_نتيجة": "pebble.common.process.send_result",
    "بيبل_كومون_بروسيس_فونكتيون_هاندلير": "pebble.common.process.function_handler",
    "بيبل_كومون_بروسيس_لاونتش_بروسيس": "pebble.common.process.launch_process",
    "بيبل_كومون_بروسيس_ميب_ينستال_ترامبولين": "pebble.common.process.maybe_install_trampoline",
    "بيبل_كومون_شاريد_ديكورات_فونكتيون": "pebble.common.shared.decorate_function",
    "بيبل_كومون_شاريد_لاونتش_ثريد": "pebble.common.shared.launch_thread",
    "بيبل_كومون_شاريد_يكسيكوت": "pebble.common.shared.execute",
}

PEBBLE_CONSTS = {
    "بيبل_بول_أساس_بول_بول_ستاتوس_ERROR": "pebble.pool.base_pool.PoolStatus.ERROR",
    "بيبل_بول_أساس_بول_بول_ستاتوس_رونينج": "pebble.pool.base_pool.PoolStatus.RUNNING",
    "بيبل_بول_أساس_بول_بول_ستاتوس_ستوبيد": "pebble.pool.base_pool.PoolStatus.STOPPED",
    "بيبل_بول_أساس_بول_بول_ستاتوس_كريتيد": "pebble.pool.base_pool.PoolStatus.CREATED",
    "بيبل_بول_أساس_بول_بول_ستاتوس_كلوسيد": "pebble.pool.base_pool.PoolStatus.CLOSED",
    "بيبل_بول_بروسيس_جلوبال_شوتدون": "pebble.pool.process.GLOBAL_SHUTDOWN",
    "بيبل_بول_بروسيس_وركيرس_NAME": "pebble.pool.process.WORKERS_NAME",
    "بيبل_بول_تشانيل_ميليسيكوندس": "pebble.pool.channel.MILLISECONDS",
    "بيبل_كومون_أنواع_فوتور_ستاتوس_بيندينج": "pebble.common.types.FutureStatus.PENDING",
    "بيبل_كومون_أنواع_فوتور_ستاتوس_رونينج": "pebble.common.types.FutureStatus.RUNNING",
    "بيبل_كومون_أنواع_فوتور_ستاتوس_فينيشيد": "pebble.common.types.FutureStatus.FINISHED",
    "بيبل_كومون_أنواع_فوتور_ستاتوس_كانسيليد": "pebble.common.types.FutureStatus.CANCELLED",
    "بيبل_كومون_أنواع_فوتور_ستاتوس_كانسيليد_AND_نوتيفيد": "pebble.common.types.FutureStatus.CANCELLED_AND_NOTIFIED",
    "بيبل_كومون_أنواع_نتيجة_ستاتوس_ERROR": "pebble.common.types.ResultStatus.ERROR",
    "بيبل_كومون_أنواع_نتيجة_ستاتوس_سوكسيس": "pebble.common.types.ResultStatus.SUCCESS",
    "بيبل_كومون_أنواع_نتيجة_ستاتوس_فيلور": "pebble.common.types.ResultStatus.FAILURE",
}

IMPORT_MODULES = ['pebble', 'pebble.asynchronous.process', 'pebble.asynchronous.thread', 'pebble.common.process', 'pebble.common.shared', 'pebble.common.types', 'pebble.concurrent.process', 'pebble.concurrent.thread', 'pebble.decorators', 'pebble.functions', 'pebble.pool.base_pool', 'pebble.pool.channel', 'pebble.pool.process', 'pebble.pool.thread']
IMPORT_CHECK = r"(?<![\w.])(?:pebble)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PEBBLE_HELP = [
    "# pebble - مكتبة pebble للغة APL",
]

_PEBBLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pebble_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PEBBLE_CONSTS:
        return PEBBLE_CONSTS[word]
    if word in PEBBLE_FUNCS:
        return PEBBLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PEBBLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PEBBLE_TOKEN.sub(_pebble_replace, text)

Last updated: 2026-12-04

# مكتبة pebble للغة APL

مكتبة pebble للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pebble`.

## التثبيت

```
عمار مكتبة تحميل pebble
```

أو من داخل مشروعك:

```apl
استورد pebble
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pebble`، فلازم تكون متسطبة:

```
pip install Pebble
```

## الكلمات اللي بتضيفها

**156 عنصراً عربياً** (الدوال: 140، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيبل_بول_أساس_بول_أساس_بول` | `pebble.pool.base_pool.BasePool` | دالة |
| `بيبل_بول_أساس_بول_أساس_بول_أغلق` | `pebble.pool.base_pool.BasePool.close` | دالة |
| `بيبل_بول_أساس_بول_أساس_بول_إيقاف` | `pebble.pool.base_pool.BasePool.stop` | دالة |
| `بيبل_بول_أساس_بول_أساس_بول_اربط` | `pebble.pool.base_pool.BasePool.join` | دالة |
| `بيبل_بول_أساس_بول_بروسيس_طبّق_فوتور` | `pebble.pool.base_pool.ProcessMapFuture` | دالة |
| `بيبل_بول_أساس_بول_بروسيس_طبّق_فوتور_كانسيل` | `pebble.pool.base_pool.ProcessMapFuture.cancel` | دالة |
| `بيبل_بول_أساس_بول_بول_ستاتوس` | `pebble.pool.base_pool.PoolStatus` | دالة |
| `بيبل_بول_أساس_بول_بول_كونتيكست` | `pebble.pool.base_pool.PoolContext` | دالة |
| `بيبل_بول_أساس_بول_تاسك` | `pebble.pool.base_pool.Task` | دالة |
| `بيبل_بول_أساس_بول_تاسك_بيلود` | `pebble.pool.base_pool.TaskPayload` | دالة |
| `بيبل_بول_أساس_بول_تاسك_ضبط_رونينج_ور_نوتيفي_كانسيل` | `pebble.pool.base_pool.Task.set_running_or_notify_cancel` | دالة |
| `بيبل_بول_أساس_بول_تكرار_تشونكس` | `pebble.pool.base_pool.iter_chunks` | دالة |
| `بيبل_بول_أساس_بول_شغّل_ينيتياليزير` | `pebble.pool.base_pool.run_initializer` | دالة |
| `بيبل_بول_أساس_بول_طبّق_ريسولتس` | `pebble.pool.base_pool.MapResults` | دالة |
| `بيبل_بول_أساس_بول_طبّق_ريسولتس_2` | `pebble.pool.base_pool.map_results` | دالة |
| `بيبل_بول_أساس_بول_طبّق_ريسولتس_التالي` | `pebble.pool.base_pool.MapResults.next` | دالة |
| `بيبل_بول_أساس_بول_طبّق_فوتور` | `pebble.pool.base_pool.MapFuture` | دالة |
| `بيبل_بول_أساس_بول_طبّق_فوتور_كانسيل` | `pebble.pool.base_pool.MapFuture.cancel` | دالة |
| `بيبل_بول_أساس_بول_مقطع_نتيجة` | `pebble.pool.base_pool.chunk_result` | دالة |
| `بيبل_بول_أساس_بول_وركير` | `pebble.pool.base_pool.Worker` | دالة |
| `بيبل_بول_بروسيس_اكنوليدجيمينت` | `pebble.pool.process.Acknowledgement` | دالة |
| `بيبل_بول_بروسيس_بروسيس_بول` | `pebble.pool.process.ProcessPool` | دالة |
| `بيبل_بول_بروسيس_بروسيس_بول_ستشيدول` | `pebble.pool.process.ProcessPool.schedule` | دالة |
| `بيبل_بول_بروسيس_بروسيس_بول_سوبميت` | `pebble.pool.process.ProcessPool.submit` | دالة |
| `بيبل_بول_بروسيس_بروسيس_بول_طبّق` | `pebble.pool.process.ProcessPool.map` | دالة |
| `بيبل_بول_بروسيس_بروسيس_تاسكس` | `pebble.pool.process.process_tasks` | دالة |
| `بيبل_بول_بروسيس_بروسيس_مقطع` | `pebble.pool.process.process_chunk` | دالة |
| `بيبل_بول_بروسيس_بول_ماناجير` | `pebble.pool.process.PoolManager` | دالة |
| `بيبل_بول_بروسيس_بول_ماناجير_إيقاف` | `pebble.pool.process.PoolManager.stop` | دالة |
| `بيبل_بول_بروسيس_بول_ماناجير_بدء` | `pebble.pool.process.PoolManager.start` | دالة |
| `بيبل_بول_بروسيس_بول_ماناجير_بروسيس_التالي_ميساج` | `pebble.pool.process.PoolManager.process_next_message` | دالة |
| `بيبل_بول_بروسيس_بول_ماناجير_جد_منتهي_تاسك` | `pebble.pool.process.PoolManager.find_expired_task` | دالة |
| `بيبل_بول_بروسيس_بول_ماناجير_حدّث_تاسكس` | `pebble.pool.process.PoolManager.update_tasks` | دالة |
| `بيبل_بول_بروسيس_بول_ماناجير_حدّث_ستاتوس` | `pebble.pool.process.PoolManager.update_status` | دالة |
| `بيبل_بول_بروسيس_بول_ماناجير_حدّث_وركيرس` | `pebble.pool.process.PoolManager.update_workers` | دالة |
| `بيبل_بول_بروسيس_بول_ماناجير_ستشيدول` | `pebble.pool.process.PoolManager.schedule` | دالة |
| `بيبل_بول_بروسيس_بول_ماناجير_لوب` | `pebble.pool.process.pool_manager_loop` | دالة |
| `بيبل_بول_بروسيس_بول_ماناجير_هاندل_بروكين_بول` | `pebble.pool.process.PoolManager.handle_broken_pool` | دالة |
| `بيبل_بول_بروسيس_بول_ماناجير_هاندل_وركير_يكسبيراتيون` | `pebble.pool.process.PoolManager.handle_worker_expiration` | دالة |
| `بيبل_بول_بروسيس_تاسك_بروبليم` | `pebble.pool.process.TaskProblem` | دالة |
| `بيبل_بول_بروسيس_تاسك_ترانساكتيون` | `pebble.pool.process.task_transaction` | دالة |
| `بيبل_بول_بروسيس_تاسك_ستشيدولير_لوب` | `pebble.pool.process.task_scheduler_loop` | دالة |
| `بيبل_بول_بروسيس_تاسك_ماناجير` | `pebble.pool.process.TaskManager` | دالة |
| `بيبل_بول_بروسيس_تاسك_ماناجير_تاسك_بدء` | `pebble.pool.process.TaskManager.task_start` | دالة |
| `بيبل_بول_بروسيس_تاسك_ماناجير_تاسك_بروبليم` | `pebble.pool.process.TaskManager.task_problem` | دالة |
| `بيبل_بول_بروسيس_تاسك_ماناجير_تاسك_دون` | `pebble.pool.process.TaskManager.task_done` | دالة |
| `بيبل_بول_بروسيس_تاسك_ماناجير_تاسكس_ابورت` | `pebble.pool.process.TaskManager.tasks_abort` | دالة |
| `بيبل_بول_بروسيس_تاسك_ماناجير_ريجيستير` | `pebble.pool.process.TaskManager.register` | دالة |
| `بيبل_بول_بروسيس_تاسك_ماناجير_كانسيليد_تاسكس` | `pebble.pool.process.TaskManager.cancelled_tasks` | دالة |
| `بيبل_بول_بروسيس_تاسك_ماناجير_مهلة` | `pebble.pool.process.TaskManager.timeout` | دالة |
| `بيبل_بول_بروسيس_تاسك_ماناجير_مهلة_تاسكس` | `pebble.pool.process.TaskManager.timeout_tasks` | دالة |
| `بيبل_بول_بروسيس_تاسك_نتيجة` | `pebble.pool.process.TaskResult` | دالة |
| `بيبل_بول_بروسيس_تاسك_وركير_لوكوب` | `pebble.pool.process.task_worker_lookup` | دالة |
| `بيبل_بول_بروسيس_ديكتيوناري_قيم` | `pebble.pool.process.dictionary_values` | دالة |
| `بيبل_بول_بروسيس_ديكتيوناري_مفاتيح` | `pebble.pool.process.dictionary_keys` | دالة |
| `بيبل_بول_بروسيس_سيند_نتيجة` | `pebble.pool.process.send_result` | دالة |
| `بيبل_بول_بروسيس_فيتش_تاسك` | `pebble.pool.process.fetch_task` | دالة |
| `بيبل_بول_بروسيس_ميساج_ماناجير_لوب` | `pebble.pool.process.message_manager_loop` | دالة |
| `بيبل_بول_بروسيس_نو_ميساج` | `pebble.pool.process.NoMessage` | دالة |
| `بيبل_بول_بروسيس_وركير_بروسيس` | `pebble.pool.process.worker_process` | دالة |
| `بيبل_بول_بروسيس_وركير_تاسك` | `pebble.pool.process.WorkerTask` | دالة |
| `بيبل_بول_بروسيس_وركير_جلب_التالي_تاسك` | `pebble.pool.process.worker_get_next_task` | دالة |
| `بيبل_بول_بروسيس_وركير_ماناجير` | `pebble.pool.process.WorkerManager` | دالة |
| `بيبل_بول_بروسيس_وركير_ماناجير_أغلق_تشانيلس` | `pebble.pool.process.WorkerManager.close_channels` | دالة |
| `بيبل_بول_بروسيس_وركير_ماناجير_إنشاء_تشانيلس` | `pebble.pool.process.WorkerManager.create_channels` | دالة |
| `بيبل_بول_بروسيس_وركير_ماناجير_إنشاء_وركيرس` | `pebble.pool.process.WorkerManager.create_workers` | دالة |
| `بيبل_بول_بروسيس_وركير_ماناجير_جديد_وركير` | `pebble.pool.process.WorkerManager.new_worker` | دالة |
| `بيبل_بول_بروسيس_وركير_ماناجير_ديسباتش` | `pebble.pool.process.WorkerManager.dispatch` | دالة |
| `بيبل_بول_بروسيس_وركير_ماناجير_ريسيف` | `pebble.pool.process.WorkerManager.receive` | دالة |
| `بيبل_بول_بروسيس_وركير_ماناجير_فورك_إيقاف_وركيرس` | `pebble.pool.process.WorkerManager.force_stop_workers` | دالة |
| `بيبل_بول_بروسيس_وركير_ماناجير_ميب_إيقاف_وركير` | `pebble.pool.process.WorkerManager.maybe_stop_worker` | دالة |
| `بيبل_بول_بروسيس_وركير_ماناجير_ينسبيكت_وركيرس` | `pebble.pool.process.WorkerManager.inspect_workers` | دالة |
| `بيبل_بول_بروسيس_ينتيربريتير_شوتدون` | `pebble.pool.process.interpreter_shutdown` | دالة |
| `بيبل_بول_تشانيل_تشانيل` | `pebble.pool.channel.Channel` | دالة |
| `بيبل_بول_تشانيل_تشانيل_أغلق` | `pebble.pool.channel.Channel.close` | دالة |
| `بيبل_بول_تشانيل_تشانيل_خطأ` | `pebble.pool.channel.ChannelError` | دالة |
| `بيبل_بول_تشانيل_تشانيل_ريكف` | `pebble.pool.channel.Channel.recv` | دالة |
| `بيبل_بول_تشانيل_تشانيل_سيند` | `pebble.pool.channel.Channel.send` | دالة |
| `بيبل_بول_تشانيل_تشانيل_موتيكس` | `pebble.pool.channel.ChannelMutex` | دالة |
| `بيبل_بول_تشانيل_تشانيل_موتيكس_ونلينك` | `pebble.pool.channel.ChannelMutex.unlink` | دالة |
| `بيبل_بول_تشانيل_تشانيلس` | `pebble.pool.channel.channels` | دالة |
| `بيبل_بول_تشانيل_وركير_تشانيل` | `pebble.pool.channel.WorkerChannel` | دالة |
| `بيبل_بول_تشانيل_وركير_تشانيل_أغلق` | `pebble.pool.channel.WorkerChannel.close` | دالة |
| `بيبل_بول_تشانيل_وركير_تشانيل_قفل` | `pebble.pool.channel.WorkerChannel.lock` | دالة |
| `بيبل_بول_تشانيل_وركير_تشانيل_ينيتياليز` | `pebble.pool.channel.WorkerChannel.initialize` | دالة |
| `بيبل_بول_ثريد_بروسيس_مقطع` | `pebble.pool.thread.process_chunk` | دالة |
| `بيبل_بول_ثريد_بول_ماناجير` | `pebble.pool.thread.PoolManager` | دالة |
| `بيبل_بول_ثريد_بول_ماناجير_إنشاء_وركيرس` | `pebble.pool.thread.PoolManager.create_workers` | دالة |
| `بيبل_بول_ثريد_بول_ماناجير_إيقاف` | `pebble.pool.thread.PoolManager.stop` | دالة |
| `بيبل_بول_ثريد_بول_ماناجير_اربط_وركير` | `pebble.pool.thread.PoolManager.join_worker` | دالة |
| `بيبل_بول_ثريد_بول_ماناجير_بدء` | `pebble.pool.thread.PoolManager.start` | دالة |
| `بيبل_بول_ثريد_بول_ماناجير_حدّث_ستاتوس` | `pebble.pool.thread.PoolManager.update_status` | دالة |
| `بيبل_بول_ثريد_بول_ماناجير_لوب` | `pebble.pool.thread.pool_manager_loop` | دالة |
| `بيبل_بول_ثريد_بول_ماناجير_ينسبيكت_وركيرس` | `pebble.pool.thread.PoolManager.inspect_workers` | دالة |
| `بيبل_بول_ثريد_ثريد_بول` | `pebble.pool.thread.ThreadPool` | دالة |
| `بيبل_بول_ثريد_ثريد_بول_ستشيدول` | `pebble.pool.thread.ThreadPool.schedule` | دالة |
| `بيبل_بول_ثريد_ثريد_بول_سوبميت` | `pebble.pool.thread.ThreadPool.submit` | دالة |
| `بيبل_بول_ثريد_ثريد_بول_طبّق` | `pebble.pool.thread.ThreadPool.map` | دالة |
| `بيبل_بول_ثريد_جلب_التالي_تاسك` | `pebble.pool.thread.get_next_task` | دالة |
| `بيبل_بول_ثريد_وركير_ثريد` | `pebble.pool.thread.worker_thread` | دالة |
| `بيبل_بول_ثريد_يكسيكوت_التالي_تاسك` | `pebble.pool.thread.execute_next_task` | دالة |
| `بيبل_ديكوراتورس_ديكورات_سينتشرونيزيد` | `pebble.decorators.decorate_synchronized` | دالة |
| `بيبل_ديكوراتورس_سيغاندلير` | `pebble.decorators.sighandler` | دالة |
| `بيبل_ديكوراتورس_سينتشرونيزيد` | `pebble.decorators.synchronized` | دالة |
| `بيبل_ديكوراتورس_ضبط_سيجنال_هاندليرس` | `pebble.decorators.set_signal_handlers` | دالة |
| `بيبل_فونكتيونس_انتظار_ثريدس` | `pebble.functions.wait_threads` | دالة |
| `بيبل_فونكتيونس_انتظار_كويويس` | `pebble.functions.wait_queues` | دالة |
| `بيبل_فونكتيونس_بريبار_ثريدس` | `pebble.functions.prepare_threads` | دالة |
| `بيبل_فونكتيونس_بريبار_كويويس` | `pebble.functions.prepare_queues` | دالة |
| `بيبل_فونكتيونس_جديد_ميثود` | `pebble.functions.new_method` | دالة |
| `بيبل_فونكتيونس_ريسيت_ثريدس` | `pebble.functions.reset_threads` | دالة |
| `بيبل_فونكتيونس_ريسيت_كويويس` | `pebble.functions.reset_queues` | دالة |
| `بيبل_فونكتيونس_ويتفورثريدس` | `pebble.functions.waitforthreads` | دالة |
| `بيبل_فونكتيونس_ويتفوركويويس` | `pebble.functions.waitforqueues` | دالة |
| `بيبل_كومون_أنواع_بروسيس_فوتور` | `pebble.common.types.ProcessFuture` | دالة |
| `بيبل_كومون_أنواع_بروسيس_فوتور_ضبط_رونينج_ور_نوتيفي_كانسيل` | `pebble.common.types.ProcessFuture.set_running_or_notify_cancel` | دالة |
| `بيبل_كومون_أنواع_بروسيس_فوتور_كانسيل` | `pebble.common.types.ProcessFuture.cancel` | دالة |
| `بيبل_كومون_أنواع_بروسيس_منتهي` | `pebble.common.types.ProcessExpired` | دالة |
| `بيبل_كومون_أنواع_ريموت_استثناء` | `pebble.common.types.RemoteException` | دالة |
| `بيبل_كومون_أنواع_ريموت_استثناء_ريبويلد_استثناء` | `pebble.common.types.RemoteException.rebuild_exception` | دالة |
| `بيبل_كومون_أنواع_ريموت_تراسيباك` | `pebble.common.types.RemoteTraceback` | دالة |
| `بيبل_كومون_أنواع_فوتور_ستاتوس` | `pebble.common.types.FutureStatus` | دالة |
| `بيبل_كومون_أنواع_كونستس` | `pebble.common.types.Consts` | دالة |
| `بيبل_كومون_أنواع_مولتيبروسيسينج_كونتيكست` | `pebble.common.types.MultiprocessingContext` | دالة |
| `بيبل_كومون_أنواع_مولتيبروسيسينج_كونتيكست_R_قفل` | `pebble.common.types.MultiprocessingContext.RLock` | دالة |
| `بيبل_كومون_أنواع_مولتيبروسيسينج_كونتيكست_بيب` | `pebble.common.types.MultiprocessingContext.Pipe` | دالة |
| `بيبل_كومون_أنواع_مولتيبروسيسينج_كونتيكست_جلب_بدء_ميثود` | `pebble.common.types.MultiprocessingContext.get_start_method` | دالة |
| `بيبل_كومون_أنواع_نتيجة` | `pebble.common.types.Result` | دالة |
| `بيبل_كومون_أنواع_نتيجة_ستاتوس` | `pebble.common.types.ResultStatus` | دالة |
| `بيبل_كومون_بروسيس_إيقاف_بروسيس` | `pebble.common.process.stop_process` | دالة |
| `بيبل_كومون_بروسيس_بروسيس_يكسيت` | `pebble.common.process.process_exit` | دالة |
| `بيبل_كومون_بروسيس_بروسيس_يكسيكوت` | `pebble.common.process.process_execute` | دالة |
| `بيبل_كومون_بروسيس_ريجيستير_فونكتيون` | `pebble.common.process.register_function` | دالة |
| `بيبل_كومون_بروسيس_سيند_نتيجة` | `pebble.common.process.send_result` | دالة |
| `بيبل_كومون_بروسيس_فونكتيون_هاندلير` | `pebble.common.process.function_handler` | دالة |
| `بيبل_كومون_بروسيس_لاونتش_بروسيس` | `pebble.common.process.launch_process` | دالة |
| `بيبل_كومون_بروسيس_ميب_ينستال_ترامبولين` | `pebble.common.process.maybe_install_trampoline` | دالة |
| `بيبل_كومون_شاريد_ديكورات_فونكتيون` | `pebble.common.shared.decorate_function` | دالة |
| `بيبل_كومون_شاريد_لاونتش_ثريد` | `pebble.common.shared.launch_thread` | دالة |
| `بيبل_كومون_شاريد_يكسيكوت` | `pebble.common.shared.execute` | دالة |
| `بيبل_بول_أساس_بول_بول_ستاتوس_ERROR` | `pebble.pool.base_pool.PoolStatus.ERROR` | ثابت |
| `بيبل_بول_أساس_بول_بول_ستاتوس_رونينج` | `pebble.pool.base_pool.PoolStatus.RUNNING` | ثابت |
| `بيبل_بول_أساس_بول_بول_ستاتوس_ستوبيد` | `pebble.pool.base_pool.PoolStatus.STOPPED` | ثابت |
| `بيبل_بول_أساس_بول_بول_ستاتوس_كريتيد` | `pebble.pool.base_pool.PoolStatus.CREATED` | ثابت |
| `بيبل_بول_أساس_بول_بول_ستاتوس_كلوسيد` | `pebble.pool.base_pool.PoolStatus.CLOSED` | ثابت |
| `بيبل_بول_بروسيس_جلوبال_شوتدون` | `pebble.pool.process.GLOBAL_SHUTDOWN` | ثابت |
| `بيبل_بول_بروسيس_وركيرس_NAME` | `pebble.pool.process.WORKERS_NAME` | ثابت |
| `بيبل_بول_تشانيل_ميليسيكوندس` | `pebble.pool.channel.MILLISECONDS` | ثابت |
| `بيبل_كومون_أنواع_فوتور_ستاتوس_بيندينج` | `pebble.common.types.FutureStatus.PENDING` | ثابت |
| `بيبل_كومون_أنواع_فوتور_ستاتوس_رونينج` | `pebble.common.types.FutureStatus.RUNNING` | ثابت |
| `بيبل_كومون_أنواع_فوتور_ستاتوس_فينيشيد` | `pebble.common.types.FutureStatus.FINISHED` | ثابت |
| `بيبل_كومون_أنواع_فوتور_ستاتوس_كانسيليد` | `pebble.common.types.FutureStatus.CANCELLED` | ثابت |
| `بيبل_كومون_أنواع_فوتور_ستاتوس_كانسيليد_AND_نوتيفيد` | `pebble.common.types.FutureStatus.CANCELLED_AND_NOTIFIED` | ثابت |
| `بيبل_كومون_أنواع_نتيجة_ستاتوس_ERROR` | `pebble.common.types.ResultStatus.ERROR` | ثابت |
| `بيبل_كومون_أنواع_نتيجة_ستاتوس_سوكسيس` | `pebble.common.types.ResultStatus.SUCCESS` | ثابت |
| `بيبل_كومون_أنواع_نتيجة_ستاتوس_فيلور` | `pebble.common.types.ResultStatus.FAILURE` | ثابت |

import logging
import asyncio
from multiprocessing import Queue
from datetime import datetime, timedelta

# Импорт функций для работы с Excel===========================
from openpyxl import load_workbook, Workbook
from openpyxl.utils.exceptions import InvalidFileException
from pathlib import Path
import time
from config import EXCEL_FILE, COLUMNS, STATUS_PENDING, STATUS_DONE, NOTIFY_FILE, CATEGORIES

logger = logging.getLogger(__name__)



class TaskManager:
    def __init__(self, file_event: asyncio.Event,
                 analyzer_in_queue: Queue, analyzer_out_queue: Queue):
        self.tasks = []
        self.file_event = file_event
        self.analyzer_in_queue = analyzer_in_queue
        self.analyzer_out_queue = analyzer_out_queue

# ====================================================================
        # Флаг работы менеджера
        self.running = True

# ===================================================================================================
    # Метод воспроизведения звукового сигнала
    def _play_sound(self):
        """Воспроизведение звукового сигнала через системный звук"""
        try:
            # Использование системного звука (ASCII bell character)
            print('\a', end='', flush=True)
        except Exception as e:
            # Логирование ошибки при воспроизведении звука
            logger.error(f"Ошибка при воспроизведении звука: {e}")


    async def _async_wait_and_notify(self, task_data: dict):
        task_time_str = task_data[COLUMNS['TIME']]
        task_desc = task_data[COLUMNS['TASK']]
        task_category = task_data[COLUMNS['CATEGORY']]
        row_index = task_data['row_index']

        try:
            target_time = datetime.strptime(task_time_str, '%H:%M').time()
            now = datetime.now()
            target_datetime = datetime.combine(now.date(), target_time)
            if target_datetime < now:
                target_datetime += timedelta(days=1)
            wait_seconds = (target_datetime - now).total_seconds()
            logger.info(
                f'Задача "{task_desc}" будет ждать {round(wait_seconds)} секунд до {target_time.strftime("%H:%M")}.')
            await asyncio.sleep(wait_seconds)
            notify_msg = (
                f'НАПОМИНАНИЕ: [{task_time_str}] Категория: {task_category}. {task_desc}'
            )
            print('\n' + '=' * 60)
            print(notify_msg)
            print('=' * 60 + '\n')
            logger.info(f'Отправка уведомления о задаче: {notify_msg}')
# =====================================================================================================================
            self._play_sound()
            logger.info('Воспроизведен звуковой сигнал')
            await asyncio.to_thread(self._update_status_excel, row_index, STATUS_DONE)

        except asyncio.CancelledError:
            logger.debug(f'Асинхронное ожидание задачи "{task_desc}" отменено')
            raise
        except Exception as e:
            logger.error(f'Ошибка в асинхронном ожидании задачи "{task_desc}": {e}')

    # Метод чтения задач из Excel файла
    def _read_tasks_excel(self) -> list:
        """Чтение задач из Excel файла"""
        # Список для хранения задач
        tasks = []
        try:
            # Проверка существования файла
            if not Path(EXCEL_FILE).exists():
                # Логирование отсутствия файла
                logger.warning(f'Файл {EXCEL_FILE} не найден. Создаю новый.')
                # Создание нового файла
                self._create_excel_file()
                # Возврат пустого списка
                return tasks

            # Загрузка книги Excel
            workbook = load_workbook(EXCEL_FILE)
            # Получение активного листа
            sheet = workbook.active

            # Получение заголовков из первой строки
            headers = [cell.value for cell in sheet[1]]
            # Список обязательных колонок
            required_columns = list(COLUMNS.values())

            # Проверка наличия всех обязательных колонок
            for col in required_columns:
                if col not in headers:
                    # Логирование ошибки отсутствия колонки
                    logger.error(f'Не найдена обязательная колонка: {col}')
                    # Возврат пустого списка
                    return tasks

            # Чтение данных, начиная со второй строки
            for row_idx, row in enumerate(sheet.iter_rows(min_row=2, values_only=True), start=2):
                # Пропуск пустых строк
                if not row or not row[0]:
                    continue

                # Создание словаря с данными задачи
                task_dict = {
                    COLUMNS['TIME']: row[headers.index(COLUMNS['TIME'])],
                    COLUMNS['TASK']: row[headers.index(COLUMNS['TASK'])],
                    COLUMNS['CATEGORY']: row[headers.index(COLUMNS['CATEGORY'])] or 'Не определена',
                    COLUMNS['STATUS']: row[headers.index(COLUMNS['STATUS'])] or STATUS_PENDING,
                    'row_index': row_idx
                }

                # Добавление только задач со статусом Pending
                if task_dict[COLUMNS['STATUS']] == STATUS_PENDING:
                    tasks.append(task_dict)
                    # Логирование загруженной задачи
                    logger.info(f'Загружена задача: {task_dict[COLUMNS["TASK"]]} на {task_dict[COLUMNS["TIME"]]}')

            # Закрытие книги
            workbook.close()

        except InvalidFileException:
            # Логирование ошибки поврежденного файла
            logger.error(f'Файл {EXCEL_FILE} поврежден или имеет неверный формат')
        except Exception as e:
            # Логирование общей ошибки чтения файла
            logger.error(f'Ошибка при чтении файла {EXCEL_FILE}: {e}')

        # Возврат списка задач
        return tasks

    # Метод создания нового Excel файла
    def _create_excel_file(self):
        """Создание нового Excel файла с заголовками"""
        try:
            # Создание новой книги Excel
            workbook = Workbook()
            # Получение активного листа
            sheet = workbook.active
            # Установка названия листа
            sheet.title = "Задачи"

            # Получение списка заголовков
            headers = list(COLUMNS.values())
            # Запись заголовков в первую строку
            for col_idx, header in enumerate(headers, start=1):
                sheet.cell(row=1, column=col_idx, value=header)

            # Сохранение книги в файл
            workbook.save(EXCEL_FILE)
            # Логирование создания файла
            logger.info(f'Создан новый файл {EXCEL_FILE}')
        except Exception as e:
            # Логирование ошибки создания файла
            logger.error(f'Ошибка при создании файла {EXCEL_FILE}: {e}')

    # Метод обновления категории задачи в Excel
    def _update_category_excel(self, row_index: int, new_category: str):
        """Обновление категории задачи в Excel"""
        try:
            # Загрузка книги Excel
            workbook = load_workbook(EXCEL_FILE)
            # Получение активного листа
            sheet = workbook.active

            # Получение заголовков для поиска индекса колонки
            headers = [cell.value for cell in sheet[1]]
            # Поиск индекса колонки "Категория"
            category_col_idx = headers.index(COLUMNS['CATEGORY']) + 1

            # Обновление значения категории
            sheet.cell(row=row_index, column=category_col_idx, value=new_category)
            # Сохранение книги
            workbook.save(EXCEL_FILE)
            # Закрытие книги
            workbook.close()

            # Логирование обновления категории
            logger.info(f'Обновлена категория в строке {row_index} на "{new_category}"')
        except Exception as e:
            # Логирование ошибки обновления категории
            logger.error(f'Ошибка при обновлении категории в строке {row_index}: {e}')

    # Метод обновления статуса задачи в Excel
    def _update_status_excel(self, row_index: int, new_status: str):
        """Обновление статуса задачи в Excel"""
        try:
            # Загрузка книги Excel
            workbook = load_workbook(EXCEL_FILE)
            # Получение активного листа
            sheet = workbook.active

            # Получение заголовков для поиска индекса колонки
            headers = [cell.value for cell in sheet[1]]
            # Поиск индекса колонки "Статус"
            status_col_idx = headers.index(COLUMNS['STATUS']) + 1

            # Обновление значения статуса
            sheet.cell(row=row_index, column=status_col_idx, value=new_status)
            # Сохранение книги
            workbook.save(EXCEL_FILE)
            # Закрытие книги
            workbook.close()

            # Логирование обновления статуса
            logger.info(f'Обновлен статус в строке {row_index} на "{new_status}"')
        except Exception as e:
            # Логирование ошибки обновления статуса
            logger.error(f'Ошибка при обновлении статуса в строке {row_index}: {e}')

    # Метод добавления задачи через консоль
    def add_task_via_console(self):
        """Добавление задачи через консоль"""
        try:
            # Вывод заголовка меню
            print("\n" + "=" * 40)
            print("ДОБАВЛЕНИЕ НОВОЙ ЗАДАЧИ")
            print("=" * 40)

            # Цикл ввода времени
            while True:
                # Запрос ввода времени
                time_input = input("Введите время задачи (формат ЧЧ:ММ, например 14:30): ").strip()
                try:
                    # Проверка корректности формата времени
                    datetime.strptime(time_input, '%H:%M')
                    # Выход из цикла при успешной проверке
                    break
                except ValueError:
                    # Сообщение об ошибке формата
                    print("Неверный формат времени. Попробуйте снова.")

            # Цикл ввода описания задачи
            task_desc = input("Введите описание задачи: ").strip()
            # Проверка на пустое описание
            while not task_desc:
                print("Описание задачи не может быть пустым.")
                task_desc = input("Введите описание задачи: ").strip()

            # Добавление задачи в Excel
            self._add_task_to_excel(time_input, task_desc)
            # Сообщение об успешном добавлении
            print(f"Задача добавлена: {time_input} - {task_desc}")

        except Exception as e:
            # Логирование ошибки добавления задачи
            logger.error(f'Ошибка при добавлении задачи через консоль: {e}')
            # Вывод ошибки пользователю
            print(f"Ошибка при добавлении задачи: {e}")

    # Метод добавления задачи в Excel файл
    def _add_task_to_excel(self, time_str: str, task_desc: str):
        """Добавление задачи в Excel файл"""
        try:
            # Проверка существования файла, создание при отсутствии
            if not Path(EXCEL_FILE).exists():
                self._create_excel_file()

            # Загрузка книги Excel
            workbook = load_workbook(EXCEL_FILE)
            # Получение активного листа
            sheet = workbook.active

            # Определение строки для добавления задачи
            max_row = sheet.max_row
            new_row = max_row + 1 if max_row > 1 else 2

            # Получение индексов колонок
            headers = [cell.value for cell in sheet[1]]
            time_col_idx = headers.index(COLUMNS['TIME']) + 1
            task_col_idx = headers.index(COLUMNS['TASK']) + 1
            category_col_idx = headers.index(COLUMNS['CATEGORY']) + 1
            status_col_idx = headers.index(COLUMNS['STATUS']) + 1

            # Запись данных задачи
            sheet.cell(row=new_row, column=time_col_idx, value=time_str)
            sheet.cell(row=new_row, column=task_col_idx, value=task_desc)
            sheet.cell(row=new_row, column=category_col_idx, value='Не определена')
            sheet.cell(row=new_row, column=status_col_idx, value=STATUS_PENDING)

            # Сохранение книги
            workbook.save(EXCEL_FILE)
            # Закрытие книги
            workbook.close()

            # Логирование добавления задачи
            logger.info(f'Добавлена новая задача: {time_str} - {task_desc}')

            # Отправка задачи на анализ категории
            self.analyzer_in_queue.put((new_row, task_desc))

        except Exception as e:
            # Логирование ошибки добавления задачи
            logger.error(f'Ошибка при добавлении задачи в Excel: {e}')
            # Повторное возбуждение исключения
            raise

    # Асинхронный метод обработки результатов анализатора
    async def _process_analyzer_results(self):
        """Обработка результатов из анализатора категорий"""
        # Цикл работы пока менеджер активен
        while self.running:
            try:
                # Проверка наличия результатов в очереди
                if not self.analyzer_out_queue.empty():
                    # Получение результата из очереди
                    row_index, new_category = self.analyzer_out_queue.get_nowait()
                    # Обновление категории в Excel
                    await asyncio.to_thread(self._update_category_excel, row_index, new_category)
                # Короткая пауза для предотвращения busy waiting
                await asyncio.sleep(0.1)
            except Exception as e:
                # Логирование ошибки обработки результатов
                logger.error(f'Ошибка при обработке результатов анализатора: {e}')

    # Асинхронный метод обработки изменений в файле
    async def _process_file_changes(self):
        """Обработка изменений в файле"""
        # Цикл работы пока менеджер активен
        while self.running:
            try:
                # Ожидание события изменения файла
                await self.file_event.wait()
                # Сброс события после получения
                self.file_event.clear()

                # Логирование обнаружения изменения файла
                logger.info("Обнаружено изменение файла. Перезагружаем задачи...")

                # Отмена старых задач
                for task in self.tasks:
                    task.cancel()

                # Перезагрузка и планирование задач
                await self.load_and_schedule_tasks()

            except asyncio.CancelledError:
                # Выход из цикла при отмене
                break
            except Exception as e:
                # Логирование ошибки обработки изменений
                logger.error(f'Ошибка при обработке изменений файла: {e}')

    # Асинхронный метод загрузки и планирования задач
    async def load_and_schedule_tasks(self):
        """Загрузка и планирование задач"""
        # Чтение задач из Excel (в отдельном потоке)
        tasks_data = await asyncio.to_thread(self._read_tasks_excel)

        # Отмена старых асинхронных задач
        for task in self.tasks:
            task.cancel()
        # Очистка списка задач
        self.tasks.clear()

        # Создание новых асинхронных задач
        for task_data in tasks_data:
            # Проверка необходимости анализа категории
            if task_data[COLUMNS['CATEGORY']] == 'Не определена':
                logger.info(f'Задача "{task_data[COLUMNS["TASK"]]}" требует анализа категории')
                # Отправка задачи на анализ
                self.analyzer_in_queue.put((task_data['row_index'], task_data[COLUMNS['TASK']]))

            # Создание асинхронной задачи для уведомления
            task = asyncio.create_task(self._async_wait_and_notify(task_data))
            # Добавление задачи в список
            self.tasks.append(task)
            # Логирование планирования задачи
            logger.info(f'Запланирована задача: {task_data[COLUMNS["TASK"]]}')

    # Основной асинхронный цикл менеджера
    async def main_loop(self):
        """Основной цикл планировщика"""
        # Логирование запуска основного цикла
        logger.info("Запуск основного цикла планировщика...")

        # Загрузка и планирование начальных задач
        await self.load_and_schedule_tasks()

        # Запуск обработки результатов анализатора
        analyzer_task = asyncio.create_task(self._process_analyzer_results())

        # Запуск обработки изменений файла
        file_changes_task = asyncio.create_task(self._process_file_changes())

        # Основной цикл работы
        try:
            while self.running:
                # Пауза для предотвращения busy waiting
                await asyncio.sleep(1)
        except asyncio.CancelledError:
            # Логирование остановки основного цикла
            logger.info("Основной цикл планировщика остановлен")
        finally:
            # Отмена всех задач при завершении
            analyzer_task.cancel()
            file_changes_task.cancel()
            for task in self.tasks:
                task.cancel()

    # Метод остановки менеджера
    def stop(self):
        """Остановка планировщика"""
        # Установка флага остановки
        self.running = False
        # Логирование остановки
        logger.info("Планировщик задач остановлен")
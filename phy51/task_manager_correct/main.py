# main.py

# Импорт асинхронного модуля для работы с асинхронным кодом
import asyncio

# Импорт модуля логирования
import logging

# Импорт модуля для обработки системных сигналов
import signal

# Импорт системного модуля
import sys

# Импорт Thread для создания потоков и Event для синхронизации потоков
from threading import Thread, Event as ThreadEvent

# Импорт Queue для межпроцессного взаимодействия и Event для процессов
from multiprocessing import Queue, Event as MP_Event

# Импорт функции настройки логирования из config
from config import setup_logging

# Импорт классов компонентов системы
from file_monitor import FileMonitor
from task_manager import TaskManager
from category_analyzer import CategoryAnalyzer


# Главный класс планировщика задач
class TaskPlanner:
    # Конструктор класса
    def __init__(self):
        # Настройка логирования при создании объекта
        setup_logging()
        # Создание логгера для текущего модуля
        self.logger = logging.getLogger(__name__)

        # Событие для управления завершением работы (межпроцессное)
        self.shutdown_event = MP_Event()

        # Очередь для отправки задач на анализ (в процесс-анализатор)
        self.analyzer_in_queue = Queue()
        # Очередь для получения результатов анализа (из процесса-анализатора)
        self.analyzer_out_queue = Queue()

        # Асинхронное событие для уведомления об изменении файла
        self.file_event = asyncio.Event()

        # Инициализация переменных для компонентов системы
        self.file_monitor = None
        self.task_manager = None
        self.analyzer_process = None

    # Метод для настройки обработчиков сигналов
    def setup_signal_handlers(self):
        """Настройка обработчиков сигналов для корректного завершения"""

        # Внутренняя функция-обработчик сигналов
        def signal_handler(signum, frame):
            # Логирование полученного сигнала
            self.logger.info(f"Получен сигнал {signum}. Завершение работы...")
            # Вызов метода завершения работы
            self.shutdown()
            # Выход из программы
            sys.exit(0)

        # Назначение обработчика для сигнала прерывания (Ctrl+C)
        signal.signal(signal.SIGINT, signal_handler)
        # Назначение обработчика для сигнала завершения
        signal.signal(signal.SIGTERM, signal_handler)

    # Метод для запуска всех компонентов системы
    def start_components(self):
        """Запуск всех компонентов системы"""
        # Логирование начала запуска компонентов
        self.logger.info("Запуск компонентов планировщика задач...")

        # Создание процесса-анализатора категорий
        self.analyzer_process = CategoryAnalyzer(
            self.analyzer_in_queue,  # Очередь ввода
            self.analyzer_out_queue  # Очередь вывода
        )
        # Запуск процесса-анализатора
        self.analyzer_process.start()
        # Логирование успешного запуска
        self.logger.info("Процесс-анализатор запущен")

        # Создание и запуск монитора файлов
        self.file_monitor = FileMonitor(self.file_event)
        self.file_monitor.start()
        self.logger.info("Монитор файлов запущен")

        # Создание менеджера задач
        self.task_manager = TaskManager(
            self.file_event,  # Событие изменения файла
            self.analyzer_in_queue,  # Очередь для отправки задач на анализ
            self.analyzer_out_queue  # Очередь для получения результатов анализа
        )

    # Асинхронный метод запуска системы
    async def run_async(self):
        """Асинхронный запуск системы"""
        try:
            # Запуск всех компонентов
            self.start_components()

            # Запуск основного цикла менеджера задач
            await self.task_manager.main_loop()

        except KeyboardInterrupt:
            # Логирование прерывания пользователем
            self.logger.info("Получен сигнал прерывания от пользователя")
        except Exception as e:
            # Логирование критической ошибки
            self.logger.error(f"Критическая ошибка: {e}")
        finally:
            # Завершение работы в любом случае
            self.shutdown()

    # Метод для запуска консольного интерфейса
    def run_console_interface(self):
        """Запуск консольного интерфейса для добавления задач"""

        # Внутренняя функция, выполняющаяся в отдельном потоке
        def console_thread():
            # Цикл работы до установки события завершения
            while not self.shutdown_event.is_set():
                try:
                    # Вывод меню интерфейса
                    print("\n" + "=" * 50)
                    print("ПЛАНИРОВЩИК ЗАДАЧ")
                    print("=" * 50)
                    print("1. Добавить новую задачу")
                    print("2. Показать текущие задачи")
                    print("3. Выход")

                    # Запрос выбора пользователя
                    choice = input("\nВыберите действие (1-3): ").strip()

                    # Обработка выбора пользователя
                    if choice == '1':
                        # Добавление новой задачи через консоль
                        self.task_manager.add_task_via_console()
                    elif choice == '2':
                        # Показать текущие задачи
                        self.show_current_tasks()
                    elif choice == '3':
                        # Завершение работы
                        print("Завершение работы")
                        # Установка события завершения
                        self.shutdown_event.set()
                        # Выход из цикла
                        break
                    else:
                        # Сообщение о неверном выборе
                        print("Неверный выбор. Попробуйте снова.")

                except KeyboardInterrupt:
                    # Выход при прерывании пользователем
                    break
                except Exception as e:
                    # Логирование ошибки в интерфейсе
                    self.logger.error(f"Ошибка в консольном интерфейсе: {e}")

        # Создание и запуск потока консольного интерфейса
        console_thread_obj = Thread(target=console_thread, daemon=True)
        console_thread_obj.start()
        # Возврат объекта потока
        return console_thread_obj

    # Метод для отображения текущих задач
    def show_current_tasks(self):
        """Показать текущие задачи"""
        try:
            # Импорт необходимых модулей
            from openpyxl import load_workbook
            from pathlib import Path

            # Проверка существования файла задач
            if not Path('tasks.xlsx').exists():
                print("Файл задач не найден.")
                return

            # Загрузка книги Excel
            workbook = load_workbook('tasks.xlsx')
            # Получение активного листа
            sheet = workbook.active

            # Вывод заголовка
            print("\n" + "=" * 70)
            print("ТЕКУЩИЕ ЗАДАЧИ")
            print("=" * 70)
            # Вывод заголовков столбцов
            print(f"{'Время':<10} {'Статус':<10} {'Категория':<12} {'Задача'}")
            print("-" * 70)

            # Получение заголовков из первой строки
            headers = [cell.value for cell in sheet[1]]
            # Итерация по строкам начиная со второй
            for row in sheet.iter_rows(min_row=2, values_only=True):
                # Пропуск пустых строк
                if not row or not row[0]:
                    continue

                # Извлечение значений из строки
                time_val = row[headers.index('Время')] or ''
                status = row[headers.index('Статус')] or ''
                category = row[headers.index('Категория')] or ''
                task = row[headers.index('Задача')] or ''

                # Вывод только незавершенных задач
                if status != 'Done':
                    print(f"{str(time_val):<10} {str(status):<10} {str(category):<12} {str(task)}")

            print("=" * 70)
            # Закрытие книги
            workbook.close()

        except Exception as e:
            # Вывод ошибки при чтении задач
            print(f"Ошибка при чтении задач: {e}")

    # Метод для корректного завершения работы
    def shutdown(self):
        """Корректное завершение работы всех компонентов"""
        # Логирование начала завершения
        self.logger.info("Завершение работы планировщика...")

        # Остановка менеджера задач
        if self.task_manager:
            self.task_manager.stop()

        # Остановка монитора файлов
        if self.file_monitor:
            self.file_monitor.stop()
            # Ожидание завершения потока (максимум 5 секунд)
            self.file_monitor.join(timeout=5)

        # Остановка процесса-анализатора
        if self.analyzer_process and self.analyzer_process.is_alive():
            # Отправка сигнала завершения в очередь
            self.analyzer_in_queue.put(None)
            # Ожидание завершения процесса
            self.analyzer_process.join(timeout=5)

            # Принудительное завершение процесса, если он еще жив
            if self.analyzer_process.is_alive():
                self.analyzer_process.terminate()

        # Логирование успешной остановки
        self.logger.info("Все компоненты остановлены")

    # Основной метод запуска планировщика
    def run(self):
        """Основной метод запуска планировщика"""
        # Логирование запуска планировщика
        self.logger.info("Запуск планировщика задач...")

        # Настройка обработчиков сигналов
        self.setup_signal_handlers()

        # Запуск консольного интерфейса
        console_thread = self.run_console_interface()

        try:
            # Запуск асинхронной части программы
            asyncio.run(self.run_async())
        except KeyboardInterrupt:
            # Логирование завершения пользователем
            self.logger.info("Программа завершена пользователем")
        except Exception as e:
            # Логирование ошибки при запуске
            self.logger.error(f"Ошибка при запуске: {e}")
        finally:
            # Завершение работы
            self.shutdown()
            # Ожидание завершения потока консольного интерфейса
            if console_thread.is_alive():
                console_thread.join(timeout=2)


# Точка входа в программу
if __name__ == "__main__":
    # Создание объекта планировщика
    planner = TaskPlanner()
    # Запуск планировщика
    planner.run()
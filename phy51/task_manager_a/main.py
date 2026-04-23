import asyncio
import logging
from threading import Thread, Event as ThreadEvent
from multiprocessing import Queue, Event as MP_Event
from config import setup_logging
from file_monitor import FileMonitor
from task_manager import TaskManager
from category_analyzer import CategoryAnalyzer
import signal
import sys


class TaskPlanner:
    def __init__(self):
        setup_logging()
        self.logger = logging.getLogger(__name__)
        self.shutdown_event = MP_Event()
        self.analyzer_in_queue = Queue()
        self.analyzer_out_queue = Queue()

        self.file_event = asyncio.Event()

        self.file_monitor = None
        self.task_manager = None
        self.analyzer_process = None

    def setup_signal_handlers(self):
        '''настройка обработчика сигналов (для корректного завершения)'''
        def signal_handler(sig, frame):
            '''обработчик сигналов'''
            self.logger.info(f'Получен сигнал {sig}. Завершение работы')
            self.shutdown()
            sys.exit(0)
        signal.signal(signal.SIGINT, signal_handler) #ctrl+c
        signal.signal(signal.SIGTERM, signal_handler) #завершение


    def start_components(self):
        """запуск всех компонентов системы"""
        self.logger.info("Запуск компонентов планировщика задач")
        self.analyzer_process = CategoryAnalyzer(
            self.analyzer_in_queue,
            self.analyzer_out_queue
        )
        self.analyzer_process.start()
        self.logger.info("Процесс-анализатор запущен")
        self.file_monitor = FileMonitor(self.file_event)
        self.file_monitor.start()
        self.logger.info("Монитор файлов запущен")
        self.task_manager = TaskManager(
            self.file_event,
            self.analyzer_in_queue,
            self.analyzer_out_queue
        )


    async def run_async(self):
        """асинхронный запуск системы"""
        try:
            self.start_components()
            await self.task_manager.main_loop()

        except KeyboardInterrupt:
            self.logger.info("Получен сигнал прерывания от пользователя")
        except Exception as e:
            self.logger.error(f"Критическая ошибка: {e}")
        finally:
            self.shutdown()


    def run_console_interface(self):
        """запуск консольного интерфейса для добавления задач"""
        # внутренняя функция выполняющаяся в отдельном потоке
        def console_thread():
            while not self.shutdown_event.is_set():
                try:
                    print("1. Добавить новую задачу")
                    print("2. Показать текущие задачи")
                    print("3. Выход")

                    try:
                        choice = input("\nВыберите действие (1-3): ").strip()
                    except UnicodeDecodeError:
                        print("Ошибка кодировки. Попробуйте снова.")
                        continue


                    if choice == '1':
                        self.task_manager._add_task_console()
                    elif choice == '2':
                        self.show_current_tasks()
                    elif choice == '3':
                        print("Завершение работы")
                        self.shutdown_event.set()
                        break
                    else:
                        print("Неверный выбор. Попробуйте снова.")

                except KeyboardInterrupt:
                    break
                except Exception as e:
                     self.logger.error(f"Ошибка в консольном интерфейсе: {e}")
        console_thread_obj = Thread(target=console_thread, daemon=True)
        console_thread_obj.start()
        return console_thread_obj


    def show_current_tasks(self):
        """показать текущие задачи"""
        try:
            from openpyxl import load_workbook
            from pathlib import Path
            if not Path('tasks.xlsx').exists():
                print("Файл задач не найден.")
                return
            workbook = load_workbook('tasks.xlsx')
            sheet = workbook.active
            print(f"{'Время':<10} {'Статус':<10} {'Категория':<12} {'Задача'}")
            print("-" * 70)
            headers = [cell.value for cell in sheet[1]]
            for row in sheet.iter_rows(min_row=2, values_only=True):
                if not row or not row[0]:
                    continue

                time_val = row[headers.index('Время')] or ''
                status = row[headers.index('Статус')] or ''
                category = row[headers.index('Категория')] or ''
                task = row[headers.index('Задача')] or ''

                if status != 'Done':
                    print(f"{str(time_val):<10} {str(status):<10} {str(category):<12} {str(task)}")

            workbook.close()

        except Exception as e:
            print(f"Ошибка при чтении задач: {e}")


    def shutdown(self):
        """Корректное завершение работы всех компонентов"""
        self.logger.info("Завершение работы планировщика")
        if self.task_manager:
            self.task_manager.stop()
        if self.file_monitor:
            self.file_monitor.stop()
            self.file_monitor.join(timeout=5)
        if self.analyzer_process and self.analyzer_process.is_alive():
            self.analyzer_in_queue.put(None)
            self.analyzer_process.join(timeout=5)
            if self.analyzer_process.is_alive():
                self.analyzer_process.terminate()
        self.logger.info("Все компоненты остановлены")


    def run(self):
        """основной метод запуска планировщика"""
        self.logger.info("Запуск планировщика задач")
        self.setup_signal_handlers()
        console_thread = self.run_console_interface()

        try:
            asyncio.run(self.run_async())
            self.logger.info("Программа завершена пользователем")
        except Exception as e:
            self.logger.error(f"Ошибка при запуске: {e}")
        finally:
            self.shutdown()
            if console_thread.is_alive():
                console_thread.join(timeout=2)


if __name__ == "__main__":
    planner = TaskPlanner()
    planner.run()
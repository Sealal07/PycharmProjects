import logging
from threading import Thread, Event
from config import EXCEL_FILE, MONITOR_INTERVAL
import time
from pathlib import Path


logger = logging.getLogger(__name__)


class FileMonitor(Thread):
    def __init__(self, async_event: Event):
        super().__init__()
        self.async_event = async_event
        self.file_path = Path(EXCEL_FILE)
        self.stop_event = Event()
        self.name = 'MonitorThread'
        self._last_size = 0
# ====================================================================================================
        # Установка потока как демона (завершится при завершении главного потока)
        self.daemon = True


    def get_file_size(self):
        try:
# ==================================================================================
            # Проверка существования файла
            if self.file_path.exists():
                # Возврат размера файла в байтах
                return self.file_path.stat().st_size
            # Возврат -1 если файл не существует
            return -1
        except Exception as e:
            # Логирование ошибки при получении размера файла
            logger.error(f'Ошибка при получении размера файла {EXCEL_FILE}: {e}')
            return -1


    def run(self):
        logger.info(f'Мониторинг файла {EXCEL_FILE} запущен. Интервал {MONITOR_INTERVAL} сек.')
        self._last_size = self.get_file_size()
        while not self.stop_event.is_set():
            try: #==============================================================================
                time.sleep(MONITOR_INTERVAL)
                curr_size = self.get_file_size()
                if curr_size == -1:
                    self._last_size = 0
                    continue
# ==================================================================================
                # Проверка изменения размера файла
                if curr_size != self._last_size:
                    # Игнорирование первого измерения (когда _last_size = 0)
                    if self._last_size > 0:
                        # Определение типа изменения размера
                        if curr_size > self._last_size:
                            logger.info(f'Обнаружены изменения в файле {EXCEL_FILE} (размер увеличился)')
                        elif curr_size < self._last_size:
                            logger.info(f'Обнаружены изменения в файле {EXCEL_FILE} (размер уменьшился)')
                        else:
                            logger.info(f'Обнаружены изменения в файле {EXCEL_FILE}')

                        # Установка события для уведомления основного цикла
                        self.async_event.set()

                    # Обновление последнего размера файла
                    self._last_size = curr_size

            except Exception as e:
                # Логирование ошибки в потоке мониторинга
                logger.error(f'Ошибка в потоке мониторинга: {e}')


    def stop(self):
        logger.info("Остановка мониторинга файлов...")
        self.stop_event.set()
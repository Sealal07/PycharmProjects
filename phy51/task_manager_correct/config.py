
import logging
EXCEL_FILE = 'tasks.xlsx'
LOG_FILE = 'planner.log'
NOTIFY_FILE = 'notification.wav'


MONITOR_INTERVAL = 10

COLUMNS = {
    'TIME': 'Время',
    'TASK': 'Задача',
    'CATEGORY': 'Категория',
    'STATUS': 'Статус'
}


CATEGORIES = ['Работа', 'Учеба', 'Личное', 'Не определена']
STATUS_PENDING = 'Pending'
STATUS_DONE = 'Done'


CATEGORY_KEYWORDS = {
    'Работа': ['отчет', 'созвон', 'клиенту', 'клиент', 'заказ', 'встреча', 'совещание', 'проект', 'план'],
    'Учеба': ['экзамен', 'курс', 'проект', 'домашка', 'домашняя', 'лабораторная', 'лекция', 'семинар', 'учёба'],
    'Личное': ['врач', 'покупки', 'ужин', 'спортзал', 'прогулка', 'отдых', 'кино', 'театр', 'друзья']
}

# =======================ЛОПИСАТЬ!!!!!!!!!!!!!!!!======================

# Функция настройки логирования
def setup_logging():
    # Базовая конфигурация логирования
    logging.basicConfig(
        # Уровень логирования - INFO и выше
        level=logging.INFO,
        # Формат строки логирования
        # %(asctime)s - время события
        # %(name)s - имя логгера
        # %(levelname)s - уровень важности
        # %(threadName)s - имя потока
        # %(message)s - сообщение
        format='%(asctime)s - %(name)s - %(levelname)s - %(threadName)s - %(message)s',
        # Обработчики логирования
        handlers=[
            # Обработчик для записи в файл
            logging.FileHandler(LOG_FILE, mode='a', encoding='utf-8'),
            # Обработчик для вывода в консоль
            logging.StreamHandler()
        ]
    )
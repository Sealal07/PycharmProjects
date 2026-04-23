import json
from xml.etree import ElementTree as ET
from abc import ABC, abstractmethod

#Единый Целевой Интерфейс (Target)
class DataSource(ABC):
    '''Единый целевой интерфейс, который ожидает наша система отчетов.
        Все Адаптеры должны его реализовывать.'''


    @abstractmethod
    def get_report_data(self, fields: list)->list[dict]:
        '''Возвращает список словарей в унифицированном формате:
        [{'id': ..., 'name': ..., 'value': ..., 'date': ...}, ...]'''
        pass

#Несовместимые Сторонние Сервисы (Adaptees)
# Сервис 1: Старый XML ---
class LegacyXmlService:
    '''Имитирует старый сервис, возвращающий данные в формате XML'''
    def fetch_old_data(self)->str:
        '''Возвращает строку XML с устаревшими именами полей'''
        print('LegacyXmlService')
        '''Пример данных с устаревшими именами полей'''
        xml_data = """
        <records>
            <record>
                <record_id>1001</record_id>
                <client_name>Иванов И.</client_name>
                <amount_val>4500.50</amount_val>
                <trans_date>2023-10-01</trans_date>
            </record>
            <record>
                <record_id>1002</record_id>
                <client_name>Петров П.</client_name>
                <amount_val>12000.00</amount_val>
                <trans_date>2023-10-05</trans_date>
            </record>
        </records>
        """
        return xml_data

# Сервис 2: Современный JSON API
class ModernJsonAPI:
    '''Имитирует современный API, возвращающий данные в формате JSON'''
    def get_current_metrics(self)->str:
        '''Возвращает строку JSON с современными именами полей'''
        print('ModernJsonAPI')
        # Пример данных с другими именами полей
        json_data = [
            {
                "entity_uuid": "e9a0f4b3",
                "user_handle": "sidorov_v",
                "metric_total": 77.8,
                "timestamp": "2023-11-10T14:30:00"
            },
            {
                "entity_uuid": "c2d1e0a9",
                "user_handle": "kozyrev_m",
                "metric_total": 150.1,
                "timestamp": "2023-11-10T15:00:00"
            }
        ]
        return json.dumps(json_data)

# Сервис 3: Локальная Библиотека Файлов
class LocalFileReader:
    '''Имитирует локальную библиотеку, возвращающую список словарей'''
    def read_records(self)->list[dict]:
        '''Возвращает список словарей с уникальными именами полей'''
        print('LocalFileReader')
        # Пример данных
        return [{
                "record_identifier": 500,
                "full_name": "ООО Ромашка",
                "count": 25,
                "creation_time": "2023-01-15 08:00:00"
            }]

#Классы Адаптеров (Adapters)

# Адаптер для XML-сервиса
class LegacyXmlAdapter(DataSource):
    '''Адаптер для LegacyXmlService.
    Приводит XML-данные к целевому интерфейсу DataSource'''
    def __init__(self, adaptee: LegacyXmlService):
        '''Содержит экземпляр соответствующего Несовместимого Сервиса (Adaptee)'''
        self._adaptee = adaptee

    def get_report_data(self, fields: list)->list[dict]:
        '''Вызывает специфический метод Adaptee'''
        xml_string = self._adaptee.fetch_old_data()
        #Выполняет преобразование данных (парсинг XML и переименование)
        root = ET.fromstring(xml_string)
        unified_data = []
        # Соответствие полей: Старое - Унифицированное
        field_map = {
            'record_id': 'id',
            'client_name': 'name',
            'amount_val': 'value',
            'trans_date': 'date',
        }
        for rec_el in root.findall('record'):
            record = {}
            # Перебираем все возможные старые поля и переименовываем их
            for old_field, new_field in field_map.items():
                element = rec_el.find(old_field)
                if element is not None:
                    # Приводим amount_val к float, остальные в строку
                    value = float(element.text) if new_field == 'value' else element.text
                    record[new_field] = value
            # Добавляем в унифицированный список
            if record:
                unified_data.append(record)
        print('XML успешно преобразован')
        return unified_data

# Адаптер для JSON API
class ModernJsonAdapter(DataSource):
    def __init__(self, adaptee: ModernJsonAPI):
        self._adaptee = adaptee

    def get_report_data(self, fields: list)->list[dict]:
        json_string = self._adaptee.get_current_metrics()
        raw_data = json.loads(json_string)
        unified_data = []
        field_map = {
            'entity_uuid': 'id',
            'user_handle': 'name',
            'metric_total': 'value',
            'timestamp': 'date'
        }
        for record in raw_data:
            new_record ={}
            for old_field, new_field in field_map.items():
                if old_field in record:
                    new_record[new_field] = record[old_field]
            unified_data.append(new_record)
        print('JSON. успешно преобразовано')
        return unified_data

class LocalFileAdapter(DataSource):
    def __init__(self, adaptee: LocalFileReader):
        self._adaptee = adaptee

    def get_report_data(self, fields: list) -> list[dict]:
        data = self._adaptee.read_records()
        unified_data = []
        field_map = {
            'record_identifier': 'id',
            'full_name': 'name',
            'count': 'value',
            'creation_time': 'date'
        }
        for record in data:
            new_record = {}
            for old_field, new_field in field_map.items():
                if old_field in record:
                    new_record[new_field] = record[old_field]
            unified_data.append(new_record)
        print('Local. успешно преобразовано')
        return unified_data

#Клиентский Код (Reporting System)
class ReportingSystem:
    '''Система Отчетов (Клиент), которая работает только с интерфейсом DataSource.
    Она не знает, что на самом деле использует Адаптер'''
    @staticmethod
    def generate_report(data_source: DataSource)->None:
        '''Получает данные через унифицированный интерфейс и выводит отчет'''
        print('генерация отчета')
        # Клиентский код вызывает унифицированный метод
        # Ему не важно, что происходит внутри Адаптера
        report_data = data_source.get_report_data(
            fields=['id', 'name', 'value', 'date'])
        if not report_data:
            print('отчет пуст')
            return
        print('унифицированный формат данных')
        for item in report_data:
            print(f' ID: {item.get('id', 'N/A')}, '
                  f' Name: {item.get("name", 'N/A')},'
                  f' Value: {item.get("value", 'N/A')}, '
                  f' Date: {item.get("date", 'N/A')}')

# Демонстрация
if __name__ == '__main__':
    print('демонстрация')
    legacy_service = LegacyXmlService()
    xml = LegacyXmlAdapter(legacy_service)
    ReportingSystem.generate_report(xml)

    modern_api = ModernJsonAPI()
    json_a = ModernJsonAdapter(modern_api)
    ReportingSystem.generate_report(json_a)

    local_file = LocalFileReader()
    local_a = LocalFileAdapter(local_file)
    ReportingSystem.generate_report(local_a)





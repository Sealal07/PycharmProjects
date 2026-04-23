import json
import psycopg2
import re


def sanitize_table_name(name):
    return re.sub(r'[^a-zA-Z0-9_]', '_', name)


def clean_data_value(value):
    if value is None:
        return ''
    elif isinstance(value, str):
        cleaned = value.replace('\x00', '')
        cleaned = re.sub(r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]', '', cleaned)
        return cleaned
    else:
        return str(value)


def create_tables_and_import_data(json_file_path, db_config):
    try:
        conn = psycopg2.connect(**db_config)
        cursor = conn.cursor()


        cursor.execute("SELECT 1 FROM pg_catalog.pg_database WHERE datname = 'test'")
        exists = cursor.fetchone()
        if not exists:
            cursor.execute('CREATE DATABASE test')
            print("База данных 'test' создана")

        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Ошибка при создании базы данных: {e}")
        return


    db_config['database'] = 'test'
    try:
        conn = psycopg2.connect(**db_config)
        cursor = conn.cursor()
    except Exception as e:
        print(f"Ошибка подключения к базе данных: {e}")
        return


    try:
        with open(json_file_path, 'r', encoding='utf-8') as f:
            database_dump = json.load(f)
        print("файл успешно загружен")
    except Exception as e:
        print(f"Ошибка чтения  файла: {e}")
        return


    tables_processed = 0
    records_imported = 0

    for item in database_dump:
        if item.get('type') == 'table':
            original_table_name = item['name']
            table_name = sanitize_table_name(original_table_name)
            data = item.get('data', [])

            print(f"\nОбрабатка таблицы  {original_table_name} -  {table_name}")

            if not data:
                print(f"  Нет данных для импорта")
                continue


            first_record = data[0]
            columns = list(first_record.keys())

            print(f"  - Колонки: {columns}")
            print(f"  - Записей: {len(data)}")


            create_columns = []
            for col in columns:
                sanitized_col = sanitize_table_name(col)
                create_columns.append(f'"{sanitized_col}" TEXT')

            create_table_sql = f'''
            DROP TABLE IF EXISTS "{table_name}";
            CREATE TABLE "{table_name}" (
                {', '.join(create_columns)}
            );
            '''

            try:
                cursor.execute(create_table_sql)
                print(f"  - Таблица создана успешно")
            except Exception as e:
                print(f"  - Ошибка при создании таблицы: {e}")
                continue


            if data:
                sanitized_columns = [sanitize_table_name(col) for col in columns]
                columns_str = ', '.join([f'"{col}"' for col in sanitized_columns])
                placeholders = ', '.join(['%s'] * len(columns))

                insert_sql = f'INSERT INTO "{table_name}" ({columns_str}) VALUES ({placeholders})'

                successful_records = 0
                failed_records = 0

                for i, record in enumerate(data):
                    try:
                        values = [clean_data_value(record.get(col)) for col in columns]
                        cursor.execute(insert_sql, values)
                        successful_records += 1

                    except Exception as e:
                        failed_records += 1
                        print(f"  - Ошибка в записи {i}: {e}")
                        continue

                if failed_records > 0:
                    print(f"  -  {failed_records} записей пропущено из-за ошибок")

                records_count = successful_records
                records_imported += records_count
                print(f"  - Успешно импортировано {records_count} записей")
                tables_processed += 1

    conn.commit()
    cursor.close()
    conn.close()

    print(f"Обработано таблиц: {tables_processed}")
    print(f"Импортировано записей: {records_imported}")
    print("Импорт завершен ")



db_config = {
    'host': 'localhost',
    'user': 'postgres',
    'password': '1234',
    'port': '5432'
}


create_tables_and_import_data('test.json', db_config)
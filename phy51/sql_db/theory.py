

# import sqlite3

# conn = sqlite3.connect('test.db')
# cursor = conn.cursor()
#
# cursor.execute('''
#     create table if not exists users(
#         id integer primary key autoincrement,
#         username text not null unique,
#         password text not null,
#         email text)
# ''')
# # data = {'username': 'Kate',
# #         'password': '1234',
# #         'email': 'k@g.com'}
#
# # cursor.execute('''
# #     insert into users(username, password, email)
# #     values (?, ?, ?)
# # ''',
# # (data['username'], data['password'], data['email']))
#
# data = [('Alice', '123', 'a@g.com'),
#         ('Bob', '234', 'b@.com')]
#
# cursor.executemany('''
#     insert into users(username, password, email)
#     values (?, ?, ?)
# ''', data)
# # is_active 0/1
# cursor.execute('''
#     delete from users where is_active = 0
# ''')
# # executescript()
#
# conn.commit()
#
# users = cursor.execute('select * from users')
# print(users.fetchall())
# # fetchall(), fetchone()
# cursor.close()
# conn.close()

import sqlite3
from datetime import datetime, timedelta

DATABASE = 'users.db'
def create_table():
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        cursor.execute('''
        create table if not exists users(
        CustomerID integer primary key autoincrement,
        FirstName text,
        LastName text,
        email text, 
        phone text,
        RegistrationDate text,
        IsActive INTEGER default 1)
        ''')
        conn.commit()
        print('Таблица users создалась')

def insert_user(data):
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        cursor.executemany('''
        insert into users(FirstName,LastName,email, phone,RegistrationDate)
        values (?, ?, ?, ?, ?)
        ''', data)
        conn.commit()
        print('данные успешно вставлены')

def get_not_active()->list[tuple]:
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        days_ago = datetime.now() - timedelta(days=30)
        cursor.execute('''
            select * from users
            where RegistrationDate < ? and 
            isActive = 0
        ''', (days_ago.strftime('%Y-%m-%d'),))
        return cursor.fetchall()

def update_user(customerId, status):
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        cursor.execute('''
        update users set isActive = ? 
        where CustomerID = ?
        ''', (status, customerId))
        conn.commit()

def delete_user():
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        days_ago = datetime.now() - timedelta(days=60)
        cursor.execute('''
            delete from users
            where RegistrationDate < ? and 
            isActive = 0 
        ''', (days_ago.strftime('%Y-%m-%d'),))
#    %Y-%m-%d %H:%M:%S
        conn.commit()



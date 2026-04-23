# Thread (потоки)

# I/O-bound tasks
# CPU-bound tasks (численные расчеты)

import threading
import time


 
def print_num():
    for i in range(10):
        print(f'\nnum {i}')
        time.sleep(0.5)

# thread = threading.Thread(target=print_num)
# thread.start()
# print('поток запущен')
# thread.join() #дожидается завершения
# print('поток завершен')

# Гонка данных race condition()

counter = 0
lock = threading.Lock() # для синхронизацияя
def increment():
    global counter
    for i in range(100000):
        with lock: #блокируем доступ к переменной
            counter += 1
#         чтение значения
#         увеличение значения на 1
#         запись нового значения

threads = [threading.Thread(target=increment) for _ in range(5)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
# print(f'counter: {counter}') #500000
# Синхронизация   Lock

import queue
# класс Queue (потокобезопасный)
def worker(q):
    while not q.empty(): # пока в очереди есть задача
        task = q.get() # извлекаем задачу из очереди
        print(f'processing {task}')
        time.sleep(1) #имитация выполнения задачи
        q.task_done() #сообщаем о выполнении задачи

q = queue.Queue()
for i in range(10):
    q.put(f'task {i}') #добавление в очередь

threads = [threading.Thread(target=worker, args=(q,)) for _ in range(3)]
for thread in threads:
    thread.start()
q.join() #блокируем основной поток, пока очередь не опустеет
print('all tasks are processed')

# GIL

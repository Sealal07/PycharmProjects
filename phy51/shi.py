import asyncio
import threading
import time 
import random 
import msvcrt
import os 

FIELD_WIDTH = 80
FIELD_HEIGHT = 20 
ROW_SHIP = FIELD_HEIGHT - 1 #индекс 
SCORE_TO_WIN = 100 

class Game:
    '''Хранит и управляет состоянием игрового поля и объектов'''
    def __init__(self):
        self.ship_x = FIELD_WIDTH // 2 
        self.asteroids = set() #позиции астероидов
        self.bullet = set() #позиции снарядов 
        self.score = 0
        self.win = False 
        self.is_running = True
    
    def add_bullet(self, x, y):
        '''создает новый снаряд над кораблем'''
        self.bullet.add((x, y))
    
    def add_asteroid(self, x, y):
        '''создает новый астероид'''
        self.asteroids.add((x, y))

    def move_ship(self, direction):
        '''двигает корабль влево и вправо'''
        if direction == 'LEFT':
            self.ship_x = (self.ship_x - 1) % FIELD_WIDTH
        elif direction == 'RIGHT':
            self.ship_x = (self.ship_x + 1) % FIELD_WIDTH

class InputThread(threading.Thread):
    '''поток для считывания пользовательского ввода'''
    def __init__(self, command_queue):
        super().__init__()
        self.command_queue = command_queue 
        self._running = True
#   ==========================================================================
        self.daemon = True  # Поток-демон для автоматического завершения
    
    def run(self):
        '''основной цикл потока ввода'''
        while self._running:
# =================================================
            if msvcrt.kbhit():
                try:
                    key = msvcrt.getch().decode('cp866', errors='ignore').upper()
                except:
                    try:
                        key = msvcrt.getch().decode('utf-8', errors='ignore').upper()
                    except:
                        key = msvcrt.getch().upper()
                
                command = None 
                if key in ('A', 'Ф'):
                    command = 'LEFT'
                elif key in ('D', 'В'):
                    command = 'RIGHT'
                elif key == ' ':
                    command = 'FIRE'
                elif key in ('Q', 'Й'):
                    command = 'QUIT'
                
                if command:
                    # Прямая отправка в очередь через потокобезопасный метод
# ========================================================================
                    try:
                        self.command_queue.put_nowait(command)
                    except:
                        pass  # Игнорируем переполнение очереди
            
            time.sleep(0.01) #чтобы избежать 100% загрузки
    
    def stop(self):
        self._running = False 


# асинхронные корутины (задачи)
async def input_handle(game, command_queue): 
    while game.is_running:
# ==============================================
        try:
            # Неблокирующее получение команды из очереди
            command = command_queue.get_nowait()
        except asyncio.QueueEmpty:
            await asyncio.sleep(0.01)
            continue
#     ==============================================
        if command == 'LEFT' or command == 'RIGHT':
            game.move_ship(command)
        elif command == 'FIRE':
            game.add_bullet(game.ship_x, ROW_SHIP-1)
        elif command == 'QUIT':
            game.is_running = False

# =======================================================
async def move_bullets(game):
    '''Отдельная корутина для движения всех снарядов'''
    while game.is_running:
        bullets_to_move = list(game.bullet)
        bullets_to_remove = set()
        bullets_to_add = set()
        
        for x, y in bullets_to_move:
            new_y = y - 1  # Движение вверх
            if new_y >= 0:
                bullets_to_remove.add((x, y))
                bullets_to_add.add((x, new_y))
            else:
                bullets_to_remove.add((x, y))
        
        # Обновляем множества снарядов
        game.bullet -= bullets_to_remove
        game.bullet.update(bullets_to_add)
        
        await asyncio.sleep(0.08)  # Задержка движения снарядов

async def move_asteroids(game):
    '''Отдельная корутина для движения всех астероидов'''
    while game.is_running:
        asteroids_to_move = list(game.asteroids)
        asteroids_to_remove = set()
        asteroids_to_add = set()
        
        for x, y in asteroids_to_move:
            new_y = y + 1  # Движение вниз
            if new_y < FIELD_HEIGHT:
                asteroids_to_remove.add((x, y))
                asteroids_to_add.add((x, new_y))
            else:
                asteroids_to_remove.add((x, y))
                # Если астероид достиг нижней границы - игра окончена
                if new_y >= ROW_SHIP:
                    game.is_running = False
        
        # Обновляем множества астероидов
        game.asteroids -= asteroids_to_remove
        game.asteroids.update(asteroids_to_add)
        
        await asyncio.sleep(0.5)  # Задержка движения астероидов

async def generate_asteroids(game):
    ASTEROID_DELAY = 1.0  # между появлением новых астероидов
    #====================================
    while game.is_running:
        x = random.randrange(0, FIELD_WIDTH)
        game.add_asteroid(x, 0)
        await asyncio.sleep(ASTEROID_DELAY)

async def draw_field(game):
    '''отрисовывает поле, проверяет коллизии'''
    DRAW_DELAY = 0.05  # задержка между кадрами
    # ====================================
    while game.is_running:
        # ====================================
        # Очистка экрана для Windows
        os.system('cls')
        
        # Проверка коллизий снарядов с астероидами
        bullets_to_remove = set()
        asteroids_to_remove = set()
        
        for bullet in list(game.bullet):
            for asteroid in list(game.asteroids):
                if bullet == asteroid:
                    bullets_to_remove.add(bullet)
                    asteroids_to_remove.add(asteroid)
                    game.score += 10
        
        game.bullet -= bullets_to_remove
        game.asteroids -= asteroids_to_remove
        
        # Проверка столкновения корабля с астероидом
        ship_collision = False
        for ax, ay in game.asteroids:
            if ay == ROW_SHIP and ax == game.ship_x:
                ship_collision = True
                break
        
        if ship_collision:
            game.is_running = False
            break
            
        if game.score >= SCORE_TO_WIN:
            game.is_running = False
            game.win = True
            break
# ==========================================================================
# ==========================================================================
        # Отрисовка игрового поля
        field = []
        for row in range(FIELD_HEIGHT):
            line = []
            for col in range(FIELD_WIDTH):
                if row == ROW_SHIP and col == game.ship_x:
                    line.append('^')  # Корабль
                elif (col, row) in game.asteroids:
                    line.append('*')  # Астероид
                elif (col, row) in game.bullet:
                    line.append('!')  # Снаряд
                else:
                    line.append(' ')  # Пустое пространство
            field.append(''.join(line))
        
        # Вывод поля и счета
        print("\n".join(field))
        print(f"Счет: {game.score} | Цель: {SCORE_TO_WIN}")
        print("Управление: A/Ф - влево, D/В - вправо, Пробел - выстрел, Q/Й - выход")
        print(f"Корабль: {game.ship_x}, Астероидов: {len(game.asteroids)}, Снарядов: {len(game.bullet)}")
        
        await asyncio.sleep(DRAW_DELAY)

async def main():
    # Инициализация игры
    game = Game()
    command_queue = asyncio.Queue()
    
    # Запуск потока ввода
    input_thread = InputThread(command_queue)
    input_thread.start()
    
    try:
        # Запуск асинхронных задач
        tasks = [
            asyncio.create_task(input_handle(game, command_queue)),
            asyncio.create_task(generate_asteroids(game)),
            asyncio.create_task(move_asteroids(game)),
            asyncio.create_task(move_bullets(game)),
            asyncio.create_task(draw_field(game))
        ]
        
        # Ожидание завершения игры
        while game.is_running:
            await asyncio.sleep(0.1)
        
        # Отмена всех задач
        for task in tasks:
            task.cancel()
        
        # Ожидание отмены задач
        await asyncio.gather(*tasks, return_exceptions=True)
        
    except KeyboardInterrupt:
        game.is_running = False
    finally:
        # Остановка потока ввода
        input_thread.stop()
        input_thread.join(timeout=1)
    
    # Вывод результата игры
    os.system('cls')
    if game.win:
        print(f"═" * 50)
        print(f"   ПОБЕДА! Вы набрали {game.score} очков!")
        print(f"═" * 50)
    else:
        print(f"═" * 50)
        print(f"   ИГРА ОКОНЧЕНА. Ваш счет: {game.score}")
        print(f"═" * 50)
    print("\nСпасибо за игру!")
    time.sleep(2)

if __name__ == "__main__":
    # Для Windows важно использовать правильную политику событий
    if os.name == 'nt':
        asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
    
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nИгра завершена пользователем.")
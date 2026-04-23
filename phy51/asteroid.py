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
    
    def add_bullets(self, x, y):
        '''создает новый снаряд над кораблем'''
        self.bullet.add((x, y))
    
    def add_asteroids(self, x, y):
        '''создает новый астероид'''
        self.asteroids.add((x, y))

    def move_ship(self, direction):
        '''двигает корабль влево и вправо'''
        if direction == 'LEFT':
            # self.ship_x = max(0, self.ship_x-1)
            if self.ship_x < 0:
                self.ship_x = FIELD_WIDTH-1
            self.ship_x -= 1
        elif direction == 'RIGHT':
            #self.ship_x = min(FIELD_WIDTH-1, self.ship_x+1)
            if self.ship_x > FIELD_WIDTH-1:
                self.ship_x = 0
            self.ship_x += 1

class InputThread(threading.Thread):
    '''поток для считывания пользовательского ввода'''
    def __init__(self, command_queue):
        super().__init__()
        self.command_queue = command_queue 
        self._running = True #для управления циклом потока
    
    def run(self):
        '''основной цикл потока ввода'''
        while self._running: 
            if msvcrt.kbhit():
                key = msvcrt.getch().upper()#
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
                    asyncio.run_coroutine_threadsafe(self.command_queue.put(command), asyncio.get_event_loop())

                    
        time.sleep(0.01) #чтобы избежать 100% загрузки
    
    def stop(self):
        self._running = False 


# ассинхронные корутины (задачи)
async def input_handle(game, command_queue): 
    while game.is_running:
        command = await command_queue.get()
        if command == 'LEFT' or command == 'RIGHT':
            game.move_ship(command)
        elif command == 'FIRE':
            game.add_bullet(game.ship_x, ROW_SHIP-1)
        elif command == 'QUIT':
            game.is_running = False #
        command_queue.task_done()#сообщаем очереди что элемент обработан  

async def move_object(game, obj_type, initial_pos, delay): #
    x, y = initial_pos
    if obj_type == 'bullet':
        game.bullet.add((x, y))
        direction = -1 
    elif obj_type == 'asteroid':
        game.asteroid.add((x, y))
        direction = 1
    else:
        return
    while game.is_running and 0 <= y < FIELD_HEIGHT:
        await asyncio.sleep(delay)
        new_y = y + direction
        old_pos = (x, y)
        new_pos = (x, new_y)
        # обновляем множества
        if obj_type == 'asteroid':
            game.asteroids.discard(old_pos)
            if 0 <= new_y < FIELD_HEIGHT:
                game.asteroids.add(new_pos)
        elif obj_type == 'bullet':
            game.bullet.discard(old_pos)
            if 0 <= new_y < FIELD_HEIGHT:
                game.bullet.add(new_pos)
        
        y = new_y #обновляем текущую координату
        if obj_type == 'asteroid' and y >= FIELD_HEIGHT:
            game.is_running = False
            break

async def generate_asteroids(game):
    ASTEROID_DELAY = 1.0 #между появлением новых астероидов
    ASTEROID_MOVE_DELAY = 0.5 #задержка для движения одного аст

    while game.is_running:
        x = random.randrange(0, FIELD_WIDTH)
        y = 0
        asyncio.create_task(move_object(game, 'asteroid', (x, y), ASTEROID_MOVE_DELAY))
        await asyncio.sleep(ASTEROID_DELAY) 

async def draw_field(game):
    '''отрисовывает поле, проверяет коллизии'''
    DRAW_DELAY = 0.05 #задержка между кадрами 20 в сек
    BULLET_MOVE_DELAY = 0.08 #задержка движения снаряда
#
    while game.is_running: 
        # 1.проверка коллизий и обновление счета
        bullet_to_remove = set()
        asteroid_to_remove = set() 
        for bx, by in game.bullet:
            for ax, ay in game.asteroids:
                if bx == ax and by == ay:
                    bullet_to_remove.add((bx, by))
                    asteroid_to_remove.add((ax, ay))
                    game.score += 10
                    break
        game.bullet -= bullet_to_remove
        game.asteroids -= asteroid_to_remove

        ship_collision = False #флаг столкновения корабля
        for ax, ay in game.asteroids:
            if ay == ROW_SHIP and ax == game.ship_x:
                ship_collision = True 
                break    

        if ship_collision:
            game.is_running = False 
        elif game.score >= SCORE_TO_WIN:
            game.is_running = False 
            game.win = True



import os

def clear_console():
    os.system('cls' if os.name =='nt' else 'clear')

WALL = '#'
PLAYER = 'P'
EXIT = 'E'
PATH = ' '
player_pos = (1, 1)
exit_pos = (7, 8)

def print_maze(maze, pl_pos, exit_pos):
    for y, row in enumerate(maze):
        for x, cell in enumerate(row):
            if (y, x) == pl_pos:
                print(PLAYER, end='')
            elif (y, x) == exit_pos:
                print(EXIT, end='')
            else:
                print(cell, end='')
        print()

def get_new_position(pl_pos, move):
    #рассчитывает новые координаты игрока на основе ввода
    y, x = pl_pos
    if move in ('W','w'):
        return (y - 1, x)
    elif move in ('S','s'):
        return (y + 1, x)
    elif move in ('A','a'):
        return (y, x - 1)
    elif move in ('D','d'):
        return (y, x + 1)
    else:
        return (y, x)

def is_move_valid(maze, new_pos):
    #проверяет, можно ли сделать ход в новую позицию
    y, x = new_pos
    # проверяет границы лабиринта
    if 0 <= y < len(maze) and 0 <= x < len(maze[0]):
        # проверяет не стена ли это
        if maze[y][x] != 'E':
            return True
    return False

def game_loop():
    maze = [
        ['#' for i in range(10)],
        ['#', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' ', '#'],
        ['#', ' ', '#', ' ', '#', ' ', '#', '#', ' ', '#'],
        ['#', ' ', '#', ' ', ' ', ' ', '#', ' ', ' ', '#'],
        ['#', ' ', '#', '#', '#', '#', '#', ' ', '#', '#'],
        ['#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#'],
        ['#', '#', '#', '#', '#', '#', '#', '#', ' ', '#'],
        ['#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#'],
        ['#', ' ', '#', '#', '#', '#', '#', '#', '#', '#'],
        ['#' for j in range(10)]
    ]
    game_active = True
    global player_pos, exit_pos
    while game_active:
        clear_console()
        print_maze(maze, player_pos, exit_pos)
        if player_pos == exit_pos:
            print('Вы нашли выход!')
            game_active = False
            break
        command = input('Введите команду').strip()
        if command.upper() == 'Q':
            print('Выход из игры')
            game_active = False
        elif command.upper() in ('W', 'A', 'S', 'D'):
            new_pos = get_new_position(player_pos, command)
            if is_move_valid(maze, new_pos):
                player_pos = new_pos
            else:
                pass
        else:
            print('неизвестная команда')

game_loop()
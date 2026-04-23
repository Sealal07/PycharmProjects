
import os


def clear_console():
    """Очищает консоль в зависимости от ОС."""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_maze(maze, player_pos, exit_pos):
    """Выводит лабиринт в консоль."""
    for y, row in enumerate(maze):
        for x, cell in enumerate(row):
            if (y, x) == player_pos:
                print('P', end='')
            elif (y, x) == exit_pos:
                print('E', end='')
            else:
                print(cell, end='')
        print()  # Новая строка


def get_new_position(player_pos, move):
    """Рассчитывает новые координаты на основе ввода."""
    y, x = player_pos
    if move == 'W' or move == 'w':
        return (y - 1, x)
    elif move == 'S' or move == 's':
        return (y + 1, x)
    elif move == 'A' or move == 'a':
        return (y, x - 1)
    elif move == 'D' or move == 'd':
        return (y, x + 1)
    else:
        return (y, x)  # На случай, если передана не та команда


def is_move_valid(maze, new_pos):
    """Проверяет, можно ли сделать ход в новую позицию."""
    y, x = new_pos
    # Проверяем границы лабиринта
    if 0 <= y < len(maze) and 0 <= x < len(maze[0]):
        # Проверяем, не стена ли это
        if maze[y][x] != 'E':
            return True
    return False


def main():
    """Главная функция игры."""
    # 2. Инициализация лабиринта
    maze = [
        ['#', '#', '#', '#', '#', '#', '#', '#', '#', '#'],
        ['#', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' ', '#'],
        ['#', ' ', '#', ' ', '#', ' ', '#', '#', ' ', '#'],
        ['#', ' ', '#', ' ', ' ', ' ', '#', ' ', ' ', '#'],
        ['#', ' ', '#', '#', '#', '#', '#', ' ', '#', '#'],
        ['#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#'],
        ['#', '#', '#', '#', '#', '#', '#', '#', ' ', '#'],
        ['#', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', '#'],
        ['#', ' ', '#', '#', '#', '#', '#', '#', '#', '#'],
        ['#', '#', '#', '#', '#', '#', '#', '#', '#', '#']
    ]

    player_pos = (1, 1)  # Стартовая позиция (строка, столбец)
    exit_pos = (7, 8)  # Позиция выхода
    game_active = True

    # 3. Главный игровой цикл
    while game_active:
        # 3.1. Отобразить лабиринт
        clear_console()
        print_maze(maze, player_pos, exit_pos)
        print("\nУправление: WASD - двигаться, Q - выйти из игры")

        # 3.2. Проверить условие победы
        if player_pos == exit_pos:
            print("\n🎉 Поздравляем! Вы нашли выход! 🎉")
            game_active = False
            break

        # 3.3. Получить команду от пользователя
        command = input("\nВведите команду: ").strip()

        # 3.4. Обработать команду
        if command.upper() == 'Q':
            print("Выход из игры...")
            game_active = False
        elif command.upper() in ('W', 'A', 'S', 'D'):
            new_pos = get_new_position(player_pos, command)
            if is_move_valid(maze, new_pos):
                player_pos = new_pos  # Обновляем позицию
            else:
                # Можно добавить звук или короткое сообщение
                # input("Туда нельзя! Нажмите Enter...")
                pass  # Игнорируем неверный ход
        else:
            print(f"Неизвестная команда: '{command}'. Используйте WASD или Q.")
            # input("Нажмите Enter, чтобы продолжить...")

    # 6. Конец программы
    print("\nСпасибо за игру! До свидания!")


if __name__ == "__main__":
    main()
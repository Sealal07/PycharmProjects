def initial_board():
    return [[' ' for _ in range(3)] for _ in range(3)]


def print_board(board):
    print('\n  1 2 3')
    print('  ------')
    for i, row in enumerate(board):
        print(f'{i + 1}|{"|".join(row)}|')
        print('  ------')
    print()


def check_win(board, player):
    # Проверка строк
    for i in range(3):
        win_row = True
        for j in range(3):
            if board[i][j] != player:
                win_row = False
                break
        if win_row:
            return True

    # Проверка столбцов
    for j in range(3):
        win_col = True
        for i in range(3):
            if board[i][j] != player:
                win_col = False
                break
        if win_col:
            return True

    # Проверка главной диагонали
    win_diag1 = True
    for i in range(3):
        if board[i][i] != player:
            win_diag1 = False
            break
    if win_diag1:
        return True

    # Проверка побочной диагонали
    win_diag2 = True
    for i in range(3):
        if board[i][2 - i] != player:
            win_diag2 = False
            break
    if win_diag2:
        return True

    return False


def check_draw(board):
    for row in board:
        for cell in row:
            if cell == ' ':
                return False
    return True


def player_move(board, player):
    while True:
        prompt = f'Игрок {player} введите ход (x y): '
        try:
            x, y = input(prompt).split()
            x, y = int(x), int(y)
            if not (1 <= x <= 3 and 1 <= y <= 3):
                print('Ошибка! Координаты должны быть от 1 до 3. Попробуйте снова.')
            elif board[x - 1][y - 1] != ' ':
                print('Клетка уже занята!')
            else:
                return x, y
        except ValueError:
            print('Ошибка! Введите два числа через пробел.')


def play_game():
    board = initial_board()
    current_player = 'X'
    game_is_running = True
    print_board(board)

    while game_is_running:
        x, y = player_move(board, current_player)
        board[x - 1][y - 1] = current_player
        print_board(board)

        if check_win(board, current_player):
            print(f'Игрок {current_player} победил!')
            game_is_running = False
        elif check_draw(board):
            print('Ничья!')
            game_is_running = False
        else:
            current_player = '0' if current_player == 'X' else 'X'


play_game()
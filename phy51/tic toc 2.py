def initialize_board():
    return [[' ' for i in range(3)] for j in range(3)]
# print(initialize_board())

def print_board(board):
    print('\n  1 2 3')
    print(' ------')
    for i, row in enumerate(board):
        print(f'{i+1}|{'|'.join(row)}|')
        print(' ------')
    print()

# [[' ', ' ', ' '], [' ', ' ', ' '], [' ', ' ', ' ']]
def check_cell(board):
    '''проверка на пустоту клетки'''
    for row in board: # row = [' ', ' ', ' ']
        for cell in row: # cell=' '
            if cell == ' ':
                return False
    return True

def check_win(board, player):
    #проверка строк
    for x in range(3): # x = [' ', ' ', ' ']
        win = True
        for y in range(3): # y=' '
            if board[x][y] != player:
                win= False
                break
        if win:
            return True
   # [0][0]   [1][1]   [2][2]
    # [[' ', ' ', ' '], [' ', ' ', ' '], [' ', ' ', ' ']]
    #проверка столбцов
    for y in range(3):
        win = True
        for x in range(3):
            if board[x][y] != player:
                win = False
                break
        if win:
            return True

    # проверка диагоналей
    win = True
    for i in range(3):
        if board[i][i] != player:
            win = False
            break
    if win:
        return True

# [[' ', ' ', ' '], [' ', ' ', ' '], [' ', ' ', ' ']]
#     [0][2] [1][1] [2][0]
    win = True
    for i in range(3):
        if board[i][2-i] != player:
            win = False
            break
    if win:
        return True

    return False

def player_move(board, player):
    while True:
        choice = input('Выберите клетку (x y)') # '2 0'
        x, y = choice.split()
        x, y = int(x), int(y)
        if not (1 <= x <= 3 and 1 <= y <= 3):
            print('Попробуйте снова (координаты вне диапазона)')
        elif board[x-1][y-1] != ' ':
            print('Клетка уже занята')
        else:
            return x, y

def game_loop():
    board = initialize_board()
    current_player = 'X'
    game_is_running = True  # идет игра или нет
    print_board(board)
    while game_is_running:
        x, y = player_move(board, current_player)
        board[x-1][y-1] = current_player
        print_board(board)
        if check_win(board, current_player):
            print(f'Игрок {current_player} победил!')
            game_is_running = False
        elif check_cell(board):
            print('Ничья')
            game_is_running = False
        else:
            current_player = '0' if current_player == 'X' else 'X'

game_loop()


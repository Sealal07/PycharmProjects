maze = [
    ["#", ".", "#", "#", ".", "E"],
    [".", ".", "#", ".", ".", "#"],
    [".", "#", "#", ".", "#", "#"],
    [".", ".", ".", ".", "#", "."],
    [".", "#", ".", ".", ".", "."],
    [".", "#", "#", "#", ".", "#"]
]
player_x = 0
player_y = 5
exit_x = 5
exit_y = 0
maze[player_y][player_x] = "P"

def show_maze(maze):
    for line in maze:
        print(" ".join(line))
    print("список команд:\n- вверх\n- вниз\n- вправо\n- влево\n- выход")

def move(action, maze, player_y, player_x):
    if action == "вверх":
        if player_y-1 >= 0:
            if maze[player_y-1][player_x] != "#":
                maze[player_y-1][player_x] = "P"
                maze[player_y][player_x] = "."
                player_y -= 1
                print(player_y)
            else:
                print("попытка пройти в стену")
        else:
            print("выход за рамки лабиринта")
    elif action == "вниз":
        if player_y+1 < 6:
            if maze[player_y+1][player_x] != "#":
                maze[player_y+1][player_x] = "P"
                maze[player_y][player_x] = "."
                player_y += 1
            else:
                print("попытка пройти в стену")
        else:
            print("выход за рамки лабиринта")
    elif action == "вправо":
        if player_x+1 <= 6:
            if maze[player_y][player_x+1] != "#":
                maze[player_y][player_x+1] = "P"
                maze[player_y][player_x] = "."
                player_x += 1
            else:
                print("попытка пройти в стену")
        else:
            print("выход за рамки лабиринта")
    elif action == "влево":
        if player_x-1 >= 0:
            if maze[player_y][player_x-1] != "#":
                maze[player_y][player_x-1] = "P"
                maze[player_y][player_x] = "."
                player_x -= 1
            else:
                print("попытка пройти в стену")
        else:
            print("выход за рамки лабиринта")
    else:
        print("невалидное действие")
    print(f"{player_x}, {player_y}")
    return player_x, player_y

# игровой цикл
while True:
    show_maze(maze)
    choice = input("введите действие: ")
    if choice == "выход":
        break
    else:
        move(choice, maze, player_y, player_x)
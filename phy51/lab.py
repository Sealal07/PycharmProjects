import random
#UTILS
def UTLRand(r):
    return random.randint(0, r)
def UTLSymWall():
    return "#"
def UTLSymFire():
    return "!"
def UTLSymPlr():
    return "P"
def UTLSymExit():
    return "E"
def UTLSymSpace():
    return "."
def UTLSymCoin():
    return 'C'
def UTLList2Sub(l1, l2):
    return [l1[0] - l2[0], l1[1] - l2[1]]
def UTLList2Add(l1, l2):
    return [l1[0] + l2[0], l1[1] + l2[1]]
def UTLVecFromRand2(r):
    vec = [0, 0]
    if r == 0:
        vec = [0, -1]
    elif r == 1:
        vec = [1, 0]
    return vec
def UTLVecFromRand(r):
    vec = [0, 0]
    if r == 0:
        vec = [-1, 0]
    elif r == 3:
        vec = [1, 0]
    elif r == 2:
        vec = [0, 1]
    elif r == 1:
        vec = [0, -1]
    return vec
#

#CONST
WIDTH = 17
HEIGHT = 10
#

g_Field = []
g_EndPos = []

#GENERATE ARRAY
for y in range(HEIGHT):
    g_Field.append([])
    for x in range(WIDTH):
        if y % 2 != 0 and x % 2 != 0:
            g_Field[y].append(UTLSymSpace())
        else:
            g_Field[y].append(UTLSymWall())
def GetSymbol(x, y):
    if y < HEIGHT and x < WIDTH and y >= 0 and x >= 0:
        return g_Field[y][x]
    else:
        return 0
def SetSymbol(x, y, symbol):
    if y < HEIGHT and x < WIDTH and y >= 0 and x >= 0:
        g_Field[y][x] = symbol
    else:
        return 0
def PrintField(playerPos):
    for y in range(HEIGHT):
        s = ""
        for x in range(WIDTH):
            if x == playerPos[0] and y == playerPos[1]:
                s += UTLSymPlr()
            else:
                s += GetSymbol(x, y)
        print(s)
#ГЕНЕРАЦИЯ ЛАБИРИНТА
#ОСНОВНАЯ ИДЕЯ:
#               НАЧИНАЕМ С ВЕРХНЕГО ЛЕВОГО УГЛА
#               ЧИСЛО от 0 до 3
#               0 - влево 1 - вправо 2 - вверх 3 - вниз
#               если число от 0 до 10, если число == 4, то g_EndPos = [x, y]
def GenerateWay(pos, history = []):
    if GetSymbol(pos[0], pos[1]) == 0:
        return history
    if pos == [0, 0]:
        for x in range(WIDTH):
            SetSymbol(x, 0, UTLSymSpace())

    for y in range(HEIGHT):
        if y % 2 != 0:
            continue
        for x in range(WIDTH):
            if x % 2 != 0:
                continue
            #move
            r = UTLRand(1)
            vec = UTLVecFromRand2(r)
            p = UTLList2Add(vec, [x, y])
            SetSymbol(p[0], p[1], UTLSymSpace())
        pass


def GenerateLabirint(x, y):
    his = []
    for i in range(2):
        his = GenerateWay([x, y], his)
def GenExit(x, y, u, his):
    a = GetSymbol(x, y)
    if x >= WIDTH or y >= HEIGHT or GetSymbol(x, y) != '.':
        return [u, his]
    n = his.copy()
    n.append([x, y])
    if random.randint(0, 100) == 5:
        SetSymbol(x, y, UTLSymCoin())
    if random.randint(0, 300) == 5:
        SetSymbol(x, y, UTLSymFire())
    i1 = GenExit(x+1, y, u+1, n.copy())
    i2 = GenExit(x, y+1, u+1, n.copy())
    if i1[0] >= i2[0]:
        return i1
    return i2

    ######################

def BestHod():
    with open('r.sav', 'r', encoding='utf-8') as f:
        lines = f.readlines()
        if len(lines) > 0:
            return int(lines[0])
    return 0
def SaveHod(hod):
    with open('r.sav', 'w', encoding='utf-8') as f:
        f.write(str(hod))

g_coins = 0
g_hod = 0
g_health = 3
while g_health > 0:
    g_PlayerPosPrev = [0, 0]
    g_PlayerPos = [0, 0]

    GenerateLabirint(0, 0)
    m_p = GenExit(0, 0, 0, [0, 0])
    SetSymbol(m_p[1][m_p[0]][0], m_p[1][m_p[0]][1], UTLSymExit())
    PrintField(g_PlayerPos)

    best_hod = BestHod()

    while g_health > 0:
        i = input()
        g_PlayerPosPrev = g_PlayerPos.copy()
        if i == 'w':
            g_PlayerPos[1] = g_PlayerPos[1] - 1
        elif i == 's':
            g_PlayerPos[1] = g_PlayerPos[1] + 1
        elif i == 'a':
            g_PlayerPos[0] = g_PlayerPos[0] - 1
        elif i == 'd':
            g_PlayerPos[0] = g_PlayerPos[0] + 1
        if g_PlayerPos[0] >= WIDTH or g_PlayerPos[1] >= HEIGHT or g_PlayerPos[0] < 0 or g_PlayerPos[1] < 0:
            g_PlayerPos = g_PlayerPosPrev.copy()
            print("ah")
        if GetSymbol(g_PlayerPos[0], g_PlayerPos[1]) != '.':
            sym = GetSymbol(g_PlayerPos[0], g_PlayerPos[1])
            if sym == UTLSymExit():
                break
            elif sym == UTLSymCoin():
                g_coins = g_coins + 1
                SetSymbol(g_PlayerPos[0], g_PlayerPos[1], UTLSymSpace())
            elif sym == UTLSymFire():
                g_health = g_health - 1
                SetSymbol(g_PlayerPos[0], g_PlayerPos[1], UTLSymSpace())
            else:
                g_PlayerPos = g_PlayerPosPrev.copy()
                print("ah")
        if g_PlayerPosPrev != g_PlayerPos:
            g_hod = g_hod + 1
        PrintField(g_PlayerPos)
    if g_health > 0:
        print("ВЫ СБЕЖАЛИ")
    else:
        print("ВЫ УМЕРЛИ")
    print(f"Ходы: {g_hod}")
    print(f"Coins: {g_coins}")
    if best_hod == 0 and g_health > 0:
        best_hod = g_hod
        SaveHod(best_hod)
    elif (g_hod < best_hod and g_health > 0):
        SaveHod(g_hod)
        print(f"ВЫ ПОБИЛИ РЕКОРД {best_hod} --> {g_hod}")
    g_hod = 0

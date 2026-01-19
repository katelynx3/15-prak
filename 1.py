print('''0 — ⬜ проход (можно идти)
1 — ⬛ стена (нельзя пройти)
л — 🔷 ловушка (-10 HP)
м — 🟡 монета (+1 монета)
ф — 🟫 выход (нужно дойти до него и не погибнуть)
з — 🐷 враг (-50 HP)
н — ⭐ начальная точка (вход)
''')

#1.1
print('Лабиринт')
maze = 'н1мммм1з1л000л01м11м1мл1ф'
maze_list = []
for i in range(0,26,5):
    print(maze[i:i+5])
    maze_list.append(maze[i:i+5])

#1.2
search = 'н'
for i in range(len(maze_list)):
    for j in range(len(maze_list[i])):
        if maze_list[i][j] == search:
            print(f'Начальная точка(н) найдена в строке {i} в позиции {j}')
            start_x = i
            start_y = j
            break
            #x - строка
            #y - столбец, позиция

#1.3
search = 'ф'
for i in range(len(maze_list)):
    for j in range(len(maze_list[i])):
        if maze_list[i][j] == search:
            print(f'Точка выхода(ф) найдена в строке {i} в позиции {j}')
            finish_x = i
            finish_y = j
            break
            #x - строка
            #y - столбец, позиция

#1.4
rasst = abs(start_x - finish_x) + abs(start_y - finish_y)
print(f'Манхэттенское расстояние между входом и выходом {rasst}')

#1.5
m_count = maze.count('м')
print(f'Всего монет в лабиринте {m_count}')

#1.6
hp_start = 100
damage = 0
for i in range(5):
    for j in range(5):
        if maze_list[i][j] == 'л':
            damage += 10
        elif maze_list[i][j] == 'з':
            damage += 50
print(f'''HP после прохождения {(hp_start-damage)//10*'♥'}{damage//10*'♡'}
''')

#1.7
print('Лабиринт в эмодзи')
maze_emoji = ''
for i in maze:
    match i:
        case "0":
            maze_emoji += "⬜"
        case "1":
            maze_emoji += "⬛"
        case "л":
            maze_emoji += "🔷"
        case "м":
            maze_emoji += "🟡"
        case "ф":
            maze_emoji += "🟫"
        case "з":
            maze_emoji += "🐷"
        case "н":
            maze_emoji += "⭐"
for i in range (0, 26, 5):
    print(maze_emoji[i:i+5])

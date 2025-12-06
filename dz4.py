import random

def gen_room():
    while True:
        yield random.choice(['п', 'с', 'м', 'к', 'л', 'т'])

def gen_it():
    while True:
        yield random.choice(['з', 'л', 'м', 'щ', 'к'])

def game():
    a = gen_room()
    b = gen_it()
    inv = []
    hp = 3
    
    size = 5
    maze = []
    for i in range(size):
        row = []
        for j in range(size):
            row.append(next(a))
        maze.append(row)
        
    px = 0
    py = 0
    ex_k = False
    seen = set()

    while hp > 0:
        if px == size-1 and py == size-1 and ex_k:
            print('поздравляю! вы вышли из лабиринта!'); break
        if px == size-1 and py == size-1:
            print('дверь на выход! но нужен ключ...')
            px = size-2
            py = size-1

        seen.add((px, py))
        print("\n--- карта (И - игрок, ? - неизведано) ---")
        for y in range(size):
            row = ""
            for x in range(size):
                if x == px and y == py:
                    row += "И "
                elif (x, y) in seen:
                    rep = maze[y][x]
                    if rep == 'п': row += ". "
                    elif rep == 'с': row += "с "
                    elif rep == 'м': row += "м "
                    elif rep == 'к': row += "к "
                    elif rep == 'л': row += "л "
                    elif rep == 'т': row += "т "
                else:
                    row += "? "
            print(row)
        print("------------------------------------------\n")

        c = input('в/н/л/п - ход, о - осмотр, и - инвентарь, и назв - использовать: ').lower()

        if c == 'в':
            if py > 0: py -= 1
            else: print('стена сверху')
        elif c == 'н':
            if py < size-1: py += 1
            else: print('стена снизу')
        elif c == 'л':
            if px > 0: px -= 1
            else: print('стена слева')
        elif c == 'п':
            if px < size-1: px += 1
            else: print('стена справа')
        elif c == 'о':
            r = maze[py][px]
            print(f'вы в комнате ({px},{py}). тип: ', end='')
            if r == 'п': print('пустая')
            elif r == 'с': 
                print('сундук!')
                i = next(b)
                inv.append(i)
                print(f'в сундуке вы нашли: {i} (золото, лекарство, меч, щит, ключ)')
                maze[py][px] = 'п'
            elif r == 'к':
                print('ключ от выхода!')
                inv.append('кв')
                ex_k = True
                maze[py][px] = 'п'
            elif r == 'м':
                print('монстр!')
                if 'м' in inv:
                    print('вы сразились с монстром мечом! меч сломался.')
                    inv.remove('м')
                else:
                    hp -= 1
                    print(f'монстр ранил вас! жизни: {hp}')
                maze[py][px] = 'п'
            elif r == 'л':
                print('ловушка!')
                hp -= 1
                print(f'вы попали в ловушку! жизни: {hp}')
                maze[py][px] = 'п'
            elif r == 'т':
                px = random.randint(0, size-2)
                py = random.randint(0, size-2)
                print(f'телепорт! вы в комнате ({px},{py})')
                maze[py][px] = 'п'
        elif c == 'и':
            print(f'ваш инвентарь: {inv}')
            if len(inv) == 0: print('(пусто)')
        elif c.startswith('и '):
            item_name = c.split(' ', 1)[1]
            if item_name in inv:
                if item_name == 'л':
                    hp += 1
                    inv.remove(item_name)
                    print(f'вы использовали лекарство! жизни: {hp}')
                elif item_name == 'к':  
                    print('обычный ключ не используется здесь')
                elif item_name == 'кв':  
                    print('это ключ от выхода! идите к двери.')
                else:
                    print(f'предмет {item_name} не используется здесь')
            else:
                print(f'у вас нет {item_name}')
        else:
            print('неизвестная команда')

    if hp <= 0:
        print('GAME OVER')

game()

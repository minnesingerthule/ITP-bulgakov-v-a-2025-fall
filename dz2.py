def level_1(a):
    print("Доступные методы: upper, lower, capitalize")
    b = input("Введите метод: ").strip()

    if b == "upper":
        c = a.upper()
    elif b == "lower":
        c = a.lower()
    elif b == "capitalize":
        c = a.capitalize()
    else:
        print("Неизвестный метод.")
        return

    print(f'{a} {b}() = {c}')

def level_2(a):
    print("Доступные методы: find, replace, count")
    b = input("Введите метод: ").strip()

    if b == "find":
        d = "круто"
        c = a.find(d)
    elif b == "replace":
        d = "круто"
        e = input("Введите, на что заменить 'круто': ")
        c = a.replace(d, e)
    elif b == "count":
        d = "о"
        c = a.count(d)
    else:
        print("Неизвестный метод.")
        return

    print(f'{a} {b}() = {c}')

def level_3(a):
    print("Доступные методы: split, join")
    b = input("Введите метод: ").strip()

    if b == "split":
        d = ','
        c = a.split(d)
    elif b == "join":
        d = ','
        e = a.split(d)
        f = ';'
        c = f.join(e)
    else:
        print("Неизвестный метод.")
        return

    print(f'{a} {b}() = {c}')

def level_4(a):
    print("Доступные методы: isdigit, isalpha, strip")
    b = input("Введите метод: ").strip()

    if b == "isdigit":
        c = a.isdigit()
    elif b == "isalpha":
        c = a.isalpha()
    elif b == "strip":
        c = a.strip()
    else:
        print("Неизвестный метод.")
        return

    print(f'{a} {b}() = {c}')

def level_5(a):
    b = a.strip()
    c = b.split(';')
    d = []
    for e in c:
        if e.lower() == '!':
             d.append(e.lower())
        elif c.index(e) == 0:
             d.append(e.lower().capitalize())
        else:
             d.append(e.lower())

    f = ' '.join(d)
    g = f.replace(' !', '!')
    print(f'{a} -> {g}')

def main():
    print("Добро пожаловать в игру 'Строчник'!")
    print("Выберите уровень (1-5):")
    print("1: upper, lower, capitalize")
    print("2: find, replace, count")
    print("3: split, join")
    print("4: isdigit, isalpha, strip")
    print("5: Собери фразу (используя пройденные методы)")

    f = input("Введите номер уровня: ").strip()

    if f == '1':
        a = "прИвЕт МИР"
        print(f"Текст для уровня 1: {a}")
        level_1(a)
    elif f == '2':
        a = "Ботать – это круто. Очень круто!"
        print(f"Текст для уровня 2: {a}")
        level_2(a)
    elif f == '3':
        a = "1,2,3,4,5,6"
        print(f"Текст для уровня 3: {a}")
        level_3(a)
    elif f == '4':
        print("Введите строку для проверки (например, '123456', 'abc', ' abc^&* ')")
        a = input("Ваша строка: ")
        print(f"Ваша строка: {a}")
        level_4(a)
    elif f == '5':
        a = " python;IS;AWEsomE;! "
        print(f"Текст для уровня 5: {a}")
        print("Цель: получить 'Python is awesome!'")
        level_5(a)
    else:
        print("Неверный номер уровня.")

if __name__ == "__main__":
    main()

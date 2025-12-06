```python
def level1_calc():
    num1 = float(input("Введите первое число: "))
    op = input("Введите операцию (+, -, *, /): ")
    num2 = float(input("Введите второе число: "))

    if op == "+":
        res = num1 + num2
    elif op == "-":
        res = num1 - num2
    elif op == "*":
        res = num1 * num2
    elif op == "/":
        if num2 != 0:
            res = num1 / num2
        else:
            print("Деление на ноль!")
            return
    else:
        print("Неверная операция")
        return

    print(f"{num1} {op} {num2} = {res}")


def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        print("Деление на ноль!")
        return None

def level2_calc():
    num1 = float(input("Введите первое число: "))
    op = input("Введите операцию (+, -, *, /): ")
    num2 = float(input("Введите второе число: "))

    if op == "+":
        res = add(num1, num2)
    elif op == "-":
        res = subtract(num1, num2)
    elif op == "*":
        res = multiply(num1, num2)
    elif op == "/":
        res = divide(num1, num2)
    else:
        print("Неверная операция")
        return

    if res is not None:
        print(f"{num1} {op} {num2} = {res}")


def calc(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b != 0:
            return a / b
        else:
            print("Деление на ноль!")
            return None
    else:
        print("Неверная операция")
        return None

def level3_calc():
    num1 = float(input("Введите первое число: "))
    op = input("Введите операцию (+, -, *, /): ")
    num2 = float(input("Введите второе число: "))

    res = calc(num1, num2, op)
    if res is not None:
        print(f"{num1} {op} {num2} = {res}")


import math

class Calculator:
    def basic_calc(self, a, b, op):
        if op == "+":
            return a + b
        elif op == "-":
            return a - b
        elif op == "*":
            return a * b
        elif op == "/":
            if b != 0:
                return a / b
            else:
                print("Деление на ноль!")
                return None
        else:
            print("Неверная операция")
            return None

    def trig(self, angle_deg, func):
        angle_rad = math.radians(angle_deg)
        if func == "sin":
            return math.sin(angle_rad)
        elif func == "cos":
            return math.cos(angle_rad)
        elif func == "tan":
            return math.tan(angle_rad)
        else:
            print("Неверная тригонометрическая функция")
            return None

def level4_calc():
    calc_obj = Calculator()
    op = input("Введите 'basic' для арифметики или 'trig' для тригонометрии: ")

    if op == "basic":
        num1 = float(input("Введите первое число: "))
        op_basic = input("Введите операцию (+, -, *, /): ")
        num2 = float(input("Введите второе число: "))
        res = calc_obj.basic_calc(num1, num2, op_basic)
        if res is not None:
            print(f"{num1} {op_basic} {num2} = {res}")
    elif op == "trig":
        angle = float(input("Введите угол в градусах: "))
        func = input("Введите функцию (sin, cos, tan): ")
        res = calc_obj.trig(angle, func)
        if res is not None:
            print(f"{func}({angle}) = {res}")
    else:
        print("Неверный выбор")


def main():
    level = input("Введите уровень (1, 2, 3, 4): ")
    if level == "1":
        level1_calc()
    elif level == "2":
        level2_calc()
    elif level == "3":
        level3_calc()
    elif level == "4":
        level4_calc()
    else:
        print("Неверный уровень")

if __name__ == "__main__":
    main()

```

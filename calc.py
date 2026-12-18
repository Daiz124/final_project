def calculator():
    print("Калькулятор сложения")
    try:
        a = float(input("Введите первое число: "))
        b = float(input("Введите второе число: "))
        print(f"Результат: {a} + {b} = {a + b}")
        print(f"Результат: {a} - {b} = {a - b}")
        op = input("Выберите операцию (+ или -): ")
        if op == "+":
            print(f"Результат: {a} + {b} = {a + b}")
        elif op == "-":
            print(f"Результат: {a} - {b} = {a - b}")
        else:
            print("Ошибка: неизвестная операция")
    except ValueError:
        print("Ошибка: введите корректные числа")

calculator()

def calculator():
    print("Калькулятор")
    try:
        a = float(input("Введите первое число: "))
        b = float(input("Введите второе число: "))
        op = input("Выберите операцию (+, -, * или /): ")
        if op == "+":
            print(f"Результат: {a} + {b} = {a + b}")
        elif op == "-":
            print(f"Результат: {a} - {b} = {a - b}")
        elif op == "*":
            print(f"Результат: {a} * {b} = {a * b}")
        elif op == "/":
            if b == 0:
                print("Ошибка: деление на ноль невозможно")
            else:
                print(f"Результат: {a} / {b} = {a / b}")
        else:
            print("Ошибка: неизвестная операция")
    except ValueError:
        print("Ошибка: введите корректные числа")

calculator()

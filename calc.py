def calculator():
    print("Калькулятор сложения")
    try:
        a = float(input("Введите первое число: "))
        b = float(input("Введите второе число: "))
        print(f"Результат: {a} + {b} = {a + b}")
        print(f"Результат: {a} - {b} = {a - b}")
    except ValueError:
        print("Ошибка: введите корректные числа")

calculator()

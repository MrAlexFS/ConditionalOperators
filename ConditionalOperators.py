num = float(input("Введите число: "))
if num > 0:
    print("Число положительное")
elif num < 0:
    print("Число отрицательное")
else:
    print("Это ноль")



age = int(input("Введите ваш возраст: "))
if age < 18:
    print("Доступ запрещён")
else:
    print("Доступ разрешён")



num1 = float(input("Введите первое число: "))
num2 = float(input("Введите второе число: "))
if num1 < num2:
    print(f"Меньшее число: {num1}")
else:
    print(f"Меньшее число: {num2}")



num = int(input("Введите число: "))

if num % 2 == 0:
    print("Число чётное")
else:
    print("Число нечётное")

if num % 5 == 0:
    print("Число делится на 5")
else:
    print("Число не делится на 5")



month = int(input("Введите номер месяца (1-12): "))

if month in [12, 1, 2]:
    print("Зима")
elif month in [3, 4, 5]:
    print("Весна")
elif month in [6, 7, 8]:
    print("Лето")
elif month in [9, 10, 11]:
    print("Осень")
else:
    print("Некорректный номер месяца")



login = "admin"
password = "qwerty"

user_login = input("Введите логин: ")
user_password = input("Введите пароль: ")

if user_login == login and user_password == password:
    print("Добро пожаловать!")
else:
    print("Ошибка доступа")



num1 = float(input("Введите первое число: "))
num2 = float(input("Введите второе число: "))
operation = input("Введите операцию (+, -, *, /): ")

if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        print("Ошибка: деление на ноль")
        result = None
else:
    print("Ошибка: неверная операция")
    result = None

if result is not None:
    print(f"Результат: {result}")



score = int(input("Введите количество баллов (0-100): "))

if 90 <= score <= 100:
    print("Отлично")
elif 75 <= score <= 89:
    print("Хорошо")
elif 50 <= score <= 74:
    print("Удовлетворительно")
elif 0 <= score < 50:
    print("Неудовлетворительно")
else:
    print("Некорректный балл")



year = int(input("Введите год: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Год високосный")
else:
    print("Год не високосный")



a = float(input("Введите первую сторону: "))
b = float(input("Введите вторую сторону: "))
c = float(input("Введите третью сторону: "))

if a == b == c:
    print("Равносторонний")
elif a == b or b == c or a == c:
    print("Равнобедренный")
else:
    print("Разносторонний")

    
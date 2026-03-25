a = float(input("Перше число: "))
d = input("Введіть дію (+, -, *, /): ")
b = float(input("Друге число: "))

if d == "+":
    print(a, "+", b, "=", a + b)
elif d == "-":
    print(a, "-", b, "=", a - b)
elif d == "*":
    print(a, "*", b, "=", a * b)
elif d == "/":
    if b != 0:
        print(a, "/", b, "=", a / b)
    else:
        print("Ділення на нуль неможливе!")
else:
    print("Помилка: Невірна операція!")
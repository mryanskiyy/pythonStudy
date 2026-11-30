try:
    a = float(input("Введіть перше число: "))
    b = float(input("Введіть друге число: "))
    operation = input("Введіть операцію (+, -, *, /): ")

    if operation == "+":
        print(a + b)
    elif operation == "-":
        print(a - b)
    elif operation == "*":
        print(a * b)
    elif operation == "/":
        print(a / b)
    else:
        print("Невідома операція")

except ValueError:
    print("Введіть вірне число цифрою")

except ZeroDivisionError:
    print("Не можна ділити на нуль!")

items = []

def add_item(name, price):
    items.append([name, price])
    print(f"Додано товар: {name}, ціна: {price:.2f} грн")

def total_price():
    total = 0

    for item in items:
        total += item[1]

    return total

def show_items():
    if items:
        for item in items:
            print(f"{item[0]} - {item[1]:.2f} грн")
    else:
        print("Список покупок порожній")

while True:
    print("1 - Додати товар")
    print("2 - Показати товари")
    print("3 - Загальна вартість")
    print("4 - Вийти")

    user_choice = input("Оберіть дію: ")

    if user_choice == "1":
        try:
            name = input("Назва товару: ")
            price = float(input("Ціна товару: "))
            add_item(name, price)

        except ValueError:
            print("Щось пішло не так! Введіть правильну ціну!")

    elif user_choice == "2":
        show_items()

    elif user_choice == "3":
        print(f"Загальна вартість: {total_price():.2f} грн")

    elif user_choice == "4":
        break

    else:
        print("Щось пішло не так! Такої дії не існує!")

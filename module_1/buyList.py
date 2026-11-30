products = []

while True:
    print("1 - Додати")
    print("2 - Видалити")
    print("3 - Показати")
    print("4 - Вийти")

    choice = input("Оберіть дію вказавши її числом: ")

    if choice == "1":
        product = input("Назва товару: ")
        products.append(product)
        print(f"Товар: {product} додано до списку!")

    elif choice == "2":
        product = input("Назва товару: ")
        if product in products:
            products.remove(product)
            print(f"Видалено товар: {product}")
        else:
            print("Товар не знайдено")

    elif choice == "3":
        if products:
            print(f"Список покупок: {products}")
        else:
            print("Список порожній")

    elif choice == "4":
        print("До побачення!")
        break

    else:
        print("Ой, щось пішло не так... Такої дії не існує!")

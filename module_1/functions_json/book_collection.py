import json

try:
    with open("books.json", "r", encoding="utf-8") as file:
        books = json.load(file)
except FileNotFoundError:
    books = []


def save_books():
    with open("books.json", "w", encoding="utf-8") as file:
        json.dump(books, file, ensure_ascii=False, indent=4)


while True:
    print("1 - Додати книгу")
    print("2 - Видалити книгу")
    print("3 - Показати всі книги")
    print("4 - Вийти")

    user_choice = input("Оберіть дію: ")

    if user_choice == "1":
        try:
            title = input("Назва книги: ").strip()
            found = False

            for book in books:
                if book["title"].strip().lower() == title.lower():
                    found = True
                    break

            if found:
                print("Книга з такою назвою вже існує!")
            else:
                author = input("Автор: ")
                year = int(input("Рік видання: "))

                book = {
                    "title": title,
                    "author": author,
                    "year": year
                }

                books.append(book)
                save_books()
                print("Додано книгу:", title)

        except ValueError:
            print("Щось пішло не так! Введіть правильний рік!")

    elif user_choice == "2":
        title = input("Назва книги: ")

        for book in books:
            if book["title"].strip().lower() == title.strip().lower():
                books.remove(book)
                save_books()
                print("Видалено книгу:", book["title"])
                break
        else:
            print("Книгу не знайдено")

    elif user_choice == "3":
        if books:
            for book in books:
                print(f"Назва: {book['title']}")
                print(f"Автор: {book['author']}")
                print(f"Рік видання: {book['year']}")
                print()
        else:
            print("Колекція порожня")

    elif user_choice == "4":
        break

    else:
        print("Немає такої дії, спробуйте ще раз!")

import random

number = random.randint(1, 100)
attempts = 0

print("Вгадайте число від 1 до 100!")

while True:
    try:
        u_number = int(input("Введіть число: "))
        attempts += 1

        if u_number < number:
            print("Загадане число більше")

        elif u_number > number:
            print("Загадане число менше")

        else:
            if attempts == 1:
                print(f"Ого, ви вгадали число {number} з першого разу!")
            else:
                print(f"Вітання! Число: {number} успішно відгадане!")

            break

    except ValueError:
        print("Ой, щось пішло не так... Введіть ціле число!")

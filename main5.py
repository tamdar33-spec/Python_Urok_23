
import random


class GuessGame:
    def __init__(self):
        self.secret_number = random.randint(1, 20)
        self.attempts = 5

    def ask_number(self):
        while True:
            try:
                number = int(input("Введи число от 1 до 20: "))

                if 1 <= number <= 20:
                    return number
                else:
                    print("Число должно быть от 1 до 20!")

            except ValueError:
                print("Ошибка! Введи целое число.")

    def check_number(self, num):
        if num == self.secret_number:
            print("Ты угадал!")
            return True

        elif num < self.secret_number:
            print("Моё число больше!")

        else:
            print("Моё число меньше!")

        return False

    def start(self):
        print("Привет! Я загадал число от 1 до 20.")
        print("У тебя 5 попыток.\n")

        for i in range(1, self.attempts + 1):
            print(f"Попытка {i}:")

            number = self.ask_number()

            if self.check_number(number):
                return

            print()

        print("Попытки закончились.")
        print(f"Я загадывал: {self.secret_number}")


game = GuessGame()
game.start()


class MoodTracker:
    def __init__(self):
        self.moods = []

    def add_mood(self):
        mood = input("Введите настроение: ").strip().lower()

        if mood == "":
            print("Ошибка! Введите настроение.")
            return

        self.moods.append(mood)
        print("Настроение сохранено!")

    def show_all(self):
        if not self.moods:
            print("Пока нет записей.")
            return

        print("\nВсе настроения:")
        for i, mood in enumerate(self.moods, 1):
            print(f"{i}. {mood}")

    def show_statistics(self):
        good = self.moods.count("хорошее")
        bad = self.moods.count("плохое")
        normal = self.moods.count("норм")
        other = len(self.moods) - good - bad - normal

        print("\nСтатистика:")
        print(f"хорошее: {good}")
        print(f"плохое: {bad}")
        print(f"норм: {normal}")
        print(f"другое: {other}")

    def start(self):
        while True:
            print("\n=== ТРЕКЕР НАСТРОЕНИЯ ===")
            print("1. Добавить настроение")
            print("2. Показать все")
            print("3. Статистика")
            print("0. Выход")

            choice = input("Ваш выбор: ")

            if choice == "1":
                self.add_mood()
            elif choice == "2":
                self.show_all()
            elif choice == "3":
                self.show_statistics()
            elif choice == "0":
                print("До свидания!")
                break
            else:
                print("Неверный выбор!")


tracker = MoodTracker()
tracker.start()

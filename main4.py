
from datetime import datetime


class DayPlanner:
    def __init__(self):
        self.day = []

    def add_task(self):
        time = input("Время (формат ЧЧ:ММ): ").strip()

        try:
            datetime.strptime(time, "%H:%M")
        except ValueError:
            print("Ошибка! Введите время в формате ЧЧ:ММ.")
            return

        task = input("Дело: ").strip()

        if not task:
            print("Ошибка! Название дела не может быть пустым.")
            return

        self.day.append({
            "time": time,
            "task": task
        })

        print("Дело добавлено!")

    def show_tasks(self):
        if not self.day:
            print("Ваш список дел пуст.")
            return

        sorted_day = sorted(
            self.day,
            key=lambda item: item["time"]
        )

        print("\nВаш план на сегодня:")

        for item in sorted_day:
            print(f"{item['time']} - {item['task']}")

    def start(self):
        print("=== ПЛАНИРОВЩИК ДНЯ ===")
        print("Команды: добавить / показать / выход")

        while True:
            command = input("\n> ").strip().lower()

            if command == "добавить":
                self.add_task()

            elif command == "показать":
                self.show_tasks()

            elif command == "выход":
                print("Планировщик завершён!")
                break

            else:
                print("Неизвестная команда!")


planner = DayPlanner()
planner.start()

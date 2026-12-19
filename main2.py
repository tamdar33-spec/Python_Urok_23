
class MiniBudget:
    def __init__(self):
        self.expenses = []

    def add_expenses(self):
        while True:
            value = input('Введите расход (или "стоп"): ').strip()

            if value.lower() == "стоп":
                break

            try:
                expense = float(value.replace(",", "."))

                if expense < 0:
                    print("Ошибка: расход не может быть отрицательным.")
                    continue

                self.expenses.append(expense)

            except ValueError:
                print('Ошибка: нужно число или "стоп".')

    def show_statistics(self):
        if not self.expenses:
            print("Вы не ввели ни одной траты.")
            return

        total = sum(self.expenses)
        count = len(self.expenses)
        average = total / count

        print("\n=== ИТОГИ РАСХОДОВ ===")
        print(f"Всего трат: {count}")
        print(f"Сумма: {total:.2f}")
        print(f"Средняя трата: {average:.2f}")

    def start(self):
        print("=== МИНИ-БЮДЖЕТ ===")

        self.add_expenses()
        self.show_statistics()

        print("\nПрограмма завершена.")


budget = MiniBudget()
budget.start()

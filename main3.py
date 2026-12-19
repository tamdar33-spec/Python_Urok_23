
class PythonQuiz:
    def __init__(self):
        self.questions = [
            {
                "q": "Какой тип у числа 5?",
                "a": "int"
            },
            {
                "q": "Какой командой выводим текст?",
                "a": "print"
            },
            {
                "q": "Как обозначается пустое значение в Python?",
                "a": "None"
            },
            {
                "q": "Какой тип данных хранит список?",
                "a": "list"
            },
            {
                "q": "Какое слово используется для создания функции?",
                "a": "def"
            }
        ]

        self.score = 0

    def ask_questions(self):
        for i, question in enumerate(self.questions, 1):
            print(f"\nВопрос {i}/5: {question['q']}")

            answer = input("Ваш ответ: ").strip()

            if answer.lower() == question["a"].lower():
                print("Верно!")
                self.score += 1
            else:
                print(f"Неверно. Правильный ответ: {question['a']}")

    def show_result(self):
        total = len(self.questions)
        percentage = self.score / total * 100

        print("\n=== РЕЗУЛЬТАТЫ ВИКТОРИНЫ ===")
        print(f"Ты набрал {self.score} из {total}")
        print(f"Процент: {percentage:.2f}%")

    def start(self):
        print("=== ВИКТОРИНА ПО PYTHON ===")

        self.ask_questions()
        self.show_result()


quiz = PythonQuiz()
quiz.start()

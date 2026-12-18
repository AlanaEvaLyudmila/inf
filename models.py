class Question:
    def __init__(self, question_text, answer):
        self.question_text = question_text
        self.answer = answer

    def check_answer(self, user_answer):
        return user_answer == self.answer

class Quiz:
    def __init__(self, name):
        self.name = name
        self.questions = []
        self.current = 0
        self.score = 0

    def load_question(self, filename):
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                if line.strip():
                    text, answer = line.strip().split(";")
                    question = Question(text, answer)
                    self.questions.append(question)

    def get_question(self):
        return self.questions[self.current]

    def answer(self, answer):
        question = self.get_question()
        if question.check_answer(answer):
            self.score += 1
        self.current += 1

    def is_finished(self):
        return self.current >= len(self.questions)

    def get_diagnose(self):
        diagnoses = ["Идиот", "Кретин", "Дурак", "Норм", "Талант", "Гений"]
        return diagnoses[self.score]

    def save_result(self):
        with open("results.txt", "a", encoding="utf-8") as file:
            file.write(
                f"{self.name}:{self.score} "
                f"Ваш диагноз:{self.get_diagnose()}\n"
            )
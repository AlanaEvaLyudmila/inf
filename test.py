import tkinter as tk
from tkinter import messagebox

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

window = tk.Tk()
window.title("Гений-идиот")
window.geometry("550x400")

registration_frame = tk.Frame(window)
registration_frame.pack(pady=20)

question_frame = tk.Frame(window)
question_frame.pack_forget()

title = tk.Label(registration_frame, text="Тест Гений-идиот", font=("Arial", 24))

title.pack(pady=15)

name_label = tk.Label(registration_frame, text="Введите ваше имя", font=("Arial", 14))

name_label.pack()

name_entry = tk.Entry(registration_frame, font=("Arial", 14))

name_entry.pack()


quiz = None

def start_quiz():
    global quiz

    name = name_entry.get().strip()

    quiz = Quiz(name)
    quiz.load_question("questions.txt")

    if quiz.is_finished():
        messagebox.showwarning("Ошибка","Нет вопросов")
        return

    registration_frame.pack_forget()
    question_frame.pack(fill="both", expand=True)
    start_button.config(state="disabled")
    name_entry.config(state="disabled")
    answer_entry.config(state="normal")
    answer_button.config(state="normal")

    show_question()


def show_question():
    question = quiz.get_question()
    question_label.config(text=question.question_text)
    counter_label.config(text=f"Вопрос {quiz.current + 1} из {len(quiz.questions)}")

    answer_entry.delete(0, tk.END)


def submit_answer():
    answer = answer_entry.get().strip()
    if not answer:
        messagebox.showwarning("Ошибка", "Введите ответ")
        return

    quiz.answer(answer)

    if quiz.is_finished():
        finish_quiz()
    else:
        show_question()

def finish_quiz():
    diagnose = quiz.get_diagnose()
    question_label.config(text=f"{quiz.name}, ваш диагноз: {diagnose}")

    counter_label.config(text=f"Правильных ответов: {quiz.score} из {len(quiz.questions)}")

    answer_entry.delete(0, tk.END)
    answer_entry.config(state="disabled")
    answer_button.config(state="disabled")

    quiz.save_result()

start_button = tk.Button(registration_frame, text="Начать тест", command=start_quiz)
start_button.pack()


counter_label = tk.Label(question_frame, text="Вопрос 0 из 0", font=("Arial", 12))

counter_label.pack()

question_label = tk.Label(question_frame, text='Нажмите "Начать тест"', font=("Arial", 16))

question_label.pack()

answer_entry = tk.Entry(question_frame, font=("Arial", 14), state="disabled")

answer_entry.pack()

answer_button = tk.Button(question_frame, text="Ответить", command=submit_answer, state="disabled")
answer_button.pack()

window.mainloop()
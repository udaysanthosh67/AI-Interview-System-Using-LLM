import tkinter as tk
from tkinter import messagebox

from Module_5.feedback import generate_feedback


def open_answer_module(parent, questions):

    window = tk.Toplevel(parent)

    window.title("Module 4 - Answer Interview Questions")

    window.geometry("900x700")


    title = tk.Label(
        window,
        text="Module 4 - Answer the Interview Questions",
        font=("Arial", 18, "bold")
    )

    title.pack(pady=10)


    question_label = tk.Label(
        window,
        text="",
        font=("Arial", 14, "bold"),
        wraplength=800,
        justify="left"
    )

    question_label.pack(pady=20)


    answer_box = tk.Text(
        window,
        width=90,
        height=12,
        font=("Arial", 12),
        wrap=tk.WORD
    )

    answer_box.pack(pady=10)


    current_question = [0]

    answers = {}


    def show_question():

        index = current_question[0]


        question_label.config(
            text=f"Question {index + 1} of {len(questions)}\n\n"
                 f"{questions[index]}"
        )


        answer_box.delete(
            "1.0",
            tk.END
        )


        if index in answers:

            answer_box.insert(
                tk.END,
                answers[index]
            )


    def save_current_answer():

        answers[current_question[0]] = answer_box.get(
            "1.0",
            tk.END
        ).strip()


    def next_question():

        save_current_answer()


        if current_question[0] < len(questions) - 1:

            current_question[0] += 1

            show_question()

        else:

            messagebox.showinfo(
                "Last Question",
                "You are currently on the last question."
            )


    def previous_question():

        save_current_answer()


        if current_question[0] > 0:

            current_question[0] -= 1

            show_question()


    def submit_answers():

        save_current_answer()


        messagebox.showinfo(
            "Processing",
            "Your answers are being evaluated by AI."
        )


        # Send questions and answers to Module 5
        feedback = generate_feedback(
            questions,
            answers
        )


        # Create Module 5 window
        feedback_window = tk.Toplevel(window)

        feedback_window.title(
            "Module 5 - AI Interview Feedback"
        )

        feedback_window.geometry(
            "900x700"
        )


        feedback_title = tk.Label(
            feedback_window,
            text="Module 5 - AI Interview Feedback",
            font=("Arial", 18, "bold")
        )

        feedback_title.pack(
            pady=15
        )


        feedback_box = tk.Text(
            feedback_window,
            width=100,
            height=32,
            font=("Arial", 11),
            wrap=tk.WORD
        )

        feedback_box.pack(
            padx=20,
            pady=10
        )


        feedback_box.insert(
            tk.END,
            feedback
        )


    button_frame = tk.Frame(window)

    button_frame.pack(
        pady=20
    )


    previous_button = tk.Button(
        button_frame,
        text="Previous",
        command=previous_question,
        font=("Arial", 12),
        width=12
    )

    previous_button.grid(
        row=0,
        column=0,
        padx=10
    )


    next_button = tk.Button(
        button_frame,
        text="Next",
        command=next_question,
        font=("Arial", 12),
        width=12
    )

    next_button.grid(
        row=0,
        column=1,
        padx=10
    )


    submit_button = tk.Button(
        window,
        text="Submit & Get AI Feedback",
        command=submit_answers,
        font=("Arial", 14, "bold"),
        width=30,
        height=2
    )

    submit_button.pack(
        pady=10
    )


    show_question()
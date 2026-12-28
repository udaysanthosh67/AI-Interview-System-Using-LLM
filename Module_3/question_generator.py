import tkinter as tk
from tkinter import messagebox

from Module_3.llm import generate_interview_questions
from Module_4.answer_module import open_answer_module


def open_question_generator(parent, resume_text):

    # --------------------------------------------------------
    # Check resume
    # --------------------------------------------------------

    if not resume_text or not resume_text.strip():

        messagebox.showwarning(
            "Warning",
            "Please upload your resume first."
        )

        return

    # --------------------------------------------------------
    # Create Module 3 window
    # --------------------------------------------------------

    window = tk.Toplevel(parent)

    window.title(
        "Module 3 - AI Interview Questions"
    )

    window.geometry(
        "900x700"
    )

    # --------------------------------------------------------
    # Store generated questions
    # --------------------------------------------------------

    generated_questions = []

    # --------------------------------------------------------
    # Title
    # --------------------------------------------------------

    title = tk.Label(
        window,
        text="Module 3 - AI Interview Question Generator",
        font=("Arial", 18, "bold")
    )

    title.pack(
        pady=20
    )

    # --------------------------------------------------------
    # Question display
    # --------------------------------------------------------

    question_box = tk.Text(
        window,
        width=100,
        height=25,
        font=("Arial", 11),
        wrap=tk.WORD
    )

    question_box.pack(
        padx=20,
        pady=10
    )

    # --------------------------------------------------------
    # Generate questions
    # --------------------------------------------------------

    def generate_questions():

        question_box.delete(
            "1.0",
            tk.END
        )

        question_box.insert(
            tk.END,
            "Generating AI interview questions...\n\n"
        )

        window.update()

        # Call Gemini
        result = generate_interview_questions(
            resume_text
        )

        # Clear loading message
        question_box.delete(
            "1.0",
            tk.END
        )

        # Check error
        if (
            result.startswith("Gemini API Error")
            or result.startswith("ERROR")
            or result.startswith("Error")
        ):

            question_box.insert(
                tk.END,
                result
            )

            return

        # Clear old questions
        generated_questions.clear()

        # Split response into lines
        lines = result.split("\n")

        for line in lines:

            line = line.strip()

            if not line:
                continue

            # Remove numbering such as:
            # 1. Question
            # 2. Question

            if line[0].isdigit():

                if "." in line:

                    line = line.split(
                        ".",
                        1
                    )[1].strip()

            # Remove bullet
            if line.startswith("- "):

                line = line[2:].strip()

            if line.startswith("* "):

                line = line[2:].strip()

            if line:

                generated_questions.append(
                    line
                )

        # Maximum 10 questions
        generated_questions[:] = (
            generated_questions[:10]
        )

        # ----------------------------------------------------
        # Display questions
        # ----------------------------------------------------

        question_box.insert(
            tk.END,
            "========== AI GENERATED INTERVIEW QUESTIONS ==========\n\n"
        )

        for index, question in enumerate(
            generated_questions,
            start=1
        ):

            question_box.insert(
                tk.END,
                f"{index}. {question}\n\n"
            )

        # Enable Module 4 button
        answer_button.config(
            state=tk.NORMAL
        )

    # --------------------------------------------------------
    # Open Module 4
    # --------------------------------------------------------

    def answer_questions():

        if not generated_questions:

            messagebox.showwarning(
                "Warning",
                "Please generate questions first."
            )

            return

        open_answer_module(
            window,
            generated_questions
        )

    # --------------------------------------------------------
    # Generate button
    # --------------------------------------------------------

    generate_button = tk.Button(
        window,
        text="Generate AI Questions",
        command=generate_questions,
        font=("Arial", 14),
        width=25,
        height=2
    )

    generate_button.pack(
        pady=10
    )

    # --------------------------------------------------------
    # Answer button
    # --------------------------------------------------------

    answer_button = tk.Button(
        window,
        text="Answer Questions",
        command=answer_questions,
        font=("Arial", 14),
        width=25,
        height=2,
        state=tk.DISABLED
    )

    answer_button.pack(
        pady=10
    )
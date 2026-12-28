import tkinter as tk
from tkinter import filedialog, messagebox
from pypdf import PdfReader

from Module_3.question_generator import open_question_generator


SKILLS = [
    "Python",
    "Java",
    "C",
    "C++",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "NLP",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "Streamlit",
    "TensorFlow",
    "PyTorch"
]


# Extract text from PDF resume
def extract_resume_text(pdf_path):

    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


# Analyze resume
def analyze_resume(text):

    text_lower = text.lower()

    found_skills = []

    for skill in SKILLS:

        if skill.lower() in text_lower:

            found_skills.append(skill)


    education_keywords = [

        "b.tech",
        "btech",
        "m.tech",
        "mtech",
        "b.e",
        "bca",
        "mca",
        "degree",
        "engineering"

    ]


    found_education = []


    for keyword in education_keywords:

        if keyword in text_lower:

            found_education.append(keyword.upper())


    result = "========== RESUME ANALYSIS ==========\n\n"

    result += "SKILLS FOUND:\n"


    if found_skills:

        for skill in found_skills:

            result += "- " + skill + "\n"

    else:

        result += "No predefined skills found.\n"


    result += "\nEDUCATION FOUND:\n"


    if found_education:

        for education in found_education:

            result += "- " + education + "\n"

    else:

        result += "No education keywords found.\n"


    result += "\n========== RESUME TEXT ==========\n\n"

    result += text[:5000]


    return result


# Module 2 GUI
def show_resume_analyzer(parent, username):

    # Store uploaded resume text
    resume_data = {"text": ""}


    window = tk.Toplevel(parent)

    window.title("Module 2 - Resume Analysis")

    window.geometry("900x750")


    # Title
    title = tk.Label(

        window,

        text=f"Welcome, {username} - Upload Your Resume",

        font=("Arial", 20, "bold")

    )

    title.pack(pady=20)


    # Output box
    output = tk.Text(

        window,

        width=105,

        height=25,

        font=("Arial", 10),

        wrap=tk.WORD

    )

    output.pack(padx=15, pady=15)


    # Upload Resume Function
    def upload_resume():

        file_path = filedialog.askopenfilename(

            title="Select Resume PDF",

            filetypes=[("PDF Files", "*.pdf")]

        )


        if not file_path:

            return


        try:

            resume_text = extract_resume_text(file_path)


            if not resume_text.strip():

                messagebox.showwarning(

                    "Warning",

                    "No text could be extracted from this PDF."

                )

                return


            # Save resume text for Module 3
            resume_data["text"] = resume_text


            # Clear old output
            output.delete("1.0", tk.END)


            # Show resume analysis
            output.insert(

                tk.END,

                analyze_resume(resume_text)

            )


        except Exception as error:

            messagebox.showerror(

                "Error",

                str(error)

            )


    # Upload Resume Button
    upload_button = tk.Button(

        window,

        text="Upload Resume PDF",

        command=upload_resume,

        font=("Arial", 14),

        width=25,

        height=2

    )

    upload_button.pack(pady=10)


    # ==============================
    # MODULE 3 BUTTON
    # ==============================

    question_button = tk.Button(

        window,

        text="Generate AI Questions",

        command=lambda: open_question_generator(

            window,

            resume_data["text"]

        ),

        font=("Arial", 14),

        width=25,

        height=2

    )

    question_button.pack(pady=10)
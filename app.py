import tkinter as tk
import os
import importlib.util


BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def load_module(module_name, file_path):

    spec = importlib.util.spec_from_file_location(
        module_name,
        file_path
    )

    module = importlib.util.module_from_spec(spec)

    spec.loader.exec_module(module)

    return module


# ============================================================
# LOAD MODULE 1
# ============================================================

database = load_module(
    "database",
    os.path.join(
        BASE_DIR,
        "Module_1",
        "database.py"
    )
)


login = load_module(
    "login",
    os.path.join(
        BASE_DIR,
        "Module_1",
        "login.py"
    )
)


# ============================================================
# LOAD MODULE 2
# ============================================================

resume_analyzer = load_module(
    "resume_analyzer",
    os.path.join(
        BASE_DIR,
        "Module_2",
        "resumeanly.py"
    )
)


# ============================================================
# OPEN RESUME ANALYZER
# ============================================================

def open_resume_analyzer(username):

    resume_analyzer.show_resume_analyzer(
        root,
        username
    )


# ============================================================
# MAIN WINDOW
# ============================================================

root = tk.Tk()

root.withdraw()


# ============================================================
# CREATE DATABASE
# ============================================================

database.create_database()


# ============================================================
# OPEN LOGIN
# ============================================================

login.show_login(
    root,
    open_resume_analyzer
)


# ============================================================
# START APPLICATION
# ============================================================

root.mainloop()
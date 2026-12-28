import tkinter as tk
from tkinter import messagebox

from Module_1.database import (
    register_user,
    check_login
)


# ============================================================
# LOGIN WINDOW
# ============================================================

def show_login(
    parent,
    open_resume_analyzer
):

    window = tk.Toplevel(parent)

    window.title(
        "AI Interview System"
    )

    window.geometry(
        "500x600"
    )


    # ========================================================
    # TITLE
    # ========================================================

    title = tk.Label(
        window,
        text="AI Interview System",
        font=("Arial", 22, "bold")
    )

    title.pack(pady=30)


    # ========================================================
    # USERNAME
    # ========================================================

    username_label = tk.Label(
        window,
        text="Username",
        font=("Arial", 13)
    )

    username_label.pack(pady=5)


    username_entry = tk.Entry(
        window,
        font=("Arial", 13),
        width=30
    )

    username_entry.pack(pady=5)


    # ========================================================
    # PASSWORD
    # ========================================================

    password_label = tk.Label(
        window,
        text="Password",
        font=("Arial", 13)
    )

    password_label.pack(pady=5)


    password_entry = tk.Entry(
        window,
        font=("Arial", 13),
        width=30,
        show="*"
    )

    password_entry.pack(pady=5)


    # ========================================================
    # LOGIN FUNCTION
    # ========================================================

    def login():

        username = username_entry.get().strip()

        password = password_entry.get().strip()


        if not username or not password:

            messagebox.showwarning(
                "Warning",
                "Please enter username and password."
            )

            return


        user = check_login(
            username,
            password
        )


        if user:

            messagebox.showinfo(
                "Login Successful",
                f"Welcome {username}!"
            )

            window.destroy()

            open_resume_analyzer(
                username
            )

        else:

            messagebox.showerror(
                "Login Failed",
                "Invalid username or password."
            )


    # ========================================================
    # LOGIN BUTTON
    # ========================================================

    login_button = tk.Button(
        window,
        text="Login",
        command=login,
        font=("Arial", 13, "bold"),
        width=20
    )

    login_button.pack(pady=15)


    # ========================================================
    # REGISTRATION WINDOW
    # ========================================================

    def open_registration():

        registration_window = tk.Toplevel(
            window
        )

        registration_window.title(
            "New Registration"
        )

        registration_window.geometry(
            "450x450"
        )


        # ----------------------------------------------------
        # TITLE
        # ----------------------------------------------------

        tk.Label(
            registration_window,
            text="New Registration",
            font=("Arial", 20, "bold")
        ).pack(pady=25)


        # ----------------------------------------------------
        # USERNAME
        # ----------------------------------------------------

        tk.Label(
            registration_window,
            text="Username",
            font=("Arial", 12)
        ).pack(pady=5)


        new_username = tk.Entry(
            registration_window,
            font=("Arial", 12),
            width=30
        )

        new_username.pack(pady=5)


        # ----------------------------------------------------
        # PASSWORD
        # ----------------------------------------------------

        tk.Label(
            registration_window,
            text="Password",
            font=("Arial", 12)
        ).pack(pady=5)


        new_password = tk.Entry(
            registration_window,
            font=("Arial", 12),
            width=30,
            show="*"
        )

        new_password.pack(pady=5)


        # ----------------------------------------------------
        # CONFIRM PASSWORD
        # ----------------------------------------------------

        tk.Label(
            registration_window,
            text="Confirm Password",
            font=("Arial", 12)
        ).pack(pady=5)


        confirm_password = tk.Entry(
            registration_window,
            font=("Arial", 12),
            width=30,
            show="*"
        )

        confirm_password.pack(pady=5)


        # ====================================================
        # REGISTER FUNCTION
        # ====================================================

        def register():

            username = new_username.get().strip()

            password = new_password.get().strip()

            confirm = confirm_password.get().strip()


            if not username or not password or not confirm:

                messagebox.showwarning(
                    "Warning",
                    "Please fill all fields."
                )

                return


            if password != confirm:

                messagebox.showerror(
                    "Error",
                    "Passwords do not match."
                )

                return


            success = register_user(
                username,
                password
            )


            if success:

                messagebox.showinfo(
                    "Success",
                    "Registration successful!"
                )

                registration_window.destroy()

            else:

                messagebox.showerror(
                    "Error",
                    "Username already exists."
                )


        # ----------------------------------------------------
        # REGISTER BUTTON
        # ----------------------------------------------------

        tk.Button(
            registration_window,
            text="Register",
            command=register,
            font=("Arial", 12, "bold"),
            width=20
        ).pack(pady=20)


        # ----------------------------------------------------
        # BACK BUTTON
        # ----------------------------------------------------

        tk.Button(
            registration_window,
            text="Back to Login",
            command=registration_window.destroy,
            font=("Arial", 11),
            width=20
        ).pack(pady=5)


    # ========================================================
    # NEW REGISTRATION BUTTON
    # ========================================================

    registration_button = tk.Button(
        window,
        text="New Registration",
        command=open_registration,
        font=("Arial", 12, "bold"),
        width=20
    )

    registration_button.pack(pady=10)
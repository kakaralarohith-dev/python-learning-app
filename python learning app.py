import customtkinter as ctk
from PIL import Image
import sqlite3

app = ctk.CTk()

connection = sqlite3.connect("python_learning.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT,
    middle_name TEXT,
    last_name TEXT,
    email TEXT UNIQUE,
    password TEXT
)
""")

connection.commit()


def login():
    print("Login Successful")


def sign_in():

    sign_window = ctk.CTkToplevel(app)
    sign_window.title("SIGN IN")
    sign_window.geometry("1200x800")
    sign_window.configure(fg_color="#FFFFFF")

    signup_frame = ctk.CTkFrame(
        sign_window,
        width=1100,
        height=750,
        fg_color="#187850",
        corner_radius=20
    )
    signup_frame.pack(pady=40)

    heading1 = ctk.CTkLabel(
        signup_frame,
        text="Register for a new user account",
        font=("Arial", 32, "bold"),
        text_color="white"
    )
    heading1.pack(pady=20)

    first_name = ctk.CTkEntry(
        signup_frame,
        width=300,
        placeholder_text="First Name"
    )
    first_name.pack(pady=10)

    middle_name = ctk.CTkEntry(
        signup_frame,
        width=300,
        placeholder_text="Middle Name"
    )
    middle_name.pack(pady=10)

    last_name = ctk.CTkEntry(
        signup_frame,
        width=300,
        placeholder_text="Last Name"
    )
    last_name.pack(pady=10)

    email = ctk.CTkEntry(
        signup_frame,
        width=300,
        placeholder_text="Email"
    )
    email.pack(pady=10)

    password = ctk.CTkEntry(
        signup_frame,
        width=300,
        placeholder_text="Password",
        show="*"
    )
    password.pack(pady=10)

    verify_password = ctk.CTkEntry(
        signup_frame,
        width=300,
        placeholder_text="Verify Password",
        show="*"
    )
    verify_password.pack(pady=10)

    # ---------- REGISTER FUNCTION ----------

    def register_user():

        first = first_name.get()
        middle = middle_name.get()
        last = last_name.get()
        user_email = email.get()
        user_password = password.get()
        verify = verify_password.get()

        if user_password != verify:
            print("Passwords do not match")
            return

        try:

            cursor.execute("""
                INSERT INTO users
                (first_name, middle_name, last_name, email, password)
                VALUES (?, ?, ?, ?, ?)
            """, (
                first,
                middle,
                last,
                user_email,
                user_password
            ))

            connection.commit()

            print("Registration Successful")

        except sqlite3.IntegrityError:
            print("Email already exists")

    # ---------- REGISTER BUTTON ----------

    register_button = ctk.CTkButton(
        signup_frame,
        text="REGISTER",
        width=250,
        command=register_user
    )
    register_button.pack(pady=20)


def login_page():

    login_window = ctk.CTkToplevel(app)
    login_window.title("Login")
    login_window.geometry("800x600")
    login_window.configure(fg_color="#F5F7FA")

    login_frame = ctk.CTkFrame(
        login_window,
        width=500,
        height=450,
        fg_color="white",
        corner_radius=20
    )
    login_frame.pack(pady=70)

    heading2 = ctk.CTkLabel(
        login_frame,
        text="LOGIN",
        font=("Arial", 30, "bold"),
        text_color="#1F3A93"
    )
    heading2.pack(pady=20)

    username = ctk.CTkEntry(
        login_frame,
        width=300,
        placeholder_text="Enter Username"
    )
    username.pack(pady=10)

    password = ctk.CTkEntry(
        login_frame,
        width=300,
        placeholder_text="Enter Password",
        show="*"
    )
    password.pack(pady=10)

    login_button = ctk.CTkButton(
        login_frame,
        text="LOGIN",
        width=250,
        command=login
    )
    login_button.pack(pady=20)

    signup_button = ctk.CTkButton(
        login_frame,
        text="Create New Account",
        width=250,
        fg_color="green",
        hover_color="darkgreen",
        command=sign_in
    )
    signup_button.pack(pady=10)


# ---------- WELCOME PAGE ----------

welcome_frame = ctk.CTkFrame(
    app,
    width=700,
    height=550,
    corner_radius=20
)
welcome_frame.pack(pady=20)

python_logo = ctk.CTkImage(
    light_image=Image.open("images/python_logo.png"),
    dark_image=Image.open("images/python_logo.png"),
    size=(200, 200)
)

logo = ctk.CTkLabel(
    welcome_frame,
    image=python_logo,
    text=""
)
logo.pack(pady=20)

title = ctk.CTkLabel(
    welcome_frame,
    text="WELCOME TO PYTHON LEARNING APP",
    font=("Arial", 32, "bold"),
    text_color="blue"
)
title.pack(pady=20)

subtitle = ctk.CTkLabel(
    welcome_frame,
    text="Learn Python from Beginner to Advanced",
    font=("Arial", 24, "bold"),
    text_color="blue"
)
subtitle.pack(pady=20)

start_button = ctk.CTkButton(
    welcome_frame,
    text="Start Learning",
    font=("Times New Roman", 32),
    width=320,
    height=65,
    fg_color="#3776AB",
    hover_color="#2D2B8A",
    text_color="white",
    corner_radius=20,
    cursor="hand2",
    command=login_page
)
start_button.pack(pady=50)


app.mainloop()
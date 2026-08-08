import tkinter as tk
from tkinter import messagebox
from db import connect_db
from dashboard import open_dashboard


def login():

    username = username_entry.get()
    password = password_entry.get()

    if username == "" or password == "":
        messagebox.showwarning(
            "Warning",
            "Please enter Username and Password."
        )
        return

    connection = connect_db()

    if connection is None:
        messagebox.showerror(
            "Database Error",
            "Could not connect to the database."
        )
        return

    cursor = connection.cursor()

    query = """
    SELECT * FROM users
    WHERE username=%s AND password=%s
    """

    cursor.execute(query, (username, password))

    user = cursor.fetchone()

    cursor.close()
    connection.close()

    if user:
        messagebox.showinfo(
            "Success",
            "Login Successful!"
        )

        window.destroy()
        open_dashboard()

    else:
        messagebox.showerror(
            "Login Failed",
            "Invalid Username or Password."
        )


# ---------------- Window ---------------- #

window = tk.Tk()

window.title("CRM Management System")
window.geometry("500x400")
window.resizable(False, False)

title = tk.Label(
    window,
    text="CRM MANAGEMENT SYSTEM",
    font=("Arial", 18, "bold")
)

title.pack(pady=20)

tk.Label(
    window,
    text="Username",
    font=("Arial", 12)
).pack()

username_entry = tk.Entry(
    window,
    width=30
)

username_entry.pack(pady=5)

tk.Label(
    window,
    text="Password",
    font=("Arial", 12)
).pack(pady=10)

password_entry = tk.Entry(
    window,
    width=30,
    show="*"
)

password_entry.pack(pady=5)

login_button = tk.Button(
    window,
    text="LOGIN",
    width=20,
    bg="green",
    fg="white",
    command=login
)

login_button.pack(pady=25)

window.mainloop()
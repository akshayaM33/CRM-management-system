import tkinter as tk
from tkinter import messagebox
from db import connect_db


def report_window():

    window = tk.Toplevel()
    window.title("CRM Reports")
    window.geometry("600x500")
    window.resizable(False, False)

    title = tk.Label(
        window,
        text="CRM REPORTS",
        font=("Arial", 22, "bold")
    )
    title.pack(pady=30)

    try:
        db = connect_db()
        cursor = db.cursor()

        # Total Customers
        cursor.execute("SELECT COUNT(*) FROM customers")
        total_customers = cursor.fetchone()[0]

        # Total Employees
        cursor.execute("SELECT COUNT(*) FROM employees")
        total_employees = cursor.fetchone()[0]

        # Total Products
        cursor.execute("SELECT COUNT(*) FROM products")
        total_products = cursor.fetchone()[0]

        # Total Sales
        cursor.execute("SELECT COUNT(*) FROM sales")
        total_sales = cursor.fetchone()[0]

        # Total Sales Amount
        cursor.execute("SELECT COALESCE(SUM(total_amount), 0) FROM sales")
        total_amount = cursor.fetchone()[0]

        cursor.close()
        db.close()

        # Display reports

        tk.Label(
            window,
            text=f"Total Customers : {total_customers}",
            font=("Arial", 14)
        ).pack(pady=10)

        tk.Label(
            window,
            text=f"Total Employees : {total_employees}",
            font=("Arial", 14)
        ).pack(pady=10)

        tk.Label(
            window,
            text=f"Total Products : {total_products}",
            font=("Arial", 14)
        ).pack(pady=10)

        tk.Label(
            window,
            text=f"Total Sales : {total_sales}",
            font=("Arial", 14)
        ).pack(pady=10)

        tk.Label(
            window,
            text=f"Total Sales Amount : ₹{total_amount}",
            font=("Arial", 14, "bold")
        ).pack(pady=10)

    except Exception as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )

    close_button = tk.Button(
        window,
        text="Close",
        width=20,
        command=window.destroy
    )
    close_button.pack(pady=25)
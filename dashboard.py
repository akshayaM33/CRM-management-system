import tkinter as tk
from customer import customer_window
from employee import employee_window
from product import product_window
from sales import sales_window
from report import report_window


def open_dashboard():

    dashboard = tk.Tk()

    dashboard.title("CRM Management System")
    dashboard.geometry("800x600")
    dashboard.resizable(False, False)

    # ---------------- HEADER ----------------

    header = tk.Frame(
        dashboard,
        height=100
    )
    header.pack(fill="x")

    title = tk.Label(
        header,
        text="CRM MANAGEMENT SYSTEM",
        font=("Arial", 24, "bold")
    )
    title.pack(pady=(25, 5))

    subtitle = tk.Label(
        header,
        text="Customer Relationship Management",
        font=("Arial", 11)
    )
    subtitle.pack()

    # ---------------- MENU AREA ----------------

    menu_frame = tk.Frame(dashboard)
    menu_frame.pack(pady=30)

    # Customers
    customer_button = tk.Button(
        menu_frame,
        text="Customers",
        width=25,
        height=2,
        command=customer_window
    )
    customer_button.grid(
        row=0,
        column=0,
        padx=20,
        pady=10
    )

    # Employees
    employee_button = tk.Button(
        menu_frame,
        text="Employees",
        width=25,
        height=2,
        command=employee_window
    )
    employee_button.grid(
        row=0,
        column=1,
        padx=20,
        pady=10
    )

    # Products
    product_button = tk.Button(
        menu_frame,
        text="Products",
        width=25,
        height=2,
        command=product_window
    )
    product_button.grid(
        row=1,
        column=0,
        padx=20,
        pady=10
    )

    # Sales
    sales_button = tk.Button(
        menu_frame,
        text="Sales",
        width=25,
        height=2,
        command=sales_window
    )
    sales_button.grid(
        row=1,
        column=1,
        padx=20,
        pady=10
    )

    # Reports
    report_button = tk.Button(
        menu_frame,
        text="Reports",
        width=25,
        height=2,
        command=report_window
    )
    report_button.grid(
        row=2,
        column=0,
        padx=20,
        pady=10
    )

    # Logout
    logout_button = tk.Button(
        menu_frame,
        text="Logout",
        width=25,
        height=2,
        command=dashboard.destroy
    )
    logout_button.grid(
        row=2,
        column=1,
        padx=20,
        pady=10
    )

    # ---------------- FOOTER ----------------

    footer = tk.Label(
        dashboard,
        text="CRM Management System | Python + Tkinter + MySQL",
        font=("Arial", 9)
    )
    footer.pack(side="bottom", pady=15)

    dashboard.mainloop()
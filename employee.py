import tkinter as tk
from tkinter import ttk, messagebox
from db import connect_db


def employee_window():

    employee = tk.Toplevel()
    employee.title("Employee Management")
    employee.geometry("950x600")
    employee.resizable(False, False)

    # ==========================
    # Title
    # ==========================

    title = tk.Label(
        employee,
        text="EMPLOYEE MANAGEMENT",
        font=("Arial", 20, "bold")
    )
    title.pack(pady=15)

    # ==========================
    # Input Frame
    # ==========================

    input_frame = tk.Frame(employee)
    input_frame.pack(pady=10)

    # Name
    tk.Label(
        input_frame,
        text="Name"
    ).grid(row=0, column=0, padx=10, pady=5)

    name_entry = tk.Entry(
        input_frame,
        width=30
    )
    name_entry.grid(row=0, column=1)

    # Department
    tk.Label(
        input_frame,
        text="Department"
    ).grid(row=1, column=0, padx=10, pady=5)

    department_entry = tk.Entry(
        input_frame,
        width=30
    )
    department_entry.grid(row=1, column=1)

    # Phone
    tk.Label(
        input_frame,
        text="Phone"
    ).grid(row=2, column=0, padx=10, pady=5)

    phone_entry = tk.Entry(
        input_frame,
        width=30
    )
    phone_entry.grid(row=2, column=1)

    # Email
    tk.Label(
        input_frame,
        text="Email"
    ).grid(row=3, column=0, padx=10, pady=5)

    email_entry = tk.Entry(
        input_frame,
        width=30
    )
    email_entry.grid(row=3, column=1)
    # ==========================
    # Functions
    # ==========================

    def clear_fields():
        name_entry.delete(0, tk.END)
        department_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)

    def load_employees():

        for item in employee_table.get_children():
            employee_table.delete(item)

        connection = connect_db()

        if connection is None:
            return

        cursor = connection.cursor()

        cursor.execute("SELECT * FROM employees")

        records = cursor.fetchall()

        for record in records:
            employee_table.insert("", tk.END, values=record)

        cursor.close()
        connection.close()

    def add_employee():

        name = name_entry.get()
        department = department_entry.get()
        phone = phone_entry.get()
        email = email_entry.get()

        if name == "":
            messagebox.showwarning(
                "Warning",
                "Please enter employee name."
            )
            return

        connection = connect_db()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
        INSERT INTO employees
        (name, department, phone, email)
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (name, department, phone, email)
        )

        connection.commit()

        cursor.close()
        connection.close()

        messagebox.showinfo(
            "Success",
            "Employee added successfully!"
        )

        clear_fields()
        load_employees()

    def select_employee(event):

        selected = employee_table.selection()

        if not selected:
            return

        item = employee_table.item(selected[0])
        values = item["values"]

        clear_fields()

        name_entry.insert(0, values[1])
        department_entry.insert(0, values[2])
        phone_entry.insert(0, values[3])
        email_entry.insert(0, values[4])

    def update_employee():

        selected = employee_table.selection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Please select an employee."
            )
            return

        item = employee_table.item(selected[0])
        employee_id = item["values"][0]

        connection = connect_db()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
        UPDATE employees
        SET name=%s,
            department=%s,
            phone=%s,
            email=%s
        WHERE employee_id=%s
        """

        cursor.execute(
            query,
            (
                name_entry.get(),
                department_entry.get(),
                phone_entry.get(),
                email_entry.get(),
                employee_id
            )
        )

        connection.commit()

        cursor.close()
        connection.close()

        messagebox.showinfo(
            "Success",
            "Employee updated successfully!"
        )

        clear_fields()
        load_employees()    
    def delete_employee():

        selected = employee_table.selection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Please select an employee."
            )
            return

        item = employee_table.item(selected[0])
        employee_id = item["values"][0]

        connection = connect_db()

        if connection is None:
            return

        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM employees WHERE employee_id=%s",
            (employee_id,)
        )

        connection.commit()

        cursor.close()
        connection.close()

        messagebox.showinfo(
            "Success",
            "Employee deleted successfully!"
        )

        clear_fields()
        load_employees()

    # ==========================
    # Buttons
    # ==========================

    button_frame = tk.Frame(employee)
    button_frame.pack(pady=15)

    tk.Button(
        button_frame,
        text="Add",
        width=12,
        command=add_employee
    ).grid(row=0, column=0, padx=5)

    tk.Button(
        button_frame,
        text="Update",
        width=12,
        command=update_employee
    ).grid(row=0, column=1, padx=5)

    tk.Button(
        button_frame,
        text="Delete",
        width=12,
        command=delete_employee
    ).grid(row=0, column=2, padx=5)

    tk.Button(
        button_frame,
        text="Clear",
        width=12,
        command=clear_fields
    ).grid(row=0, column=3, padx=5)

    # ==========================
    # Employee Table
    # ==========================

    table_frame = tk.Frame(employee)
    table_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

    columns = (
        "ID",
        "Name",
        "Department",
        "Phone",
        "Email"
    )

    employee_table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    for column in columns:
        employee_table.heading(column, text=column)
        employee_table.column(column, width=170)

    employee_table.pack(fill=tk.BOTH, expand=True)

    employee_table.bind(
        "<ButtonRelease-1>",
        select_employee
    )

    load_employees()    
import tkinter as tk
from tkinter import ttk, messagebox
from db import connect_db


def customer_window():

    customer = tk.Toplevel()
    customer.title("Customer Management")
    customer.geometry("950x600")
    customer.resizable(False, False)

    # ==========================
    # Title
    # ==========================

    title = tk.Label(
        customer,
        text="CUSTOMER MANAGEMENT",
        font=("Arial", 20, "bold")
    )
    title.pack(pady=15)

    # ==========================
    # Input Frame
    # ==========================

    input_frame = tk.Frame(customer)
    input_frame.pack(pady=10)

    # Name
    tk.Label(input_frame, text="Name").grid(row=0, column=0, padx=10, pady=5)
    name_entry = tk.Entry(input_frame, width=30)
    name_entry.grid(row=0, column=1)

    # Phone
    tk.Label(input_frame, text="Phone").grid(row=1, column=0, padx=10, pady=5)
    phone_entry = tk.Entry(input_frame, width=30)
    phone_entry.grid(row=1, column=1)

    # Email
    tk.Label(input_frame, text="Email").grid(row=2, column=0, padx=10, pady=5)
    email_entry = tk.Entry(input_frame, width=30)
    email_entry.grid(row=2, column=1)

    # Address
    tk.Label(input_frame, text="Address").grid(row=3, column=0, padx=10, pady=5)
    address_entry = tk.Entry(input_frame, width=30)
    address_entry.grid(row=3, column=1)
       # ==========================
    # Functions
    # ==========================

    def clear_fields():
        name_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
        address_entry.delete(0, tk.END)

    def load_customers():

        for item in customer_table.get_children():
            customer_table.delete(item)

        connection = connect_db()

        if connection is None:
            return

        cursor = connection.cursor()

        cursor.execute("SELECT * FROM customers")

        records = cursor.fetchall()

        for record in records:
            customer_table.insert("", tk.END, values=record)

        cursor.close()
        connection.close()

    def add_customer():

        name = name_entry.get()
        phone = phone_entry.get()
        email = email_entry.get()
        address = address_entry.get()

        if name == "":
            messagebox.showwarning(
                "Warning",
                "Please enter customer name."
            )
            return

        connection = connect_db()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
        INSERT INTO customers(name, phone, email, address)
        VALUES(%s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (name, phone, email, address)
        )

        connection.commit()

        cursor.close()
        connection.close()

        messagebox.showinfo(
            "Success",
            "Customer added successfully!"
        )

        clear_fields()
        load_customers()

    def select_customer(event):

        selected = customer_table.selection()

        if not selected:
            return

        item = customer_table.item(selected[0])
        values = item["values"]

        clear_fields()

        name_entry.insert(0, values[1])
        phone_entry.insert(0, values[2])
        email_entry.insert(0, values[3])
        address_entry.insert(0, values[4])

    def update_customer():

        selected = customer_table.selection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Please select a customer."
            )
            return

        item = customer_table.item(selected[0])
        customer_id = item["values"][0]

        connection = connect_db()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
        UPDATE customers
        SET name=%s,
            phone=%s,
            email=%s,
            address=%s
        WHERE customer_id=%s
        """

        cursor.execute(
            query,
            (
                name_entry.get(),
                phone_entry.get(),
                email_entry.get(),
                address_entry.get(),
                customer_id
            )
        )

        connection.commit()

        cursor.close()
        connection.close()

        messagebox.showinfo(
            "Success",
            "Customer updated successfully!"
        )

        clear_fields()
        load_customers() 
    def delete_customer():

        selected = customer_table.selection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Please select a customer."
            )
            return

        item = customer_table.item(selected[0])
        customer_id = item["values"][0]

        connection = connect_db()

        if connection is None:
            return

        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM customers WHERE customer_id=%s",
            (customer_id,)
        )

        connection.commit()

        cursor.close()
        connection.close()

        messagebox.showinfo(
            "Success",
            "Customer deleted successfully!"
        )

        clear_fields()
        load_customers()

    # ==========================
    # Buttons
    # ==========================

    button_frame = tk.Frame(customer)
    button_frame.pack(pady=15)

    tk.Button(
        button_frame,
        text="Add",
        width=12,
        command=add_customer
    ).grid(row=0, column=0, padx=5)

    tk.Button(
        button_frame,
        text="Update",
        width=12,
        command=update_customer
    ).grid(row=0, column=1, padx=5)

    tk.Button(
        button_frame,
        text="Delete",
        width=12,
        command=delete_customer
    ).grid(row=0, column=2, padx=5)

    tk.Button(
        button_frame,
        text="Clear",
        width=12,
        command=clear_fields
    ).grid(row=0, column=3, padx=5)

    # ==========================
    # Customer Table
    # ==========================

    table_frame = tk.Frame(customer)
    table_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

    columns = (
        "ID",
        "Name",
        "Phone",
        "Email",
        "Address"
    )

    customer_table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    for column in columns:
        customer_table.heading(column, text=column)
        customer_table.column(column, width=170)

    customer_table.pack(fill=tk.BOTH, expand=True)

    customer_table.bind(
        "<ButtonRelease-1>",
        select_customer
    )

    load_customers()
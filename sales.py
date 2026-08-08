import tkinter as tk
from tkinter import messagebox
from db import connect_db


def sales_window():

    window = tk.Toplevel()
    window.title("Sales Management")
    window.geometry("700x650")
    window.resizable(False, False)

    title = tk.Label(
        window,
        text="SALES MANAGEMENT",
        font=("Arial", 20, "bold")
    )
    title.pack(pady=20)

    # Sale ID
    tk.Label(window, text="Sale ID").pack()
    sale_id_entry = tk.Entry(window, width=40)
    sale_id_entry.pack(pady=5)

    # Customer Name
    tk.Label(window, text="Customer Name").pack()
    customer_entry = tk.Entry(window, width=40)
    customer_entry.pack(pady=5)

    # Product Name
    tk.Label(window, text="Product Name").pack()
    product_entry = tk.Entry(window, width=40)
    product_entry.pack(pady=5)

    # Quantity
    tk.Label(window, text="Quantity").pack()
    quantity_entry = tk.Entry(window, width=40)
    quantity_entry.pack(pady=5)

    # Total Amount
    tk.Label(window, text="Total Amount").pack()
    total_entry = tk.Entry(window, width=40)
    total_entry.pack(pady=5)


    # ---------------- ADD SALE ----------------

    def add_sale():

        customer_name = customer_entry.get()
        product_name = product_entry.get()
        quantity = quantity_entry.get()
        total_amount = total_entry.get()

        if (
            customer_name == ""
            or product_name == ""
            or quantity == ""
            or total_amount == ""
        ):
            messagebox.showwarning(
                "Warning",
                "Please fill all fields"
            )
            return

        try:
            db = connect_db()
            cursor = db.cursor()

            query = """
                INSERT INTO sales
                (customer_name, product_name, quantity, total_amount)
                VALUES (%s, %s, %s, %s)
            """

            cursor.execute(
                query,
                (
                    customer_name,
                    product_name,
                    quantity,
                    total_amount
                )
            )

            db.commit()

            cursor.close()
            db.close()

            messagebox.showinfo(
                "Success",
                "Sale added successfully"
            )

            sale_id_entry.delete(0, tk.END)
            customer_entry.delete(0, tk.END)
            product_entry.delete(0, tk.END)
            quantity_entry.delete(0, tk.END)
            total_entry.delete(0, tk.END)

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )


    # ---------------- VIEW SALES ----------------

    def view_sales():

        try:
            db = connect_db()
            cursor = db.cursor()

            cursor.execute("""
                SELECT
                    sale_id,
                    customer_name,
                    product_name,
                    quantity,
                    total_amount
                FROM sales
            """)

            sales = cursor.fetchall()

            cursor.close()
            db.close()

            view_window = tk.Toplevel(window)
            view_window.title("View Sales")
            view_window.geometry("800x400")

            tk.Label(
                view_window,
                text="SALES LIST",
                font=("Arial", 18, "bold")
            ).pack(pady=15)

            table_frame = tk.Frame(view_window)
            table_frame.pack(pady=10)

            headings = [
                "Sale ID",
                "Customer Name",
                "Product Name",
                "Quantity",
                "Total Amount"
            ]

            for column, heading in enumerate(headings):

                tk.Label(
                    table_frame,
                    text=heading,
                    font=("Arial", 10, "bold"),
                    width=15,
                    relief="solid"
                ).grid(
                    row=0,
                    column=column
                )

            for row_number, sale in enumerate(sales, start=1):

                for column_number, value in enumerate(sale):

                    tk.Label(
                        table_frame,
                        text=value,
                        width=15,
                        relief="solid"
                    ).grid(
                        row=row_number,
                        column=column_number
                    )

            if not sales:

                tk.Label(
                    view_window,
                    text="No sales found."
                ).pack(pady=20)

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )


    # ---------------- UPDATE SALE ----------------

    def update_sale():

        sale_id = sale_id_entry.get()
        customer_name = customer_entry.get()
        product_name = product_entry.get()
        quantity = quantity_entry.get()
        total_amount = total_entry.get()

        if (
            sale_id == ""
            or customer_name == ""
            or product_name == ""
            or quantity == ""
            or total_amount == ""
        ):
            messagebox.showwarning(
                "Warning",
                "Please fill all fields"
            )
            return

        try:
            db = connect_db()
            cursor = db.cursor()

            query = """
                UPDATE sales
                SET customer_name = %s,
                    product_name = %s,
                    quantity = %s,
                    total_amount = %s
                WHERE sale_id = %s
            """

            cursor.execute(
                query,
                (
                    customer_name,
                    product_name,
                    quantity,
                    total_amount,
                    sale_id
                )
            )

            db.commit()

            if cursor.rowcount == 0:

                messagebox.showwarning(
                    "Warning",
                    "Sale ID not found"
                )

            else:

                messagebox.showinfo(
                    "Success",
                    "Sale updated successfully"
                )

            cursor.close()
            db.close()

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )


    # ---------------- DELETE SALE ----------------

    def delete_sale():

        sale_id = sale_id_entry.get()

        if sale_id == "":
            messagebox.showwarning(
                "Warning",
                "Enter Sale ID"
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this sale?"
        )

        if not confirm:
            return

        try:
            db = connect_db()
            cursor = db.cursor()

            cursor.execute(
                "DELETE FROM sales WHERE sale_id = %s",
                (sale_id,)
            )

            db.commit()

            if cursor.rowcount == 0:

                messagebox.showwarning(
                    "Warning",
                    "Sale ID not found"
                )

            else:

                messagebox.showinfo(
                    "Success",
                    "Sale deleted successfully"
                )

            cursor.close()
            db.close()

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )


    # ---------------- BUTTONS ----------------

    tk.Button(
        window,
        text="Add Sale",
        width=20,
        command=add_sale
    ).pack(pady=7)

    tk.Button(
        window,
        text="View Sales",
        width=20,
        command=view_sales
    ).pack(pady=7)

    tk.Button(
        window,
        text="Update Sale",
        width=20,
        command=update_sale
    ).pack(pady=7)

    tk.Button(
        window,
        text="Delete Sale",
        width=20,
        command=delete_sale
    ).pack(pady=7)

    tk.Button(
        window,
        text="Close",
        width=20,
        command=window.destroy
    ).pack(pady=7)
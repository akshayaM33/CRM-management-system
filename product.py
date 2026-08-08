import tkinter as tk
from tkinter import messagebox
from db import connect_db


def product_window():

    window = tk.Toplevel()
    window.title("Product Management")
    window.geometry("700x600")
    window.resizable(False, False)

    title = tk.Label(
        window,
        text="PRODUCT MANAGEMENT",
        font=("Arial", 20, "bold")
    )
    title.pack(pady=20)

    # Product ID
    tk.Label(window, text="Product ID").pack()
    product_id_entry = tk.Entry(window, width=40)
    product_id_entry.pack(pady=5)

    # Product Name
    tk.Label(window, text="Product Name").pack()
    product_name_entry = tk.Entry(window, width=40)
    product_name_entry.pack(pady=5)

    # Price
    tk.Label(window, text="Price").pack()
    price_entry = tk.Entry(window, width=40)
    price_entry.pack(pady=5)

    # Quantity
    tk.Label(window, text="Quantity").pack()
    quantity_entry = tk.Entry(window, width=40)
    quantity_entry.pack(pady=5)


    # ---------------- ADD PRODUCT ----------------

    def add_product():

        product_name = product_name_entry.get()
        price = price_entry.get()
        quantity = quantity_entry.get()

        if product_name == "" or price == "" or quantity == "":
            messagebox.showwarning(
                "Warning",
                "Please fill all fields"
            )
            return

        try:
            db = connect_db()
            cursor = db.cursor()

            query = """
                INSERT INTO products
                (product_name, price, quantity)
                VALUES (%s, %s, %s)
            """

            cursor.execute(
                query,
                (product_name, price, quantity)
            )

            db.commit()

            cursor.close()
            db.close()

            messagebox.showinfo(
                "Success",
                "Product added successfully"
            )

            product_id_entry.delete(0, tk.END)
            product_name_entry.delete(0, tk.END)
            price_entry.delete(0, tk.END)
            quantity_entry.delete(0, tk.END)

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )


    # ---------------- VIEW PRODUCTS ----------------

    def view_products():

        try:
            db = connect_db()
            cursor = db.cursor()

            cursor.execute(
                "SELECT product_id, product_name, price, quantity FROM products"
            )

            products = cursor.fetchall()

            cursor.close()
            db.close()

            view_window = tk.Toplevel(window)
            view_window.title("View Products")
            view_window.geometry("650x400")

            tk.Label(
                view_window,
                text="PRODUCT LIST",
                font=("Arial", 18, "bold")
            ).pack(pady=15)

            table_frame = tk.Frame(view_window)
            table_frame.pack(pady=10)

            headings = [
                "Product ID",
                "Product Name",
                "Price",
                "Quantity"
            ]

            for column, heading in enumerate(headings):

                tk.Label(
                    table_frame,
                    text=heading,
                    font=("Arial", 10, "bold"),
                    width=15,
                    relief="solid"
                ).grid(row=0, column=column)

            for row_number, product in enumerate(products, start=1):

                for column_number, value in enumerate(product):

                    tk.Label(
                        table_frame,
                        text=value,
                        width=15,
                        relief="solid"
                    ).grid(
                        row=row_number,
                        column=column_number
                    )

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )


    # ---------------- UPDATE PRODUCT ----------------

    def update_product():

        product_id = product_id_entry.get()
        product_name = product_name_entry.get()
        price = price_entry.get()
        quantity = quantity_entry.get()

        if (
            product_id == ""
            or product_name == ""
            or price == ""
            or quantity == ""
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
                UPDATE products
                SET product_name = %s,
                    price = %s,
                    quantity = %s
                WHERE product_id = %s
            """

            cursor.execute(
                query,
                (
                    product_name,
                    price,
                    quantity,
                    product_id
                )
            )

            db.commit()

            if cursor.rowcount == 0:

                messagebox.showwarning(
                    "Warning",
                    "Product ID not found"
                )

            else:

                messagebox.showinfo(
                    "Success",
                    "Product updated successfully"
                )

            cursor.close()
            db.close()

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )


    # ---------------- DELETE PRODUCT ----------------

    def delete_product():

        product_id = product_id_entry.get()

        if product_id == "":
            messagebox.showwarning(
                "Warning",
                "Enter Product ID"
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this product?"
        )

        if not confirm:
            return

        try:

            db = connect_db()
            cursor = db.cursor()

            cursor.execute(
                "DELETE FROM products WHERE product_id = %s",
                (product_id,)
            )

            db.commit()

            if cursor.rowcount == 0:

                messagebox.showwarning(
                    "Warning",
                    "Product ID not found"
                )

            else:

                messagebox.showinfo(
                    "Success",
                    "Product deleted successfully"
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
        text="Add Product",
        width=20,
        command=add_product
    ).pack(pady=8)

    tk.Button(
        window,
        text="View Products",
        width=20,
        command=view_products
    ).pack(pady=8)

    tk.Button(
        window,
        text="Update Product",
        width=20,
        command=update_product
    ).pack(pady=8)

    tk.Button(
        window,
        text="Delete Product",
        width=20,
        command=delete_product
    ).pack(pady=8)

    tk.Button(
        window,
        text="Close",
        width=20,
        command=window.destroy
    ).pack(pady=8)
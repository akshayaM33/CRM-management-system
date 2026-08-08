import mysql.connector
from config import HOST, PORT, USER, PASSWORD, DATABASE


def connect_db():
    try:
        connection = mysql.connector.connect(
            host=HOST,
            port=PORT,
            user=USER,
            password=PASSWORD,
            database=DATABASE
        )

        if connection.is_connected():
            print("✅ Database Connected Successfully!")

        return connection

    except mysql.connector.Error as e:
        print("❌ Database Error:", e)
        return None
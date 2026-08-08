from db import connect_db

connection = connect_db()

if connection:
    print("✅ Connection Successful")
    connection.close()
else:
    print("❌ Connection Failed")
import mysql.connector
from mysql.connector import Error

def get_db():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",           # Your password is empty
            database="digital_complaint_system",
            auth_plugin='mysql_native_password'   # helps avoid common auth issues
        )

        if connection.is_connected():
            return connection

    except Error as e:
        print("Database Connection Failed:", e)
        return None

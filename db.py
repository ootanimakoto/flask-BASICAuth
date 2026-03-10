import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="NewPassword123!",
        database="flask_login"
    )

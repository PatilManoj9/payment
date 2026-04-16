import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="patilmanoj@@@12",
        database="payment_db"
    )

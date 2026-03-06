import mysql.connector

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Mail@1719",   # <-- change this
    "database": "travel_db"
}

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Mail@1719",
        database="travel_db",
        connection_timeout=5
    )
    

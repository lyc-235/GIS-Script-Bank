import psycopg
from getpass import getpass

database_name = input("Database name: ")
username = input("User name: ")
password = getpass("Password: ")

db = psycopg.connect(
    host="localhost",
    port=5432,
    dbname=database_name,
    user=username,
    password=password
)

cursor = db.cursor()

cursor.execute("SELECT current_database(), current_user")

print(cursor.fetchone())

cursor.close()
db.close()
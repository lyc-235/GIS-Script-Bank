# Problem: Database passwords should not be written in shared code.
# Purpose: Connect to a local PostgreSQL database without storing the password in code.
# Input: Database name, user name and password entered at run time.
# Output: Current database and user printed to the console.
# Requires: psycopg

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
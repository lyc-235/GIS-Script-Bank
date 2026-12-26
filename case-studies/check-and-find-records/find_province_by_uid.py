# Problem: A province name needs to be found from its unique identifier.
# Purpose: Load province records from CSV into SQLite and find a province by its UID.
# Input: province.csv.
# Output: Matching province name; the database is in memory and is not saved.
# Requires: csv, sqlite3

import csv
import sqlite3

db = sqlite3.connect(':memory:')
cur = db.cursor()
cur.execute("""
    CREATE TABLE province (
        identifier INTEGER PRIMARY KEY,
        province_uid INTEGER UNIQUE NOT NULL,
        province_name TEXT NOT NULL
        )
    """)


insert = """
    INSERT INTO province (identifier, province_uid, province_name)
    VALUES (:id, :uid, :name)
"""
with open("province.csv", encoding="utf-8", newline="") as source:
    for row in csv.DictReader(source):
        values = {"id": int(row["identifier"]),
                  "uid": int(row["province_uid"]),
                  "name": row["province_name"]}
        cur.execute(insert, values)
db.commit()

query = "SELECT province_name FROM province WHERE province_uid = :wanted"
cur.execute(query, {"wanted": 12})
result = cur.fetchone()
print(result)
db.close()
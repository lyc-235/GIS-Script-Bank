# Problem: Loading a whole table at once can use too much memory.
# Purpose: List the tables in a SQLite database and read records in small batches.
# Input: mini_census.sqlite, table practice_stop.
# Output: Table names and batches of stop numbers printed to the console.
# Requires: sqlite3

import sqlite3
db = sqlite3.connect("mini_census.sqlite")
cursor = db.execute("SELECT name FROM sqlite_master WHERE type='table';")
for row in cursor:
    print(row[0])
cursor = db.execute("SELECT stop_number FROM practice_stop ORDER BY stop_number")
batch_size = 2
print(cursor.fetchmany(batch_size))
print(cursor.fetchmany(batch_size))
print(cursor.fetchmany(batch_size))
print(cursor.fetchmany(batch_size))
db.close()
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
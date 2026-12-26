# Problem: Crop records stored in SQLite need to be copied into PostgreSQL.
# Purpose: Transfer crop records from SQLite to PostgreSQL in batches.
# Input: mini_census.sqlite, table crop; PostgreSQL password entered at run time.
# Output: Temporary table crop_transfer, removed when the connection closes.
# Requires: sqlite3, psycopg

import sqlite3
import psycopg
from getpass import getpass
source = sqlite3.connect("mini_census.sqlite")
cursor = source.execute("SELECT * FROM crop")
cursor = source.execute("PRAGMA table_info(crop)")
for row in cursor:
    print(row)

reader = source.execute(
    "SELECT identifier,crop_name FROM crop ORDER BY identifier")

password = getpass("Database Password: ")
with psycopg.connect(
    host="localhost",
    port=5432,
    dbname="postgres",
    user="postgres",
    password=password
) as target:
    with target.cursor() as writer:
      writer.execute(
          "CREATE TEMP TABLE crop_transfer "
          "(id INT PRIMARY KEY, name TEXT)"
        )       
      batch = reader.fetchmany(1)
     

        # Transfer data
      while batch:

            print("in Python", batch)

            writer.executemany(
                "INSERT INTO crop_transfer VALUES (%s, %s)",
                batch
            )

            batch = reader.fetchmany(1)

        # Verify the target table
            writer.execute(
            "SELECT id, name FROM crop_transfer ORDER BY id"
        )
            print(writer.fetchall())

# Close the source database
source.close()
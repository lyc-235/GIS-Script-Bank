# Problem: CSV values are read as text, so numeric columns may need converting before use.
# Purpose: Read a province CSV file row by row and check the data type of a column.
# Input: province.csv.
# Output: Header, rows and value types printed to the console.
# Requires: csv

import csv
with open("province.csv", encoding="utf-8", newline="") as source:
    reader = csv.reader (source)
    header = next(reader)
   
    print(header)
    for row in reader:
        print(row)
        print(row[1], type(row[1]))
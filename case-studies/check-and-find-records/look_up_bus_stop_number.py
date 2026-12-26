# Problem: A stop's name and number need to stay together so either can be looked up.
# Purpose: Store a bus stop as a Python dictionary and look up a value.
# Input: Stop name and number written in the script.
# Output: Stop number printed to the console.
# Requires: None

name = "Library"
number = "0121"
stop = {"name": name, "number": number}
print(stop["number"])
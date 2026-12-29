# Import pandas using its convertional alias
import pandas as pd

# Create a dictionary containing municipal asset records
data = {
    "asset_id": ["H001","H002","V001"],
    "type": ["Hydrant", "Hydrant", "Valve"],
    "cost": [100,200,300]
}

# Convert the dictionary into a DataFrame
df = pd.DataFrame(data)

# Display the complete table
print(df)

# Extract the cost colum
cost = df["cost"]

# Display the selected column
print(cost)

# Check the data structure of the complete table
print(type(df))

# Check the data structure of a single coilum
print(type(cost))

# import the path managemnet tool
from pathlib import Path

# Locate the folder contaning this python script
root = Path(__file__).resolve().parent

# Define the input CSV file
file = root / "work_orders.csv"

# Read the CSV file and preserve asset IDs as text
orders = pd.read_csv(
    file,
    dtype={"asset_id": "string"}
)

# Disply the complete work order table
print(orders)

# Display the first five records
print(orders.head())

# Display the last three records
print(orders.tail(3))

# Display the number of rows and columns
print(orders.shape)

# Display all field names
print(orders.columns)

# Display the data type of each field
print(orders.dtypes)

# Display a summary of the DataFrame
orders.info()

# Select the asset ID colum
print(orders["asset_id"])

# Sekect the work order ID and asset ID columns
print(orders[["order_id", "asset_id"]])

# Create a list of field names
fields = ["order_id", "asset_id"]

# Select the fileds stored in the list
print(orders[fields])

# Select By Attributes
# Check whether each work order is open
condition = orders["status"] == "Open"

# Display the Biilean result for each record
print(condition)

# Data Clean

# Check whether each asset ID is missing
print(orders["asset_id"].isna())

# Identify records with missing asset IDs
missing_id = orders["asset_id"].isna()

# Display only records with missing asset IDs
print(orders[missing_id])

# Count missing values in each column
print(orders.isna().sum())

# Identify all copies of completely duplicated records
duplicates = orders.duplicated(keep=False)

# Display the duplicated records
print(orders[duplicates])

# Remove repeated copies of identical records
clean = orders.drop_duplicates()

# Compare the original and cleaned table sizes
print("Original:", orders.shape)
print("Cleaned:", clean.shape)

# Calculate the total repair cost
print("Total:", df["cost"].sum())

# Calculate the average repair cost
print("Mean:", df["cost"].mean())

# Find the highest repair cost
print("Maximum:", df["cost"].max())

# Find the lowest repair cost
print("Minimum:", df["cost"].min())

# Count non-missing cost values
print("Count:", df["cost"].count())

# Calculate the estimated cost with a 10 percent contingency
df["estimated_cost"] = df["cost"] * 1.10

# Display the updated attribute table
print(df)

# Group records by asset type and sum the repair costs
summary = df.groupby("type")["cost"].sum()

# Display the grouped statistics
print(summary)

# Count the number of work orders in each zone
zone_count = clean.groupby("zone").size()

# Display the work order count for each zone
print(zone_count)

# Define the output file path
output = root / "clean_work_orders.csv"

# Export the cleaned table without the pandas index
clean.to_csv(output, index=False)

# Display the output location
print("Saved to:", output)

# Read the exported CSV file again
check = pd.read_csv(
    output,
    dtype={"asset_id": "string"}
)

# Verify the exported table
print(check.shape)
print(check)
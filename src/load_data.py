import pandas as pd
import sqlite3

# Load CSV
df = pd.read_csv("data/expenses.csv")

# Connect Database
connection = sqlite3.connect("expense_tracker.db")

# Store Data
df.to_sql(
    "expenses",
    connection,
    if_exists="replace",
    index=False
)

connection.close()

print("CSV Data Loaded Successfully")
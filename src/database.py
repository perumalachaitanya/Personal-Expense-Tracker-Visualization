import sqlite3

# Connect Database
connection = sqlite3.connect("expense_tracker.db")

cursor = connection.cursor()

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    category TEXT,
    amount REAL,
    payment_method TEXT,
    description TEXT
)
""")

connection.commit()

connection.close()

print("Database Created Successfully")
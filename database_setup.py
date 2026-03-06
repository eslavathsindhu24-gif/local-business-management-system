import sqlite3

conn = sqlite3.connect("business.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
quantity INTEGER,
price REAL
)
""")

conn.commit()
conn.close()

print("Database Created Successfully")
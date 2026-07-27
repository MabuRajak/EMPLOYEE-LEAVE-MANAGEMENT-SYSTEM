import sqlite3

conn = sqlite3.connect("employee_leave.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees(
    emp_id TEXT PRIMARY KEY,
    name TEXT,
    department TEXT,
    leave_balance INTEGER DEFAULT 30
)
""")

conn.commit()
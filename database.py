import sqlite3

conn = sqlite3.connect("students.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
)
""")

cursor.execute("DELETE FROM students")
cursor.execute("DELETE FROM sqlite_sequence WHERE name='students'")


students = [
    ("Ahmed",),
    ("Farhan",),
    ("Zoya",),
    ("Kiran",),
    ("Imran",),
    ("Nazia",),
    ("Tariq",),
    ("Sameer",),
    ("Ameen",),
    ("Hina",)
]
cursor.executemany("INSERT INTO students (name) VALUES (?)", students)

conn.commit()

conn.close()

print("Database created successfully")

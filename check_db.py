import sqlite3

conn = sqlite3.connect('names.db')
cursor = conn.cursor()

cursor.execute("SELECT * FROM names")
rows = cursor.fetchall()

print(rows)

conn.close()

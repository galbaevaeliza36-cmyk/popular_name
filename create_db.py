import sqlite3

# Подключаемся к базе
conn = sqlite3.connect('names.db')
cursor = conn.cursor()

# Создаем таблицу
cursor.execute("""
CREATE TABLE IF NOT EXISTS names (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    year INTEGER,
    name TEXT,
    gender TEXT,
    region TEXT,
    count INTEGER
)
""")

conn.commit()
conn.close()

print("База и таблица созданы")

import pandas as pd
import sqlite3

# Читаем CSV
df = pd.read_csv('data/names_kg.csv')

# Подключаемся к SQLite
conn = sqlite3.connect('names.db')

# Загружаем в таблицу
df.rename(columns={
    'Год': 'year',
    'Имя': 'name',
    'Пол': 'gender',
    'Регион': 'region',
    'Количество': 'count'
}, inplace=True)

df.to_sql('names', conn, if_exists='append', index=False)

conn.close()

print("Данные загружены в SQLite")

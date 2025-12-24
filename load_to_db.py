import pandas as pd
import sqlite3

df = pd.read_csv('data/full_names_kg.csv')
df.rename(columns={
    'Год':'year','Имя':'name','Пол':'gender','Регион':'region','Количество':'count'
}, inplace=True)

conn = sqlite3.connect('names.db')
df.to_sql('names', conn, if_exists='replace', index=False)
conn.close()
print("✅ Все имена загружены в базу!")

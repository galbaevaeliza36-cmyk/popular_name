import sqlite3
import pandas as pd

conn = sqlite3.connect('names.db')

query = """
SELECT name, SUM(count) AS total
FROM names
GROUP BY name
ORDER BY total DESC
"""

df = pd.read_sql(query, conn)
conn.close()

print(df)

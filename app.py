import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Популярность имён по областям Кыргызстана", layout="wide")
st.title("📊 Популярность имён по областям Кыргызстана")

# Подключение к базе
conn = sqlite3.connect('names.db')

# --- Фильтры ---
years = pd.read_sql("SELECT DISTINCT year FROM names ORDER BY year", conn)
selected_year = st.selectbox("Выберите год", years['year'])

genders = st.selectbox("Выберите пол", ["Все", "М", "Ж"])

regions = pd.read_sql("SELECT DISTINCT region FROM names", conn)
regions_list = ["Все"] + regions['region'].tolist()
selected_region = st.selectbox("Выберите регион", regions_list)

# --- Топ-10 имён ---
query = f"SELECT name, SUM(count) AS total FROM names WHERE year={selected_year}"
if genders != "Все":
    query += f" AND gender='{genders}'"
if selected_region != "Все":
    query += f" AND region='{selected_region}'"
query += " GROUP BY name ORDER BY total DESC LIMIT 10"

top_names = pd.read_sql(query, conn)
st.subheader(f"Топ-10 имён в {selected_year} ({'Все регионы' if selected_region == 'Все' else selected_region})")
st.dataframe(top_names)

# --- Мульти-выбор имён для сравнения ---
name_options = pd.read_sql("SELECT DISTINCT name FROM names ORDER BY name", conn)
selected_names = st.multiselect(
    "Выберите имена для сравнения",
    name_options['name'].tolist(),
    default=top_names['name'].tolist()
)

# --- График популярности по годам ---
if selected_names:
    chart_query = f"SELECT year, name, SUM(count) AS total FROM names WHERE name IN ({','.join(['?'] * len(selected_names))})"
    params = selected_names

    if genders != "Все":
        chart_query += " AND gender=?"
        params.append(genders)
    if selected_region != "Все":
        chart_query += " AND region=?"
        params.append(selected_region)

    chart_query += " GROUP BY year, name ORDER BY year"
    chart_data = pd.read_sql(chart_query, conn, params=params)

    # Рассчёт относительной популярности
    total_per_year = pd.read_sql(f"SELECT year, SUM(count) as total_year FROM names GROUP BY year", conn)
    chart_data = chart_data.merge(total_per_year, on='year')
    chart_data['popularity_percent'] = chart_data['total'] / chart_data['total_year'] * 100

    fig = px.line(
        chart_data,
        x='year',
        y='popularity_percent',
        color='name',
        markers=True,
        title="Популярность выбранных имён (%) по годам и регионам"
    )
    st.plotly_chart(fig, use_container_width=True)

conn.close()

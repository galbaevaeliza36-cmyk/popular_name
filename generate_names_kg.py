import pandas as pd
import random

years = list(range(1900, 2024))
regions = ['Бишкек','Ош','Чуй','Нарын','Талас','Джалал-Абад','Баткен','Иссык-Куль']

# Пример популярных имен (можно расширять)
male_names = ['Алишер','Бек','Айдар','Нурбек','Эржан']
female_names = ['Айзада','Мадина','Айпери','Айгуль','Салтанат']

data = []

for year in years:
    for region in regions:
        # случайное количество для каждого имени
        for name in male_names:
            count = random.randint(20, 150)
            data.append([year, name, 'М', region, count])
        for name in female_names:
            count = random.randint(20, 150)
            data.append([year, name, 'Ж', region, count])

# Создаем DataFrame
df = pd.DataFrame(data, columns=['Год','Имя','Пол','Регион','Количество'])

# Сохраняем CSV
df.to_csv('data/full_names_kg.csv', index=False, encoding='utf-8-sig')
print("✅ CSV с именами с 2020 по 2023 создан!")

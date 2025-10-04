#"en.openbeautyfacts.org.products.csv",
import pandas as pd

# Загружаем датасет (он в формате TSV — разделитель табуляция)
df = pd.read_csv(
    "en.openfoodfacts.org.products.tsv",
    sep="\t",
    on_bad_lines="skip",
    dtype=str,
    nrows=200_000   #ограничение иначе оперативки не хватает
)
# Первые 5 строк
print(df.head())

# Размерность (кол-во строк и столбцов)
print("Форма датасета:", df.shape)

# Названия столбцов и типы данных
print(df.info())

# Проверим количество пропущенных значений по каждому столбцу
print(df.isna().sum().sort_values(ascending=False).head(20))

import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.ticker import LogFormatter
import matplotlib.ticker as ticker
import pandas as pd
from pandas.plotting import andrews_curves, parallel_coordinates, radviz

df = pd.read_csv(
    "en.openfoodfacts.org.products.tsv",
    sep="\t",
    on_bad_lines="skip",
    dtype=str,
    nrows=10_000 #иначе уже plt взрыватся
)

cols = [
    "product_name", "categories", "countries",
    "energy_100g", "proteins_100g", "carbohydrates_100g",
    "fat_100g", "sugars_100g", "sodium_100g",
    "nutriscore_grade"
]
dfSmall = df[cols]

dfClean = dfSmall.dropna(subset=[
    "energy_100g", "proteins_100g", "carbohydrates_100g",
    "fat_100g", "sugars_100g", "sodium_100g",
    "nutriscore_grade"
])
dfFiltered = dfClean[~dfClean["nutriscore_grade"].isin(["unknown", "not-applicable"])]

numeric_cols = ["energy_100g", "proteins_100g", "carbohydrates_100g",
                "fat_100g", "sugars_100g", "sodium_100g"]
for col in numeric_cols:
    dfFiltered[col] = pd.to_numeric(dfFiltered[col], errors="coerce") #превращение в numeric

limits = {
    "proteins_100g": (0, 100),
    "fat_100g": (0, 100),
    "sugars_100g": (0, 100),
}# фильтр от неправдоподобных данных

for col, (low, high) in limits.items():
    dfFiltered = dfFiltered[
        (dfFiltered[col] >= low) &
        (dfFiltered[col] <= high)
    ]


dfFiltered = dfFiltered.dropna(subset=numeric_cols)

features = ["energy_100g", "proteins_100g", "carbohydrates_100g", "fat_100g"]
dfPair = dfFiltered[features + ["nutriscore_grade"]]

features = ["energy_100g", "proteins_100g", "carbohydrates_100g", "fat_100g", "sugars_100g", "sodium_100g"]
dfMulti = dfFiltered[features + ["nutriscore_grade"]].dropna()

plt.figure(figsize=(10,6))
andrews_curves(dfMulti, "nutriscore_grade", colormap="Set1", alpha=0.3)
plt.title("Кривые Эндрюса: пищевые профили по Nutri-Score")
plt.show()


plt.figure(figsize=(12,6))
parallel_coordinates(dfMulti, "nutriscore_grade", colormap="Set2", alpha=0.4)
plt.title("Параллельные координаты: профили питательных веществ")
plt.ylabel("Нормализованные значения")
plt.show()


plt.figure(figsize=(8,8))
radviz(dfMulti, "nutriscore_grade", colormap="tab10")
plt.title("RadViz: кластеризация продуктов по питательным веществам")
plt.show()
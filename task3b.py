import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.ticker import LogFormatter
import matplotlib.ticker as ticker
import pandas as pd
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
    "energy_100g": (0, 4000),
    "fat_100g": (0, 100),
    "sugars_100g": (0, 100),
}# фильтр от неправдоподобных данных

for col, (low, high) in limits.items():
    dfFiltered = dfFiltered[
        (dfFiltered[col] >= low) &
        (dfFiltered[col] <= high)
    ]


dfFiltered = dfFiltered.dropna(subset=numeric_cols)

#Коробчатая диаграмма энергия по Nutri-Score
plt.figure(figsize=(10,6))
sns.boxplot(
    data=dfFiltered,
    x="nutriscore_grade",
    y="energy_100g",
    #hue="nutriscore_grade",
    dodge=False,
    palette="Set2"
)

plt.yscale("linear")


plt.gca().yaxis.set_major_locator(ticker.MultipleLocator(100))

plt.xlabel("Nutri-Score")
plt.ylabel("Энергия (ккал/100г)")
plt.show()

#Коробчатая диаграмма сахара по Nutri-Score
plt.figure(figsize=(10,6))
sns.boxplot(
    data=dfFiltered,
    x="nutriscore_grade",
    y="sugars_100g",
    #hue="nutriscore_grade",
    dodge=False,
    palette="Set2"
)

plt.yscale("linear")


plt.gca().yaxis.set_major_locator(ticker.MultipleLocator(30))

plt.xlabel("Nutri-Score")
plt.ylabel("Сахар (г/100г)")
plt.show()

#комбинированная 
plt.figure(figsize=(10,6))
sns.boxplot(
    data=dfFiltered,
    x="nutriscore_grade",
    y="sugars_100g",
    #hue="nutriscore_grade",,
    dodge=False,
    palette="Pastel2"
)
sns.stripplot(
    data=dfFiltered,
    x="nutriscore_grade",
    y="sugars_100g",
    color="black",
    size=2,
    alpha=0.3
)

plt.yscale("linear")


plt.gca().yaxis.set_major_locator(ticker.MultipleLocator(30))

plt.xlabel("Nutri-Score")
plt.ylabel("Сахар (г/100г)")
plt.show()
#e в среднем имеют больше коллорий чем остальные. а d имеют в половине случаем низкое количество ккал
# во втором высокое содержание сахаров путь в d и e класс а низкое в выскоий. D и E очень сильно отличаются от остальных по содержанию сахаров
#
#
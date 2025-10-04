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


plt.figure(figsize=(10,6))
sns.violinplot(
    data=dfFiltered,
    x="nutriscore_grade",
    y="fat_100g",
    palette="muted",
    inner="quartile"
)
plt.yscale("linear")

plt.gca().yaxis.set_major_locator(ticker.MultipleLocator(30))
plt.xlabel("Nutri-Score")
plt.ylabel("Жиры (г/100г)")
plt.show()

plt.figure(figsize=(10,6))
for grade in sorted(dfFiltered["nutriscore_grade"].dropna().unique()):
    subset = dfFiltered[dfFiltered["nutriscore_grade"] == grade]
    sns.kdeplot(
        subset["proteins_100g"],
        label=f"Nutri-Score {grade}",
        fill=True,
        alpha=0.3
    )

plt.xscale("linear")

plt.gca().xaxis.set_major_locator(ticker.MultipleLocator(10))
plt.xlabel("Белки (г/100г)")
plt.ylabel("Плотность")
plt.legend()
plt.show()
#
# в первом по сути видно то что уже было до этого больше жира хуже оценка, только легче следить за количеством в определенном значении жиров на 100 грамм
# во втором показанно что у большинства продуктов
#
#
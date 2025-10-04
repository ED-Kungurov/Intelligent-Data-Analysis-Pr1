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

features = ["energy_100g", "proteins_100g", "carbohydrates_100g", "fat_100g"]
dfPair = dfFiltered[features + ["nutriscore_grade"]]

sns.pairplot(
    dfPair,
    vars=features,
    hue="nutriscore_grade",
    diag_kind="hist",
    palette="husl",
    plot_kws={"alpha": 0.5, "s": 20}
)
plt.show()

sns.pairplot(
    dfPair,
    vars=features,
    hue="nutriscore_grade",
    diag_kind="kde",     # на диагонали KDE
    palette="husl",
    plot_kws={"alpha": 0.5, "s": 20}
)

plt.show()

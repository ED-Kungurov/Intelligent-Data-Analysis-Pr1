import pandas as pd
df = pd.read_csv(
    "en.openfoodfacts.org.products.tsv",
    sep="\t",
    on_bad_lines="skip",
    dtype=str,
    nrows=200_000
)

cols = [
    "product_name", "categories", "countries",
    "energy_100g", "proteins_100g", "carbohydrates_100g",
    "fat_100g", "sugars_100g", "sodium_100g",
    "nutriscore_grade"
] #нужные
dfSmall = df[cols]

dfClean = dfSmall.dropna(subset=[
    "energy_100g", "proteins_100g", "carbohydrates_100g",
    "fat_100g", "sugars_100g", "sodium_100g",
    "nutriscore_grade"
]) #удаляем пропущенные
print(dfClean["nutriscore_grade"].value_counts())

import pandas as pd

n = int(input())
records = []

for i in range(n):
    category, value = input().split()
    records.append([category, value])

df = pd.DataFrame(records, columns=["Category", "Value"])
df["Value"] = pd.to_numeric(df["Value"], errors="coerce")

missing_count = int(df["Value"].isna().sum())

category_means = df.groupby("Category")["Value"].transform("mean")
df["Value"] = df["Value"].fillna(category_means)

print("Missing values filled:", missing_count)
print("Category Averages")

averages = df.groupby("Category")["Value"].mean().sort_index()
for category, average in averages.items():
    print("{}: {:.2f}".format(category, average))

df.to_csv("cleaned_data.csv", index=False)
print("Saved cleaned_data.csv")

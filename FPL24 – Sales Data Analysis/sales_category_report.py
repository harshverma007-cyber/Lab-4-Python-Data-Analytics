import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())
records = []

for i in range(n):
    product, category, quantity, price = input().split()
    records.append([product, category, int(quantity), float(price)])

df = pd.DataFrame(records, columns=[
    "Product", "Category", "Quantity", "UnitPrice"
])

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

total_revenue = df["Revenue"].sum()
product_revenue = df.groupby("Product")["Revenue"].sum().reset_index()
product_revenue = product_revenue.sort_values(
    by=["Revenue", "Product"],
    ascending=[False, True]
)
top_product = product_revenue.iloc[0]

category_report = df.groupby("Category")["Revenue"].sum().reset_index()
category_report = category_report.sort_values("Category")

print("Total Revenue: {:.2f}".format(total_revenue))
print("Top Product: {} ({:.2f})".format(
    top_product["Product"], top_product["Revenue"]
))
print("Category Revenue")

for _, row in category_report.iterrows():
    print("{}: {:.2f}".format(row["Category"], row["Revenue"]))

category_report.to_csv("category_report.csv", index=False, float_format="%.2f")

plt.figure(figsize=(7, 4))
sns.barplot(data=category_report, x="Category", y="Revenue", color="steelblue")
plt.title("Category-wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.close()

print("Saved category_report.csv and category_sales.png")

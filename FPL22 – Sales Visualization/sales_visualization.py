import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())
records = []

for i in range(n):
    label, sales = input().split()
    records.append([label, float(sales)])

df = pd.DataFrame(records, columns=["Label", "Sales"])

plt.figure(figsize=(7, 4))
plt.plot(df["Label"], df["Sales"], marker="o")
plt.title("Sales by Label")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

plt.figure(figsize=(7, 4))
sns.barplot(data=df, x="Label", y="Sales", color="steelblue")
plt.title("Sales by Label")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

total_sales = df["Sales"].sum()
highest_row = df.loc[df["Sales"].idxmax()]

print("Total Sales: {:.2f}".format(total_sales))
print("Highest Sales: {} ({:.2f})".format(
    highest_row["Label"], highest_row["Sales"]
))
print("Charts saved: sales_line.png, sales_bar.png")

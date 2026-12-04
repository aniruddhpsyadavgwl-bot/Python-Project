import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())
records = []

for i in range(n):
    label, sales = input().split()
    records.append({"Label": label, "Sales": float(sales)})

df = pd.DataFrame(records)

# Matplotlib line chart: preserve input order
plt.figure(figsize=(8, 5))
plt.plot(df["Label"], df["Sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

# Seaborn bar chart: preserve input order
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Label", y="Sales",
            order=df["Label"].tolist(), saturation=1, errorbar=None)
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

total_sales = df["Sales"].sum()
highest_index = df["Sales"].idxmax()  # First maximum wins ties
highest_label = df.loc[highest_index, "Label"]

print(f"Total Sales: {total_sales:.2f}")
print(f"Highest Sales Label: {highest_label}")
print(f"Highest Sales: {df.loc[highest_index, 'Sales']:.2f}")

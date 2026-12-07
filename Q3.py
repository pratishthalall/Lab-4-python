
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
n = int(input())
labels = []
sales = []
for i in range(n):
    label, value = input().split()
    labels.append(label)
    sales.append(float(value))
df = pd.DataFrame({
    "Label": labels,
    "Sales": sales
})
plt.plot(df["Label"], df["Sales"], marker='o')
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()
sns.barplot(data=df, x="Label", y="Sales", order=df["Label"])
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()
total = df["Sales"].sum()
index = df["Sales"].idxmax()
highest_label = df.loc[index, "Label"]
print("Total Sales: {:.2f}".format(total))
print("Highest Sales Label:", highest_label)


import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Sales.csv")

# Calculate Revenue
df["Revenue"] = df["Quantity"] * df["Price"]

# Bar chart - Product Revenue
df.groupby("Product")["Revenue"].sum().plot(
    kind="bar",
    title="Product Revenue"
)

plt.xlabel("Product")
plt.ylabel("Revenue")
plt.show()

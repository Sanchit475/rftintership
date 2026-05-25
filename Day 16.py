import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales.csv")


print("Missing values before cleaning:")
print(df.isnull().sum())

df.dropna(inplace=True)

print("\nMissing values after cleaning:")
print(df.isnull().sum())


df['Date'] = pd.to_datetime(df['Date'])


product_sales = df.groupby('Product')['Sales'].sum()

print("\nTotal Sales per Product:")
print(product_sales)


region_sales = df.groupby('Region')['Sales'].sum()

print("\nRegion-wise Performance:")
print(region_sales)


monthly_sales = df.groupby(df['Date'].dt.to_period('M'))['Sales'].sum()
monthly_sales.index = monthly_sales.index.astype(str)

plt.figure(figsize=(10,5))
plt.plot(monthly_sales.index, monthly_sales.values, marker='o')
plt.title("Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("sales_trend.png")
plt.close()

plt.figure(figsize=(8,5))
product_sales.sort_values(ascending=False).head(5).plot(kind='bar')
plt.title("Top 5 Products")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_products.png")
plt.close()


growth = monthly_sales.pct_change() * 100

print("\nMonthly Growth:")
print(growth)

best_region = region_sales.idxmax()

print("\nBest Performing Region:", best_region)


print("\n----- KEY INSIGHTS -----")
print("1. Best Selling Product:", product_sales.idxmax())
print("2. Best Region:", best_region)
print("3. Total Sales:", df['Sales'].sum())
print("4. Average Sales:", round(df['Sales'].mean(), 2))
print("5. Highest Monthly Growth:", round(growth.max(), 2), "%")

print("\nGraphs saved as:")
print("- sales_trend.png")
print("- top_products.png")

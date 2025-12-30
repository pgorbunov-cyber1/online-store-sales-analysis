import pandas as pd

data = {
    "order_id": [1, 2, 3, 4, 5, 6, 7, 8],
    "month": ["Jan", "Jan", "Feb", "Feb", "Mar", "Mar", "Mar", "Apr"],
    "category": [
        "Electronics",
        "Clothes",
        "Electronics",
        "Home",
        "Clothes",
        "Clothes",
        "Electronics",
        "Home",
    ],
    "revenue": [250, 80, 300, 120, 150, 200, 400, 130],
    "discount": [0.10, 0.0, 0.15, 0.05, 0.0, 0.10, 0.20, 0.0],
}

df = pd.DataFrame(data)

total_revenue = df["revenue"].sum()
avg_revenue = df["revenue"].mean()

print("Total revenue:", total_revenue)
print("Average revenue per order:", round(avg_revenue, 2))

revenue_by_category = (
    df.groupby("category")["revenue"].sum().sort_values(ascending=False)
)
print("\nRevenue by category:")
print(revenue_by_category)

revenue_monthly = df.groupby("month")["revenue"].sum()
print("\nRevenue by month:")
print(revenue_monthly)

avg_discount_by_category = df.groupby("category")["discount"].mean()
print("\nAverage discount by category:")
print(avg_discount_by_category)

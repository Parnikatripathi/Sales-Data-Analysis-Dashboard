
import pandas as pd
import numpy as np

# Generate reproducible data
np.random.seed(42)

# Total records
n = 500

# Product details
products = {
    "Laptop": 50000,
    "Mobile": 20000,
    "Headphones": 2000,
    "Keyboard": 1500,
    "Monitor": 12000,
    "Mouse": 800
}

categories = {
    "Laptop": "Electronics",
    "Mobile": "Electronics",
    "Headphones": "Accessories",
    "Keyboard": "Accessories",
    "Monitor": "Electronics",
    "Mouse": "Accessories"
}

regions = ["North", "South", "East", "West"]

customers = [
    "Amit", "Priya", "Rahul", "Sneha",
    "Neha", "Rohit", "Anjali", "Karan"
]

data = []

for i in range(n):

    product = np.random.choice(list(products.keys()))

    quantity = np.random.randint(1, 6)

    price = products[product]

    sales = quantity * price

    cost = sales * np.random.uniform(0.60, 0.85)

    profit = sales - cost

    data.append({
        "Order_ID": f"ORD{i+1:04d}",
        "Order_Date": pd.Timestamp("2025-01-01")
        + pd.Timedelta(days=int(np.random.randint(0, 90))),
        "Customer_Name": np.random.choice(customers),
        "Product": product,
        "Category": categories[product],
        "Region": np.random.choice(regions),
        "Quantity": quantity,
        "Unit_Price": price,
        "Sales": sales,
        "Cost": round(cost, 2),
        "Profit": round(profit, 2)
    })

# Convert into DataFrame
df = pd.DataFrame(data)

# Save CSV and Excel
df.to_csv("data/sales_data.csv", index=False)

df.to_excel("data/sales_data.xlsx", index=False)

print("Sales Dataset Created Successfully!")

print("\nFirst 5 Records:")
print(df.head())

print("\nTotal Records:", len(df))

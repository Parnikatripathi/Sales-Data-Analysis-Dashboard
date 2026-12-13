
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output folder
os.makedirs("output", exist_ok=True)

# STEP 1: Load Dataset
df = pd.read_csv("data/sales_data.csv")

print("DATASET LOADED SUCCESSFULLY")

# STEP 2: Display Data
print("\nFirst 5 Records:")
print(df.head())

# STEP 3: Dataset Information
print("\nDataset Information:")
print(df.info())

# STEP 4: Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# STEP 5: Check Duplicate Records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# STEP 6: Clean Data
df = df.drop_duplicates()
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# STEP 7: Total Sales
total_sales = df["Sales"].sum()

print("\nTotal Sales Revenue:", total_sales)

# STEP 8: Total Profit
total_profit = df["Profit"].sum()

print("Total Profit:", total_profit)

# STEP 9: Total Orders
total_orders = df["Order_ID"].nunique()

print("Total Orders:", total_orders)

# STEP 10: Total Quantity
total_quantity = df["Quantity"].sum()

print("Total Quantity Sold:", total_quantity)

# STEP 11: Monthly Sales
df["Month"] = df["Order_Date"].dt.month_name()

monthly_sales = df.groupby("Month")["Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

# STEP 12: Product Performance
product_sales = df.groupby("Product")["Sales"].sum()

print("\nProduct Performance:")
print(product_sales.sort_values(ascending=False))

# STEP 13: Region Performance
region_sales = df.groupby("Region")["Sales"].sum()

print("\nRegion Performance:")
print(region_sales.sort_values(ascending=False))

# STEP 14: Category Performance
category_sales = df.groupby("Category")["Sales"].sum()

print("\nCategory Performance:")
print(category_sales)

# STEP 15: Customer Analysis
customer_sales = df.groupby("Customer_Name")["Sales"].sum()

print("\nTop 5 Customers:")
print(customer_sales.sort_values(ascending=False).head(5))

# STEP 16: Profit Margin
profit_margin = (total_profit / total_sales) * 100

print("\nProfit Margin:", round(profit_margin, 2), "%")

# STEP 17: Save Excel Report
with pd.ExcelWriter("output/sales_analysis_report.xlsx") as writer:

    df.to_excel(writer, sheet_name="Cleaned Data", index=False)

    monthly_sales.to_frame().to_excel(writer, sheet_name="Monthly Sales")

    product_sales.to_frame().to_excel(writer, sheet_name="Product Sales")

    region_sales.to_frame().to_excel(writer, sheet_name="Region Sales")

    category_sales.to_frame().to_excel(writer, sheet_name="Category Sales")

# STEP 18: Monthly Sales Chart
plt.figure(figsize=(10, 5))

monthly_sales.plot(kind="bar")

plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Sales Revenue")

plt.tight_layout()

plt.savefig("output/monthly_sales.png")
plt.close()

# STEP 19: Product Sales Chart
plt.figure(figsize=(10, 5))

product_sales.sort_values().plot(kind="barh")

plt.title("Product Wise Sales")
plt.xlabel("Revenue")
plt.ylabel("Product")

plt.tight_layout()

plt.savefig("output/product_sales.png")
plt.close()

# STEP 20: Region Sales Chart
plt.figure(figsize=(8, 5))

region_sales.plot(kind="pie", autopct="%1.1f%%")

plt.title("Region Wise Sales")
plt.ylabel("")

plt.tight_layout()

plt.savefig("output/region_sales.png")
plt.close()

print("\n================================")
print("SALES ANALYSIS COMPLETED!")
print("Excel Report and Charts Created!")
print("Check your output folder.")
print("================================")

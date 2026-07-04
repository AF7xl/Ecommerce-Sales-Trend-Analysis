import pandas as pd

df = pd.read_csv("../DATA/cleaned_sales_data.csv")
df['Order_Date'] = pd.to_datetime(df['Order_Date'])   # re-parse dates after CSV reload

# --- 1. Which products/categories make the most money ---
print("REVENUE BY CATEGORY")
print(df.groupby('Category')['Total_Revenue'].sum().sort_values(ascending=False))

print("\nREVENUE BY PRODUCT")
print(df.groupby('Product_Name')['Total_Revenue'].sum().sort_values(ascending=False))

# --- 2. Trends over time ---
print("\nMONTHLY REVENUE TREND")
monthly = df.groupby(df['Order_Date'].dt.to_period('M'))['Total_Revenue'].sum()
print(monthly)

print("\nREVENUE BY DAY OF WEEK")
df['Day_of_Week'] = df['Order_Date'].dt.day_name()
print(df.groupby('Day_of_Week')['Total_Revenue'].sum().sort_values(ascending=False))

# --- 3. Which locations to target ---
print("\nREVENUE BY CITY (Top 10)")
print(df.groupby('Customer_City')['Total_Revenue'].sum().sort_values(ascending=False).head(10))

print("\nREVENUE BY STATE")
print(df.groupby('Customer_State')['Total_Revenue'].sum().sort_values(ascending=False))
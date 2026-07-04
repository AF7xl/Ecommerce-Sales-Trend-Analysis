import pandas as pd

# Load data
df = pd.read_csv("../DATA/messy_sales_data.csv")
print("Starting rows:", len(df))




# --- 1. Drop fully blank rows ---
df = df.dropna(subset=['Order_Date', 'Product_Name', 'Category'], how='all')
print("After dropping blank rows:", len(df))

# --- 2. Standardize text columns (strip whitespace + fix casing) ---
df['Category'] = df['Category'].str.strip().str.title()
df['Payment_Method'] = df['Payment_Method'].str.strip().str.title()
df['Product_Name'] = df['Product_Name'].str.strip().str.title()
df['Customer_City'] = df['Customer_City'].str.strip().str.title()

# --- 3. Fill missing city (don't drop the row) ---
df['Customer_City'] = df['Customer_City'].replace('', pd.NA)
df['Customer_City'] = df['Customer_City'].fillna('Unknown')

# --- 4. Clean Unit_Price (remove ₹ symbol, convert to number) ---
df['Unit_Price'] = df['Unit_Price'].astype(str).str.replace('₹', '', regex=False).str.strip()
df['Unit_Price'] = pd.to_numeric(df['Unit_Price'], errors='coerce')

# --- 5. Parse dates (handle mixed formats) ---
df['Order_Date'] = pd.to_datetime(df['Order_Date'], format='mixed', dayfirst=True)

# --- 6. Recover missing Quantity / Total_Revenue where possible ---
df['Quantity'] = df['Quantity'].fillna(df['Total_Revenue'] / df['Unit_Price'])
df['Total_Revenue'] = df['Total_Revenue'].fillna(df['Quantity'] * df['Unit_Price'])

# --- 7. Remove real duplicates (based on meaningful columns, not Order_ID) ---
before = len(df)
df = df.drop_duplicates(
    subset=['Order_Date', 'Product_Name', 'Quantity', 'Customer_City', 'Payment_Method'],
    keep='first'
)
after = len(df)
print(f"Removed {before - after} duplicate rows")

df = df.dropna(subset=['Quantity', 'Total_Revenue'], how='all')

# --- 8. Final check ---
print("\nFinal missing values check:")
print(df.isnull().sum())
print("\nFinal row count:", len(df))



# --- 9. Save cleaned file ---
df.to_csv("../DATA/cleaned_sales_data.csv", index=False)
print("\nSaved cleaned_sales_data.csv")
import pandas as pd

df = pd.read_csv("../DATA/cleaned_sales_data.csv")
df['Order_Date'] = pd.to_datetime(df['Order_Date'])
print("="*60)
print("RE-CHECK 1: Structure")
print("="*60)
print(df.shape)
print(df.dtypes)

print("\n" + "="*60)
print("RE-CHECK 2: Missing values (should be near zero now)")
print("="*60)
print(df.isnull().sum())

print("\n" + "="*60)
print("RE-CHECK 3: Duplicates (should be 0 now)")
print("="*60)
dup_check = df.duplicated(subset=['Order_Date','Product_Name','Quantity','Customer_City','Payment_Method'])
print("Remaining duplicates:", dup_check.sum())

print("\n" + "="*60)
print("RE-CHECK 4: Text consistency (should show clean values only)")
print("="*60)
print("Category values:", df['Category'].unique())
print("Payment_Method values:", df['Payment_Method'].unique())

print("\n" + "="*60)
print("RE-CHECK 5: Sanity check on numbers")
print("="*60)
print(df.describe())

print("\n" + "="*60)
print("RE-CHECK 6: Date format check")
print("="*60)
print(df['Order_Date'].dtype)
print(df['Order_Date'].sample(10))
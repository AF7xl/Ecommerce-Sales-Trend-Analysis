import pandas as pd

df = pd.read_csv("../DATA/messy_sales_data.csv")

print("="*60)
print("STEP 1: STRUCTURE CHECK")
print("="*60)
print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nData types:\n", df.dtypes)
print("\nFirst 10 rows:\n", df.head(10))
print("\nLast 10 rows:\n", df.tail(10))

print("\n" + "="*60)
print("STEP 2: COMPLETENESS CHECK (missing values)")
print("="*60)
print(df.isnull().sum())
print("\nPercentage missing:\n", (df.isnull().mean() * 100).round(2))

print("\n" + "="*60)
print("STEP 3: UNIQUENESS CHECK")
print("="*60)
print("Unique Order_IDs:", df['Order_ID'].nunique(), "out of", len(df), "rows")
print("Exact duplicate rows:", df.duplicated().sum())

print("\n" + "="*60)
print("STEP 4: CONSISTENCY CHECK (unique values in text columns)")
print("="*60)
for col in df.select_dtypes(include='object').columns:
    print(f"\n{col}:")
    print(df[col].unique())

print("\n" + "="*60)
print("STEP 5: RANGE / SANITY CHECK (numeric columns)")
print("="*60)
print(df.describe())

print("\n" + "="*60)
print("STEP 6: FORMAT CHECK (random sample of dates)")
print("="*60)
print(df['Order_Date'].sample(20, random_state=1))
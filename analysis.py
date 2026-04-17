# =========================
# FINAL TASK 5 CODE (FIXED)
# =========================

import kagglehub
import pandas as pd
import matplotlib.pyplot as plt
import os

# 1. DOWNLOAD DATASET
path = kagglehub.dataset_download("kyanyoga/sample-sales-data")
print("Dataset Path:", path)

# 2. FIND CSV FILE
files = os.listdir(path)
csv_file = None

for file in files:
    if file.endswith(".csv"):
        csv_file = file
        break

if csv_file is None:
    raise Exception("No CSV file found!")

file_path = os.path.join(path, csv_file)
print("Using file:", file_path)

# 3. LOAD DATA (FIXED ENCODING ISSUE)
try:
    df = pd.read_csv(file_path)
except:
    df = pd.read_csv(file_path, encoding='latin1')

# 4. BASIC INFO
print("\nColumns:")
print(df.columns)

print("\nFirst 5 rows:")
print(df.head())

# 5. CLEAN DATA
df.dropna(inplace=True)

# 6. AUTO-DETECT COLUMNS
sales_col = None
date_col = None
product_col = None
region_col = None

for col in df.columns:
    col_lower = col.lower()

    if 'sales' in col_lower or 'revenue' in col_lower:
        sales_col = col
    elif 'date' in col_lower:
        date_col = col
    elif 'product' in col_lower or 'item' in col_lower:
        product_col = col
    elif 'region' in col_lower or 'country' in col_lower:
        region_col = col

print("\nDetected Columns:")
print("Sales:", sales_col)
print("Date:", date_col)
print("Product:", product_col)
print("Region:", region_col)

if sales_col is None:
    raise Exception("Sales column not found!")

# 7. TOTAL SALES
total_sales = df[sales_col].sum()
print("\nTotal Sales:", total_sales)

# 8. SALES BY PRODUCT
if product_col:
    product_sales = df.groupby(product_col)[sales_col].sum().sort_values(ascending=False)
    print("\nSales by Product:\n", product_sales)

    product_sales.head(10).plot(kind='bar', title="Top Products by Sales")
    plt.tight_layout()
    plt.show()

# 9. SALES BY REGION
if region_col:
    region_sales = df.groupby(region_col)[sales_col].sum()
    print("\nSales by Region:\n", region_sales)

    region_sales.plot(kind='pie', autopct='%1.1f%%', title="Sales by Region")
    plt.ylabel("")
    plt.tight_layout()
    plt.show()

# 10. MONTHLY TREND
if date_col:
    df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
    df.dropna(subset=[date_col], inplace=True)

    df['Month'] = df[date_col].dt.to_period('M')
    monthly_sales = df.groupby('Month')[sales_col].sum()

    print("\nMonthly Sales:\n", monthly_sales)

    monthly_sales.plot(kind='line', marker='o', title="Monthly Sales Trend")
    plt.tight_layout()
    plt.show()

# 11. EXTRA INSIGHTS
print("\nAverage Sales:", df[sales_col].mean())

if region_col:
    print("Top Region:", region_sales.idxmax())

if product_col:
    print("Top Product:", product_sales.idxmax())
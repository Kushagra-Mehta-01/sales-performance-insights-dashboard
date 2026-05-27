import pandas as pd
import numpy as np
import os

# Define file paths
RAW_DIR = '/Users/apple/.gemini/antigravity/scratch/sales_data_analyst_project/data/raw'
PROCESSED_DIR = '/Users/apple/.gemini/antigravity/scratch/sales_data_analyst_project/data/processed'

os.makedirs(PROCESSED_DIR, exist_ok=True)

# 1. Load the Datasets
print("Loading raw datasets...")
df_customers = pd.read_csv(f"{RAW_DIR}/customers.csv")
df_products = pd.read_csv(f"{RAW_DIR}/products.csv")
df_orders = pd.read_csv(f"{RAW_DIR}/orders.csv")

# 2. Clean Customers Table
print("Cleaning Customers table...")
df_customers.drop_duplicates(inplace=True)
df_customers['Segment'] = df_customers['Segment'].str.strip().str.title()
df_customers['Region'] = df_customers['Region'].fillna('Unknown')
# Harmonize Customer dates
df_customers['SignupDate'] = pd.to_datetime(df_customers['SignupDate'], errors='coerce').dt.strftime('%Y-%m-%d')

# 3. Clean Products Table
print("Cleaning Products table...")
df_products.drop_duplicates(inplace=True)
df_products['Category'] = df_products['Category'].str.strip().str.title()
df_products['SubCategory'] = df_products['SubCategory'].str.strip().str.title()

# 4. Clean Orders Table
print("Cleaning Orders table...")
# Remove duplicates
df_orders.drop_duplicates(inplace=True)
# Filter out negative quantities (returns/errors) to focus on net forward sales
df_orders = df_orders[df_orders['Quantity'] > 0]

# Harmonize Order & Ship dates
df_orders['OrderDate'] = pd.to_datetime(df_orders['OrderDate'], errors='coerce').dt.strftime('%Y-%m-%d')
df_orders['ShipDate'] = pd.to_datetime(df_orders['ShipDate'], errors='coerce').dt.strftime('%Y-%m-%d')

# Drop rows where critical fields are null (after parsing)
df_orders = df_orders.dropna(subset=['CustomerID', 'ProductID', 'OrderDate'])

# 5. Populate Missing Sales and Profit Calculations
# Merge orders with products to get UnitPrice and UnitCost
df_merged = df_orders.merge(df_products[['ProductID', 'UnitPrice', 'UnitCost']], on='ProductID', how='left')

# Calculate missing or incorrect Sales & Profit values
df_merged['Sales'] = df_merged['Sales'].fillna(
    df_merged['Quantity'] * df_merged['UnitPrice'] * (1 - df_merged['Discount'])
)
df_merged['Profit'] = df_merged['Profit'].fillna(
    df_merged['Sales'] - (df_merged['UnitCost'] * df_merged['Quantity'])
)

# Round values to 2 decimal places
df_merged['Sales'] = df_merged['Sales'].round(2)
df_merged['Profit'] = df_merged['Profit'].round(2)

# Keep only the original Orders columns
clean_orders = df_merged[df_orders.columns]

# 6. Save Cleaned Datasets
print("Saving cleaned datasets to processed folder...")
df_customers.to_csv(f"{PROCESSED_DIR}/customers_clean.csv", index=False)
df_products.to_csv(f"{PROCESSED_DIR}/products_clean.csv", index=False)
clean_orders.to_csv(f"{PROCESSED_DIR}/orders_clean.csv", index=False)

print("Data cleaning completed successfully!")

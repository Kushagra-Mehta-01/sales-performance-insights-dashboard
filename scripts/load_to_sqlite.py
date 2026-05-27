import sqlite3
import pandas as pd
import os

DB_PATH = '/Users/apple/.gemini/antigravity/scratch/sales_data_analyst_project/data/sales_database.db'
PROCESSED_DIR = '/Users/apple/.gemini/antigravity/scratch/sales_data_analyst_project/data/processed'

# Remove existing database if it exists to start fresh
if os.path.exists(DB_PATH):
    os.remove(DB_PATH)

print("Connecting to SQLite database...")
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# 1. Create Tables with Constraints
print("Creating tables with schema constraints...")

# Customers Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    CustomerID TEXT PRIMARY KEY,
    CustomerName TEXT NOT NULL,
    Segment TEXT NOT NULL,
    Region TEXT NOT NULL,
    SignupDate TEXT
);
""")

# Products Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    ProductID TEXT PRIMARY KEY,
    ProductName TEXT NOT NULL,
    Category TEXT NOT NULL,
    SubCategory TEXT NOT NULL,
    UnitCost REAL NOT NULL,
    UnitPrice REAL NOT NULL
);
""")

# Orders Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    OrderID TEXT NOT NULL,
    OrderDate TEXT NOT NULL,
    ShipDate TEXT,
    CustomerID TEXT NOT NULL,
    ProductID TEXT NOT NULL,
    Quantity INTEGER NOT NULL,
    Discount REAL DEFAULT 0.0,
    Sales REAL NOT NULL,
    Profit REAL NOT NULL,
    FOREIGN KEY (CustomerID) REFERENCES customers(CustomerID),
    FOREIGN KEY (ProductID) REFERENCES products(ProductID)
);
""")

conn.commit()

# 2. Load Clean CSVs using Pandas
print("Loading clean CSV files into dataframes...")
df_cust = pd.read_csv(f"{PROCESSED_DIR}/customers_clean.csv")
df_prod = pd.read_csv(f"{PROCESSED_DIR}/products_clean.csv")
df_ord = pd.read_csv(f"{PROCESSED_DIR}/orders_clean.csv")

# 3. Insert Data into SQLite
print("Inserting data into database tables...")
df_cust.to_sql('customers', conn, if_exists='append', index=False)
df_prod.to_sql('products', conn, if_exists='append', index=False)
df_ord.to_sql('orders', conn, if_exists='append', index=False)

conn.commit()

# Verify row counts
cursor.execute("SELECT COUNT(*) FROM customers;")
cust_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM products;")
prod_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM orders;")
ord_count = cursor.fetchone()[0]

print(f"Data loading verification completed successfully!")
print(f" - Customers loaded: {cust_count}")
print(f" - Products loaded: {prod_count}")
print(f" - Orders loaded: {ord_count}")

conn.close()

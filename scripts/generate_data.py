import csv
import random
from datetime import datetime, timedelta

# Configuration
num_customers = 150
num_products = 40
num_orders = 1500

# Set seed for reproducibility
random.seed(42)

# Helper lists
regions = ['East', 'West', 'Central', 'South', None]  # Include some None values to clean
segments = ['Consumer', 'Corporate', 'Home Office']
categories = {
    'Furniture': ['Chairs', 'Tables', 'Bookcases', 'Furnishings'],
    'Office Supplies': ['Paper', 'Art', 'Binders', 'Appliances', 'Envelopes'],
    'Technology': ['Phones', 'Accessories', 'Copiers', 'Machines']
}

# 1. Generate Customers
customers = []
first_names = ['John', 'Jane', 'Michael', 'Emily', 'David', 'Sarah', 'James', 'Jessica', 'Robert', 'Karen', 
               'William', 'Nancy', 'Joseph', 'Lisa', 'Thomas', 'Betty', 'Charles', 'Margaret', 'Christopher', 'Sandra']
last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Miller', 'Davis', 'Garcia', 'Rodriguez', 'Wilson',
              'Martinez', 'Anderson', 'Taylor', 'Thomas', 'Hernandez', 'Moore', 'Martin', 'Jackson', 'Thompson', 'White']

for i in range(1, num_customers + 1):
    c_id = f"CS-{1000 + i}"
    name = f"{random.choice(first_names)} {random.choice(last_names)}"
    segment = random.choice(segments)
    region = random.choice(regions)
    # 5% chance of duplicate customer details
    if random.random() < 0.03 and len(customers) > 0:
        customers.append(customers[-1])
        continue
    
    # Inconsistent cases for segment
    if random.random() < 0.10:
        segment = segment.lower()
    elif random.random() < 0.05:
        segment = segment.upper()
        
    signup_days_ago = random.randint(30, 730)
    signup_date = datetime.now() - timedelta(days=signup_days_ago)
    
    # Date formatting inconsistency (some as MM/DD/YYYY, some YYYY-MM-DD)
    if random.random() < 0.20:
        signup_str = signup_date.strftime('%m/%d/%Y')
    else:
        signup_str = signup_date.strftime('%Y-%m-%d')
        
    customers.append([c_id, name, segment, region, signup_str])

# 2. Generate Products
products = []
sub_cat_list = []
prod_id_counter = 1
for cat, sub_cats in categories.items():
    for sub in sub_cats:
        for idx in range(1, 4):  # 3 products per sub-category
            p_id = f"PRD-{100 + prod_id_counter}"
            prod_id_counter += 1
            # Product names
            prod_name = f"{sub[:-1] if sub.endswith('s') else sub} Model {chr(64 + idx)}"
            cost = round(random.uniform(5.0, 300.0), 2)
            markup = random.uniform(1.2, 2.0)
            price = round(cost * markup, 2)
            
            # Inconsistent cases for category
            category_val = cat
            if random.random() < 0.05:
                category_val = cat.lower()
                
            products.append([p_id, prod_name, category_val, sub, cost, price])

# 3. Generate Orders
orders = []
start_date = datetime(2024, 1, 1)

for i in range(1, num_orders + 1):
    o_id = f"ORD-{50000 + i}"
    # Generate dates
    days_offset = random.randint(0, 800)
    order_date = start_date + timedelta(days=days_offset)
    ship_days = random.randint(1, 7)
    ship_date = order_date + timedelta(days=ship_days)
    
    cust = random.choice(customers)
    cust_id = cust[0]
    
    prod = random.choice(products)
    prod_id = prod[0]
    prod_cost = prod[4]
    prod_price = prod[5]
    
    qty = random.randint(1, 10)
    
    # 15% discount applied sometimes, 5% high discount (50%), rest 0 discount
    rand_disc = random.random()
    if rand_disc < 0.15:
        discount = 0.15
    elif rand_disc < 0.20:
        discount = 0.50
    else:
        discount = 0.0
        
    sales = round((prod_price * qty) * (1 - discount), 2)
    # Profit = Sales - (Cost * Qty)
    profit = round(sales - (prod_cost * qty), 2)
    
    # Inconsistent date formats for order_date and ship_date
    if random.random() < 0.15:
        order_str = order_date.strftime('%m/%d/%Y')
        ship_str = ship_date.strftime('%m/%d/%Y')
    else:
        order_str = order_date.strftime('%Y-%m-%d')
        ship_str = ship_date.strftime('%Y-%m-%d')
        
    # Introduce anomalies for cleaning phase:
    # 2% chance of missing customer ID
    if random.random() < 0.02:
        cust_id = ''
    # 2% chance of negative quantity (returns/errors)
    if random.random() < 0.02:
        qty = -qty
        sales = round((prod_price * qty), 2)
        profit = round(sales - (prod_cost * abs(qty)), 2)
    # 3% chance of null sales/profit (to be computed by student in python)
    if random.random() < 0.03:
        sales = ''
        profit = ''
        
    # Duplicate records (1% chance)
    orders.append([o_id, order_str, ship_str, cust_id, prod_id, qty, discount, sales, profit])
    if random.random() < 0.01:
        orders.append(orders[-1])

# Write files
import os
os.makedirs('/Users/apple/.gemini/antigravity/scratch/sales_data_analyst_project/data/raw', exist_ok=True)

with open('/Users/apple/.gemini/antigravity/scratch/sales_data_analyst_project/data/raw/customers.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['CustomerID', 'CustomerName', 'Segment', 'Region', 'SignupDate'])
    writer.writerows(customers)

with open('/Users/apple/.gemini/antigravity/scratch/sales_data_analyst_project/data/raw/products.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['ProductID', 'ProductName', 'Category', 'SubCategory', 'UnitCost', 'UnitPrice'])
    writer.writerows(products)

with open('/Users/apple/.gemini/antigravity/scratch/sales_data_analyst_project/data/raw/orders.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['OrderID', 'OrderDate', 'ShipDate', 'CustomerID', 'ProductID', 'Quantity', 'Discount', 'Sales', 'Profit'])
    writer.writerows(orders)

print("Mock data generated successfully!")

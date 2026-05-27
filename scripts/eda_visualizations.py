import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

DB_PATH = '/Users/apple/.gemini/antigravity/scratch/sales_data_analyst_project/data/sales_database.db'
DOCS_IMG_DIR = '/Users/apple/.gemini/antigravity/scratch/sales_data_analyst_project/docs/images'
ARTIFACT_IMG_DIR = '/Users/apple/.gemini/antigravity/brain/63cbe7fc-9216-418a-9627-fa3d7b236a2a/images'

os.makedirs(DOCS_IMG_DIR, exist_ok=True)
os.makedirs(ARTIFACT_IMG_DIR, exist_ok=True)

# Set style for professional presentation (clean aesthetics)
sns.set_theme(style="whitegrid")
plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['text.color'] = '#333333'
plt.rcParams['axes.labelcolor'] = '#333333'
plt.rcParams['xtick.color'] = '#333333'
plt.rcParams['ytick.color'] = '#333333'

conn = sqlite3.connect(DB_PATH)

# Helper to save plots to both folders
def save_plot(filename):
    plt.tight_layout()
    plt.savefig(f"{DOCS_IMG_DIR}/{filename}", dpi=150)
    plt.savefig(f"{ARTIFACT_IMG_DIR}/{filename}", dpi=150)
    plt.close()
    print(f"Saved: {filename}")

# 1. Plot MoM Sales and Profit Trend
print("Generating Sales Trend Chart...")
df_trend = pd.read_sql_query("""
    SELECT 
        strftime('%Y-%m', OrderDate) AS Month,
        SUM(Sales) AS Sales,
        SUM(Profit) AS Profit
    FROM orders
    GROUP BY Month
    ORDER BY Month;
""", conn)

plt.figure(figsize=(12, 6))
plt.plot(df_trend['Month'], df_trend['Sales'], marker='o', linewidth=2.5, color='#4361ee', label='Sales')
plt.plot(df_trend['Month'], df_trend['Profit'], marker='s', linewidth=2, color='#4cc9f0', label='Profit')
plt.fill_between(df_trend['Month'], df_trend['Profit'], color='#4cc9f0', alpha=0.15)
plt.title('Monthly Sales & Net Profit Trends (2024 - 2025)', fontsize=16, fontweight='bold', pad=15)
plt.xlabel('Month (YYYY-MM)', fontsize=12, labelpad=10)
plt.ylabel('Amount ($)', fontsize=12, labelpad=10)
plt.xticks(rotation=45)
plt.legend(frameon=True, facecolor='white', edgecolor='none')
save_plot('sales_profit_trends.png')

# 2. Plot Product Category Profitability
print("Generating Category Profitability Chart...")
df_cat = pd.read_sql_query("""
    SELECT 
        p.Category,
        SUM(o.Sales) AS Sales,
        SUM(o.Profit) AS Profit
    FROM orders o
    JOIN products p ON o.ProductID = p.ProductID
    GROUP BY p.Category
    ORDER BY Sales DESC;
""", conn)

df_melted = pd.melt(df_cat, id_vars=['Category'], value_vars=['Sales', 'Profit'], var_name='Metric', value_name='Amount')

plt.figure(figsize=(10, 6))
sns.barplot(data=df_melted, x='Category', y='Amount', hue='Metric', palette=['#3a0ca3', '#f72585'])
plt.title('Sales vs Profit by Product Category', fontsize=16, fontweight='bold', pad=15)
plt.xlabel('Product Category', fontsize=12, labelpad=10)
plt.ylabel('Amount ($)', fontsize=12, labelpad=10)
save_plot('category_comparison.png')

# 3. Plot Regional Performance (Horizontal Bar Chart of margins)
print("Generating Regional Profitability Chart...")
df_region = pd.read_sql_query("""
    SELECT 
        c.Region,
        SUM(o.Sales) AS Sales,
        SUM(o.Profit) AS Profit,
        (SUM(o.Profit) / SUM(o.Sales)) * 100 AS Margin
    FROM orders o
    JOIN customers c ON o.CustomerID = c.CustomerID
    GROUP BY c.Region
    ORDER BY Margin DESC;
""", conn)

plt.figure(figsize=(10, 5))
colors = sns.color_palette("viridis_r", len(df_region))
sns.barplot(data=df_region, x='Margin', y='Region', palette='Blues_r', hue='Region', legend=False)
plt.title('Regional Net Profit Margin (%)', fontsize=16, fontweight='bold', pad=15)
plt.xlabel('Net Profit Margin (%)', fontsize=12, labelpad=10)
plt.ylabel('Region', fontsize=12)
# Add percentage labels to bars
for index, value in enumerate(df_region['Margin']):
    plt.text(value + 0.5, index, f'{value:.1f}%', va='center', fontweight='bold', color='#444444')
save_plot('regional_margins.png')

# 4. Plot Discount Impact on Profits
print("Generating Discount Impact Chart...")
df_disc = pd.read_sql_query("""
    SELECT 
        Discount * 100 AS DiscountPct,
        Sales,
        Profit
    FROM orders;
""", conn)

plt.figure(figsize=(10, 6))
sns.boxplot(data=df_disc, x='DiscountPct', y='Profit', palette='coolwarm', hue='DiscountPct', legend=False)
plt.axhline(0, color='red', linestyle='--', linewidth=1.5, label='Break-even line')
plt.title('Impact of Sales Discounts on Transaction Profitability', fontsize=16, fontweight='bold', pad=15)
plt.xlabel('Discount Rate Applied (%)', fontsize=12, labelpad=10)
plt.ylabel('Profit per Transaction ($)', fontsize=12, labelpad=10)
plt.legend()
save_plot('discount_impact.png')

conn.close()
print("All analytical visualizations generated successfully!")

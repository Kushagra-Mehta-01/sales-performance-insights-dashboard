import sqlite3
import pandas as pd

DB_PATH = '/Users/apple/.gemini/antigravity/scratch/sales_data_analyst_project/data/sales_database.db'
SQL_FILE = '/Users/apple/.gemini/antigravity/scratch/sales_data_analyst_project/sql/analytical_queries.sql'

def run_queries():
    conn = sqlite3.connect(DB_PATH)
    
    # Read and split SQL queries by double dash comments/semicolons
    with open(SQL_FILE, 'r') as f:
        sql_content = f.read()
        
    # Split queries by semicolon to run individually
    queries = [q.strip() for q in sql_content.split(';') if q.strip()]
    
    query_names = [
        "1. Monthly Sales & Profitability Trends",
        "2. Top 10 Most Profitable Products",
        "3. Least Profitable Products (Loss Makers)",
        "4. Customer Segment Performance & AOV",
        "5. Regional Sales & Profitability Distribution",
        "6. Discount Strategy Impact Analysis"
    ]
    
    for i, query in enumerate(queries):
        if i >= len(query_names):
            break
        print(f"\n=========================================")
        print(query_names[i])
        print(f"=========================================")
        try:
            df = pd.read_sql_query(query, conn)
            # If the output dataframe is large, truncate for presentation
            if len(df) > 15:
                print(df.head(15))
                print(f"... and {len(df) - 15} more rows.")
            else:
                print(df.to_string(index=False))
        except Exception as e:
            print(f"Error running query: {e}")
            
    conn.close()

if __name__ == '__main__':
    run_queries()

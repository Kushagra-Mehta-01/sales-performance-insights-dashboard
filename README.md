# Sales Performance & Business Insights Dashboard (End-to-End Data Analyst Project)

An end-to-end data analytics project evaluating sales transactions, customer segments, regional performance, and pricing discount impact for **AeroSales Global**, a multinational distributor of technology, office supplies, and furniture.

This repository demonstrates industry-level practices in:
1. **Requirements Gathering** & Key Performance Indicator (KPI) definition.
2. **Data Cleaning & ETL (Python/Pandas)**: Handling nulls, mixed date formats, value anomalies, and populating missing calculations.
3. **Database Management (SQLite/SQL)**: Creating schema models with constraints and writing advanced analytical queries.
4. **Data Visualization (Matplotlib/Seaborn)**: Generating exploratory data analysis charts.
5. **Dashboard Planning (Power BI / Tableau / Streamlit)**: Establishing Star Schema modeling, DAX measurements, layout wireframes, and interactive local dashboards.
6. **Executive Presentation**: Translating raw data into strategic business recommendations.

---

## 📂 Repository Directory Structure

```
├── data/
│   ├── raw/                 # Original, messy CSV datasets (ignored in git)
│   └── processed/           # Cleaned and processed CSV datasets (ignored in git)
├── sql/
│   └── analytical_queries.sql # Suite of analytical SQL queries
├── scripts/
│   ├── generate_data.py     # Script to generate raw transactional records
│   ├── data_cleaning.py     # Pandas script to clean and join datasets
│   ├── load_to_sqlite.py    # Python script loading processed CSVs to SQL
│   └── run_queries.py       # Helper script executing queries against SQL
├── dashboard/
│   └── app.py               # Streamlit interactive dashboard application
├── docs/
│   ├── requirements.md      # Business Requirements Document (BRD)
│   ├── dashboard_guide.md   # Step-by-step Power BI/Tableau DAX & layout guide
│   ├── insights_presentation.md # Final executive presentation slides
│   └── images/              # Visualizations saved for README & reports
├── README.md                # Project documentation and summary
└── .gitignore               # Files excluded from GitHub tracking
```

---

## 🛠️ Tech Stack & Dependencies
* **Core Languages**: Python, SQL (SQLite)
* **Libraries**: `pandas`, `numpy`, `matplotlib`, `seaborn`, `streamlit`, `sqlite3`
* **BI Tools**: Power BI Desktop or Tableau

---

## 🚀 Execution & Setup Guide

### 1. Set Up the Project Environment
Ensure Python 3 is installed, clone this repo, and install the required dependencies:
```bash
pip install pandas numpy matplotlib seaborn streamlit
```

### 2. Generate and Clean the Datasets
To recreate the data pipeline, run the following scripts:
* Generate raw data:
  ```bash
  python scripts/generate_data.py
  ```
* Clean raw datasets using Python/Pandas:
  ```bash
  python scripts/data_cleaning.py
  ```
* Load the clean tables into the SQLite database:
  ```bash
  python scripts/load_to_sqlite.py
  ```

### 3. Run SQL Analytical Queries
To execute all SQL queries against the database and output the results directly:
```bash
python scripts/run_queries.py
```

### 4. Run the Streamlit Dashboard Locally
To open and view the interactive web dashboard:
```bash
streamlit run dashboard/app.py
```

---

## 🧹 Data Cleaning Methodology (Python / Pandas)
The raw transactions contained multiple real-world anomalies:
* **Date Uniformity**: Converted dates under mixed formats (`MM/DD/YYYY` and `YYYY-MM-DD`) into ISO-compliant `YYYY-MM-DD`.
* **String Standardization**: Stripped whitespace and title-cased `Segment` and `Category` values to fix inconsistencies (e.g. `consumer` vs `Consumer`).
* **Null Value Imputation**: Filled missing `Region` entries with `'Unknown'` and dropped orders with null `CustomerID` or `OrderDate`.
* **Transaction Math**: Populated missing `Sales` and `Profit` fields by joining products cost/price lists and recalculating:
  * $\text{Sales} = \text{Quantity} \times \text{UnitPrice} \times (1 - \text{Discount})$
  * $\text{Profit} = \text{Sales} - (\text{UnitCost} \times \text{Quantity})$
* **Outliers**: Excluded transactions with negative quantities (input errors).

---

## 📊 Core Business Insights

### 1. Monthly Performance & Growth Trends
Monthly sales fluctuate between **$40,000** and **$70,000**. Demand spikes during **January**, **May**, and **December** due to corporate budget cycles. Profit margin is highly stable, maintaining **33%–38% MoM**.

### 2. Product Categories
* **Technology**: Largest revenue and profit generator. Highly efficient sales with low discount requirements.
* **Office Supplies**: High profit margin relative to product unit cost.
* **Furniture**: Strong sales volume but lower net margins due to shipping and base production cost compression.

### 3. Regional Margins
* The **South** region is the top performer ($407k in Sales, 35.9% Margin).
* The **East** region is the lowest performer ($244k in Sales, 34.7% Margin).
* All regions fall within a tight margin window (34%–36%). Therefore, efforts in the East region should target *volume sales growth* rather than price revisions.

### 4. The Impact of Discounts
The data demonstrates a clear, critical insight regarding pricing strategy:
* **0% Discount**: Outstanding **38.0% profit margin** ($483K profit on $1.27M sales).
* **15% Discount**: Compacted, but still healthy **27.5% profit margin**.
* **50% Discount**: Results in **net losses (-23.6% margin)**. Over two years, 50% discounts generated a net loss of **-$6,071.16** on 48 orders.

---

## 📈 Strategic Business Recommendations
1. **Discount Controls**: Cap standard sales discounts at a maximum of **20%**. Any discount of 50% must be completely discontinued.
2. **Focus Marketing Spend**: Target advertising and account management resources on B2B **Corporate Technology** items (Copiers, Machines), which have the highest average order value (AOV) and net profitability.
3. **East Region Campaign**: Deploy product bundling campaigns for high-margin Office Supplies in the East region during January and May to stimulate transaction volume.

---

## 🖥️ Power BI & Tableau Wireframe Details
If you are building the dashboard on your desktop:
* **Data Schema**: Star Schema model with `orders_clean` as the central Fact table, and `customers_clean` and `products_clean` as Dimension tables linked via `CustomerID` and `ProductID`.
* **DAX Measures**: Use the formulas provided in the [Dashboard Design Guide](docs/dashboard_guide.md) to calculate metrics like `Profit Margin %` and `Total Sales`.
* **Visuals**:
  * Top Row: KPI Cards for Sales, Profit, Margin, and Order Volume.
  * Middle Row: Combined Column & Line chart for Sales & Profit trends (left) and Horizontal bar chart for Regional Margins (right).
  * Bottom Row: Clustered Column chart for Category performance (left) and Grouped Column chart showing discount profitability (right).

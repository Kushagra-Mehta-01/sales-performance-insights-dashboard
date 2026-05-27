# AeroSales Global: Power BI & Tableau Dashboard Design Guide

This guide provides the exact data model configuration, metrics calculations (DAX/Calculations), and a wireframe layout to build a professional-grade Sales & Business Insights Dashboard in **Power BI Desktop** or **Tableau Desktop**.

---

## Part 1: Data Model Setup (Star Schema)
When importing the cleaned CSVs (`orders_clean.csv`, `customers_clean.csv`, `products_clean.csv`), set up your relationships as a **Star Schema**:

*   **Fact Table**: `orders_clean`
*   **Dimension Tables**: `customers_clean`, `products_clean`

### Relationships:
1.  **orders_clean (Fact)** $\leftrightarrow$ **customers_clean (Dimension)**:
    *   **Field**: `CustomerID`
    *   **Type**: Many-to-One (`* : 1`)
    *   **Filter Direction**: Single (Customers filters Orders)
2.  **orders_clean (Fact)** $\leftrightarrow$ **products_clean (Dimension)**:
    *   **Field**: `ProductID`
    *   **Type**: Many-to-One (`* : 1`)
    *   **Filter Direction**: Single (Products filters Orders)

---

## Part 2: Metrics Formulas (DAX & Calculated Fields)

Create the following measures/calculated fields in your tool:

### 1. Total Sales
*   **Power BI (DAX)**:
    ```dax
    Total Sales = SUM('orders_clean'[Sales])
    ```
*   **Tableau**:
    ```tableau
    SUM([Sales])
    ```

### 2. Total Profit
*   **Power BI (DAX)**:
    ```dax
    Total Profit = SUM('orders_clean'[Profit])
    ```
*   **Tableau**:
    ```tableau
    SUM([Profit])
    ```

### 3. Net Profit Margin (%)
*   **Power BI (DAX)**:
    ```dax
    Profit Margin = DIVIDE([Total Profit], [Total Sales], 0)
    ```
    *(Format as Percentage, e.g., `35.4%`)*
*   **Tableau**:
    ```tableau
    [Total Profit] / [Total Sales]
    ```
    *(Format as Percentage)*

### 4. Total Orders
*   **Power BI (DAX)**:
    ```dax
    Total Orders = DISTINCTCOUNT('orders_clean'[OrderID])
    ```
*   **Tableau**:
    ```tableau
    COUNTD([OrderID])
    ```

### 5. Average Discount (%)
*   **Power BI (DAX)**:
    ```dax
    Avg Discount = AVERAGE('orders_clean'[Discount])
    ```
*   **Tableau**:
    ```tableau
    AVG([Discount])
    ```

---

## Part 3: Dashboard Wireframe & Layout Design

A clean, modern executive dashboard should follow a **Z-pattern** layout (scanning top-to-bottom, left-to-right).

```
+-----------------------------------------------------------------------------------+
|  [LOGO]  AeroSales Global Performance Dashboard            [Filters: Region / Cat]|
+-----------------------------------------------------------------------------------+
|  +------------------+  +------------------+  +------------------+  +-----------+  |
|  |   Total Sales    |  |   Total Profit   |  |  Profit Margin   |  |Tot Orders |  |
|  |    $1.49M        |  |    $529.31K      |  |     35.6%        |  |   1,222   |  |
|  +------------------+  +------------------+  +------------------+  +-----------+  |
+-----------------------------------------------------------------------------------+
|  +--------------------------------------------+  +-----------------------------+  |
|  | VISUAL 1: Sales & Profit MoM Trends        |  | VISUAL 2: Regional Margins  |  |
|  | (Combo Line + Column Chart)                |  | (Horizontal Bar Chart)      |  |
|  | - X-Axis: OrderDate (Month)                |  | - Y-Axis: Region            |  |
|  | - Columns: Sales | Line: Profit            |  | - X-Axis: Profit Margin %   |  |
|  +--------------------------------------------+  +-----------------------------+  |
+-----------------------------------------------------------------------------------+
|  +-----------------------------+  +--------------------------------------------+  |
|  | VISUAL 3: Cat Profitability |  | VISUAL 4: Discount Strategy Impact         |  |
|  | (Clustered Column Chart)     |  | (Scatter / Column Grouped Chart)            |  |
|  | - X-Axis: Product Category  |  | - X-Axis: Discount Level (0%, 15%, 50%)    |  |
|  | - Values: Sales & Profit    |  | - Columns: Total Profit | Line: Margin %   |  |
|  +-----------------------------+  +--------------------------------------------+  |
+-----------------------------------------------------------------------------------+
```

### Visual Specifications:
1.  **Colors (Harmonious Theme)**:
    *   **Primary Sales Color**: `#4361EE` (Royal Blue)
    *   **Profit Accent Color**: `#4CC9F0` (Bright Teal)
    *   **Loss/Warning Color**: `#F72585` (Deep Pink/Coral)
    *   **Background**: `#F8F9FA` (Clean Light Gray)
2.  **Interactive Slicers / Filters**:
    *   Place a horizontal slicer for **Region** (North, East, West, Central, South) at the top right.
    *   Place a dropdown slicer for **Customer Segment** (Consumer, Corporate, Home Office).
    *   Place a date slider/range filter for **Order Date**.

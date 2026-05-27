# Business Requirements Document (BRD)
## Project: Sales Data Analysis & Business Insights Dashboard
**Client**: AeroSales Global (Global Retail & B2B Distributor)
**Prepared By**: Junior Data Analyst (You) & Senior Mentor (Antigravity)

---

## 1. Project Background
AeroSales Global sells corporate office supplies, furniture, and technology products across multiple regions (East, West, Central, South) to corporate, consumer, and home office segments. The executive team lacks a unified view of their sales performance, customer profitability, and discount effectiveness.

Currently, data is scattered across CSV files, and decision-making is reactive rather than data-driven. This project aims to centralize their sales transactions, clean the data, query it using SQL, and build a Power BI/Tableau dashboard to provide actionable insights.

---

## 2. Key Business Questions (Requirements)
The dashboard and analysis must answer the following key questions:
1. **Sales & Profitability Trends**: 
   * What is our month-over-month (MoM) sales and profit trend?
   * Are there seasonal spikes in specific months?
2. **Product Performance**:
   * Which product categories and sub-categories generate the most revenue?
   * Which products are actually unprofitable (e.g., due to high discounts)?
3. **Customer Segmentation**:
   * Which customer segment (Consumer, Corporate, Home Office) is our most valuable?
   * What is the Average Order Value (AOV) and purchase frequency per segment?
4. **Geographic Distribution**:
   * Which regions and states are underperforming in profit margin despite high sales?
5. **Discount Strategy Impact**:
   * How does offering discounts impact our profit margins? Is there a correlation between high discounts (>20%) and net losses?

---

## 3. Key Performance Indicators (KPIs)
We will define and calculate the following metrics:
*   **Total Sales ($)**: Total revenue generated from orders.
*   **Total Profit ($)**: Total net profit (Sales - Cost - Discounts).
*   **Profit Margin (%)**: `(Total Profit / Total Sales) * 100`.
*   **Total Orders**: Unique count of orders placed.
*   **Average Discount (%)**: Mean discount rate applied across transactions.
*   **Customer Acquisition / Signup Growth**: Tracking new customers signing up over time.

---

## 4. Source Data Model
Our source data consists of three tables:
1.  **Customers**: Customer details, regional association, and signup dates.
2.  **Products**: Product categorization, base cost, and list price.
3.  **Orders**: Transaction records containing quantity ordered, discounts applied, shipping details, and dates.

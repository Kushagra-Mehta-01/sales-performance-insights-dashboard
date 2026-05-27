# Resume & Interview Preparation Guide
## Project: Sales Performance & Business Insights Dashboard

This document provides high-impact resume bullet points (ATS-friendly) and a conversational framework to explain this project during technical and business interviews.

---

## 1. Resume Project Description (ATS-Optimized Bullet Points)

Add this project under your **"Projects"** section using these professional, result-driven bullets:

**Sales Performance & Business Insights Dashboard (End-to-End Data Project)**
*   **Engineered** an end-to-end data analysis pipeline utilizing **Python (Pandas)** to extract, clean, and consolidate over 1,200 transactional records across Customers, Products, and Orders databases.
*   **Designed and implemented** a relational database schema in **SQLite**, creating standardized primary/foreign keys and writing advanced analytical queries to evaluate monthly sales trends, customer segments, and regional profitability.
*   **Discovered** critical profitability leaks where aggressive 50% discounts resulted in a negative **-23.6% profit margin** and generated over $6,000 in net losses, leading to a strategic recommendation to cap sales discounts at 20%.
*   **Configured** a relational **Star Schema** data model and structured a step-by-step UI wireframe and DAX metric formulation guide for **Power BI / Tableau** to support interactive executive decision-making.
*   **Built** a local interactive web dashboard using **Streamlit** to showcase real-time KPIs (Total Sales, Profit Margin, Orders) and cross-filtering across regions and product categories.

---

## 2. Interview Explanation: The STAR Method

When an interviewer asks, *"Tell me about a data project you worked on,"* use this structured narrative:

*   **Situation (S)**: "I wanted to evaluate sales performance and discount effectiveness for a retail distributor, AeroSales Global, who lacked a centralized view of their operations. Data was fragmented across messy customer, product, and transactional CSV files."
*   **Task (T)**: "My goal was to clean and consolidate the files, construct a relational database, run SQL queries to uncover business trends, and design an interactive executive dashboard outlining regional margins, product category profitability, and discount impacts."
*   **Action (A)**: 
    *   "First, I wrote a Python script using **Pandas** to clean raw datasets. I standardized inconsistent date formats, resolved capitalization mismatches, handled missing regions, and calculated missing sales/profit columns by merging product list prices."
    *   "Second, I loaded the cleaned tables into a **SQLite** database under standard primary/foreign key relations. I wrote analytical SQL queries utilizing aggregations, table joins, and date formatting to pull key metrics."
    *   "Third, I designed a **Star Schema** dashboard wireframe for Power BI/Tableau, detailing DAX measures for KPIs, and built a companion web dashboard using **Streamlit** to test user interaction."
*   **Result (R)**: "The analysis revealed that 50% discounts were destroying net profits, resulting in a -23.6% margin. By proposing a 20% discount cap and shifting marketing focus to high-margin Technology categories (like Copiers), we identified opportunities to immediately reclaim over $6,000 in annual lost profits while increasing overall segment margins."

---

## 3. Potential Interview Q&A

### Q1: "How did you handle the messy dates in Python?"
*   *Answer*: "I used Pandas' `pd.to_datetime` function with `errors='coerce'`. This converted all inconsistent date strings (both MM/DD/YYYY and YYYY-MM-DD) into standard Timestamp objects, coercing invalid values to NaT. Then I formatted them to standard `YYYY-MM-DD` strings using `.dt.strftime()` and filtered out rows that had missing date coordinates to protect database integrity."

### Q2: "Why did you design a Star Schema for the dashboard instead of a single flat table?"
*   *Answer*: "Using a Star Schema is a BI best practice because it separates transactional facts (Orders) from descriptive attributes (Customers and Products). This reduces data redundancy, improves query performance in BI tools, and makes the model easier to maintain and scale if new attributes (like customer addresses or product dimensions) are added later."

### Q3: "What was the most interesting business insight you uncovered?"
*   *Answer*: "The discount analysis was the most impactful. While the sales team assumed that 50% promotions were driving high volume and revenue, the SQL query showed that the 50% discount tier generated a net loss of over $6,000 across 48 orders. It proved that the discount margin was greater than our products' markups. Capturing this leak was an easy business win that didn't affect our main customer segments, who mostly purchased at 0% or 15% discount tiers."

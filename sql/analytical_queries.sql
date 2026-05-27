-- ====================================================================
-- SQL Analytical Queries for AeroSales Global Sales Dashboard
-- ====================================================================

-- 1. Monthly Sales & Profitability Trends (MoM Growth)
-- Answers: What is our sales and profit trend over time?
SELECT 
    strftime('%Y-%m', OrderDate) AS Month,
    ROUND(SUM(Sales), 2) AS TotalSales,
    ROUND(SUM(Profit), 2) AS TotalProfit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS ProfitMarginPct
FROM orders
GROUP BY Month
ORDER BY Month;


-- 2. Top 10 Most Profitable Products
-- Answers: Which products generate the most net profits for the business?
SELECT 
    p.ProductID,
    p.ProductName,
    p.Category,
    p.SubCategory,
    ROUND(SUM(o.Sales), 2) AS TotalSales,
    ROUND(SUM(o.Profit), 2) AS TotalProfit,
    SUM(o.Quantity) AS TotalQuantitySold
FROM orders o
JOIN products p ON o.ProductID = p.ProductID
GROUP BY p.ProductID, p.ProductName, p.Category, p.SubCategory
ORDER BY TotalProfit DESC
LIMIT 10;


-- 3. Least Profitable Products (Loss Makers)
-- Answers: Which products are generating losses (e.g. due to heavy discounts)?
SELECT 
    p.ProductID,
    p.ProductName,
    p.Category,
    p.SubCategory,
    ROUND(SUM(o.Sales), 2) AS TotalSales,
    ROUND(SUM(o.Profit), 2) AS TotalProfit,
    SUM(o.Quantity) AS TotalQuantitySold
FROM orders o
JOIN products p ON o.ProductID = p.ProductID
GROUP BY p.ProductID, p.ProductName, p.Category, p.SubCategory
HAVING TotalProfit < 0
ORDER BY TotalProfit ASC;


-- 4. Customer Segment Performance & Average Order Value (AOV)
-- Answers: Which customer segments are most valuable and have the highest transaction size?
SELECT 
    c.Segment,
    COUNT(DISTINCT o.CustomerID) AS UniqueCustomers,
    COUNT(DISTINCT o.OrderID) AS TotalOrders,
    ROUND(SUM(o.Sales), 2) AS TotalSales,
    ROUND(SUM(o.Profit), 2) AS TotalProfit,
    ROUND(SUM(o.Sales) / COUNT(DISTINCT o.OrderID), 2) AS AverageOrderValue,
    ROUND((SUM(o.Profit) / SUM(o.Sales)) * 100, 2) AS ProfitMarginPct
FROM orders o
JOIN customers c ON o.CustomerID = c.CustomerID
GROUP BY c.Segment
ORDER BY TotalSales DESC;


-- 5. Regional Sales & Profitability Distribution
-- Answers: Which sales regions are performing best vs. struggling with profit margins?
SELECT 
    c.Region,
    ROUND(SUM(o.Sales), 2) AS TotalSales,
    ROUND(SUM(o.Profit), 2) AS TotalProfit,
    ROUND((SUM(o.Profit) / SUM(o.Sales)) * 100, 2) AS ProfitMarginPct
FROM orders o
JOIN customers c ON o.CustomerID = c.CustomerID
GROUP BY c.Region
ORDER BY TotalSales DESC;


-- 6. Discount Strategy Impact Analysis
-- Answers: How do different discount levels affect our overall sales and profitability?
SELECT 
    Discount * 100 AS DiscountPct,
    COUNT(*) AS OrderCount,
    ROUND(SUM(Sales), 2) AS TotalSales,
    ROUND(SUM(Profit), 2) AS TotalProfit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS ProfitMarginPct
FROM orders
GROUP BY Discount
ORDER BY Discount;

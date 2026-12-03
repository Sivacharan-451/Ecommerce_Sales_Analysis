
CREATE DATABASE IF NOT EXISTS ecommerce_analysis;
USE ecommerce_analysis;

-- Create sales table
CREATE TABLE IF NOT EXISTS ecommerce_sales (
    InvoiceNo VARCHAR(20),
    StockCode VARCHAR(20),
    Description VARCHAR(255),
    Quantity INT,
    InvoiceDate DATETIME,
    UnitPrice DECIMAL(10,2),
    CustomerID VARCHAR(30),
    Country VARCHAR(100),
    TransactionType VARCHAR(30),
    Revenue DECIMAL(12,2),
    `Year` INT,
    `Month` INT,
    MonthName VARCHAR(20),
    YearMonth VARCHAR(7)
);

-- Check the imported data
SELECT COUNT(*) AS total_records
FROM ecommerce_sales;

SELECT *
FROM ecommerce_sales
LIMIT 10;

DESCRIBE ecommerce_sales;

-- Check missing values
SELECT
    SUM(InvoiceNo IS NULL) AS missing_invoice,
    SUM(StockCode IS NULL) AS missing_stockcode,
    SUM(Description IS NULL) AS missing_description,
    SUM(Quantity IS NULL) AS missing_quantity,
    SUM(InvoiceDate IS NULL) AS missing_date,
    SUM(UnitPrice IS NULL) AS missing_price,
    SUM(CustomerID IS NULL) AS missing_customer,
    SUM(Country IS NULL) AS missing_country
FROM ecommerce_sales;


-- Overall sales performance
SELECT
    ROUND(SUM(Revenue), 2) AS total_revenue,
    SUM(Quantity) AS total_quantity,
    COUNT(DISTINCT InvoiceNo) AS total_invoices,
    COUNT(DISTINCT CustomerID) AS total_customers,
    COUNT(DISTINCT StockCode) AS total_products
FROM ecommerce_sales;


-- Monthly revenue
SELECT
    YearMonth,
    ROUND(SUM(Revenue), 2) AS monthly_revenue
FROM ecommerce_sales
GROUP BY YearMonth
ORDER BY YearMonth;


-- Monthly quantity sold
SELECT
    YearMonth,
    SUM(Quantity) AS monthly_quantity
FROM ecommerce_sales
GROUP BY YearMonth
ORDER BY YearMonth;


-- Top 10 products by revenue
SELECT
    StockCode,
    Description,
    ROUND(SUM(Revenue), 2) AS total_revenue
FROM ecommerce_sales
GROUP BY StockCode, Description
ORDER BY total_revenue DESC
LIMIT 10;


-- Top 10 products by quantity
SELECT
    StockCode,
    Description,
    SUM(Quantity) AS total_quantity
FROM ecommerce_sales
GROUP BY StockCode, Description
ORDER BY total_quantity DESC
LIMIT 10;


-- Revenue by country
SELECT
    Country,
    ROUND(SUM(Revenue), 2) AS total_revenue
FROM ecommerce_sales
GROUP BY Country
ORDER BY total_revenue DESC;


-- Top 5 countries by revenue
SELECT
    Country,
    ROUND(SUM(Revenue), 2) AS total_revenue
FROM ecommerce_sales
GROUP BY Country
ORDER BY total_revenue DESC
LIMIT 5;


-- Top 10 customers by revenue
SELECT
    CustomerID,
    ROUND(SUM(Revenue), 2) AS customer_revenue
FROM ecommerce_sales
WHERE CustomerID <> 'Unknown'
GROUP BY CustomerID
ORDER BY customer_revenue DESC
LIMIT 10;


-- Customer purchase frequency
SELECT
    CustomerID,
    COUNT(DISTINCT InvoiceNo) AS purchase_frequency
FROM ecommerce_sales
WHERE CustomerID <> 'Unknown'
GROUP BY CustomerID
ORDER BY purchase_frequency DESC
LIMIT 10;


-- Average order value
SELECT
    ROUND(
        SUM(Revenue) / NULLIF(COUNT(DISTINCT InvoiceNo), 0),
        2
    ) AS average_order_value
FROM ecommerce_sales;


-- Daily revenue
SELECT
    DATE(InvoiceDate) AS sales_date,
    ROUND(SUM(Revenue), 2) AS daily_revenue
FROM ecommerce_sales
GROUP BY DATE(InvoiceDate)
ORDER BY sales_date;


-- Transaction type analysis
SELECT
    TransactionType,
    COUNT(*) AS total_records,
    SUM(Quantity) AS total_quantity,
    ROUND(SUM(Revenue), 2) AS total_revenue
FROM ecommerce_sales
GROUP BY TransactionType;


-- Returns and cancellations
SELECT
    TransactionType,
    COUNT(DISTINCT InvoiceNo) AS total_invoices,
    SUM(ABS(Quantity)) AS returned_quantity,
    ROUND(SUM(ABS(Revenue)), 2) AS return_value
FROM ecommerce_sales
WHERE TransactionType IN ('Return/Cancellation', 'Cancellation')
GROUP BY TransactionType;


-- Revenue by month
SELECT
    `Month`,
    MonthName,
    ROUND(SUM(Revenue), 2) AS monthly_revenue
FROM ecommerce_sales
GROUP BY `Month`, MonthName
ORDER BY `Month`;


-- Yearly revenue
SELECT
    `Year`,
    ROUND(SUM(Revenue), 2) AS yearly_revenue
FROM ecommerce_sales
GROUP BY `Year`
ORDER BY `Year`;


-- Average selling price by product
SELECT
    StockCode,
    Description,
    ROUND(AVG(UnitPrice), 2) AS average_price
FROM ecommerce_sales
GROUP BY StockCode, Description
ORDER BY average_price DESC;


-- Top customers by net revenue
SELECT
    CustomerID,
    ROUND(SUM(Revenue), 2) AS net_revenue
FROM ecommerce_sales
WHERE CustomerID <> 'Unknown'
GROUP BY CustomerID
HAVING net_revenue > 0
ORDER BY net_revenue DESC
LIMIT 10;


-- Sales performance by transaction type
SELECT
    TransactionType,
    ROUND(SUM(Revenue), 2) AS revenue,
    SUM(Quantity) AS quantity,
    COUNT(*) AS transaction_records
FROM ecommerce_sales
GROUP BY TransactionType
ORDER BY revenue DESC;


-- Country-wise revenue contribution
SELECT
    Country,
    ROUND(SUM(Revenue), 2) AS country_revenue,
    ROUND(
        SUM(Revenue) * 100 /
        NULLIF((SELECT SUM(Revenue) FROM ecommerce_sales), 0),
        2
    ) AS revenue_percentage
FROM ecommerce_sales
GROUP BY Country
ORDER BY country_revenue DESC;


-- Product-wise revenue contribution
SELECT
    StockCode,
    Description,
    ROUND(SUM(Revenue), 2) AS product_revenue,
    ROUND(
        SUM(Revenue) * 100 /
        NULLIF((SELECT SUM(Revenue) FROM ecommerce_sales), 0),
        2
    ) AS revenue_percentage
FROM ecommerce_sales
GROUP BY StockCode, Description
ORDER BY product_revenue DESC;


-- Final database summary
SELECT
    COUNT(*) AS total_records,
    ROUND(SUM(Revenue), 2) AS net_revenue,
    COUNT(DISTINCT CustomerID) AS unique_customers,
    COUNT(DISTINCT StockCode) AS unique_products,
    COUNT(DISTINCT Country) AS countries
FROM ecommerce_sales;

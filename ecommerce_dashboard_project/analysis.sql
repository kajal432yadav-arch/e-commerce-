-- SQL Analysis for Madhav Ecommerce Sales Dashboard

-- 1. KPI Calculations: Total Amount, Profit, Quantity, and AOV
SELECT 
    SUM(Amount) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    SUM(Quantity) AS Total_Quantity,
    ROUND(SUM(Amount) / COUNT(Order_ID), 2) AS Average_Order_Value (AOV)
FROM madhav_orders;

-- 2. Top 5 States by Sales Amount
SELECT 
    State, 
    SUM(Amount) AS Sales_Amount
FROM madhav_orders
GROUP BY State
ORDER BY Sales_Amount DESC
LIMIT 5;

-- 3. Quantity Distribution by Category
SELECT 
    Category, 
    SUM(Quantity) AS Total_Quantity,
    ROUND(SUM(Quantity) * 100.0 / (SELECT SUM(Quantity) FROM madhav_orders), 2) AS Percentage
FROM madhav_orders
GROUP BY Category
ORDER BY Total_Quantity DESC;

-- 4. Monthly Profit/Loss Trend
SELECT 
    STRFTIME('%m', Order_Date) AS Month_Num,
    CASE STRFTIME('%m', Order_Date)
        WHEN '01' THEN 'January' WHEN '02' THEN 'February' WHEN '03' THEN 'March'
        WHEN '04' THEN 'April' WHEN '05' THEN 'May' WHEN '06' THEN 'June'
        WHEN '07' THEN 'July' WHEN '08' THEN 'August' WHEN '09' THEN 'September'
        WHEN '10' THEN 'October' WHEN '11' THEN 'November' WHEN '12' THEN 'December'
    END AS Month_Name,
    SUM(Profit) AS Monthly_Profit
FROM madhav_orders
GROUP BY Month_Num
ORDER BY Month_Num;

-- 5. Top 5 Customers by Purchase Amount
SELECT 
    Customer_Name, 
    SUM(Amount) AS Total_Purchase
FROM madhav_orders
GROUP BY Customer_Name
ORDER BY Total_Purchase DESC
LIMIT 5;

-- 6. Profit by Sub-Category
SELECT 
    Sub_Category, 
    SUM(Profit) AS Total_Profit
FROM madhav_orders
GROUP BY Sub_Category
ORDER BY Total_Profit DESC;

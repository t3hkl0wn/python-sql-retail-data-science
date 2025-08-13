-- Total spending per customer
SELECT CustomerID, SUM(Quantity * UnitPrice) AS TotalSpend
FROM online_retail
GROUP BY CustomerID
ORDER BY TotalSpend DESC;

-- Purchase frequency
SELECT CustomerID, COUNT(DISTINCT InvoiceNo) AS NumOrders
FROM online_retail
GROUP BY CustomerID
ORDER BY NumOrders DESC;

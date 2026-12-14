USE AdventureWorksLT2025;
GO

/* 1. DATA QUALITY CHECK */

SELECT
    (SELECT SUM(SubTotal)
     FROM SalesLT.SalesOrderHeader) AS HeaderSubTotal,

    (SELECT SUM(LineTotal)
     FROM SalesLT.SalesOrderDetail) AS DetailRevenue,

    (SELECT SUM(SubTotal)
     FROM SalesLT.SalesOrderHeader)
    -
    (SELECT SUM(LineTotal)
     FROM SalesLT.SalesOrderDetail)
     AS Difference;


/* 2. PRODUCT PERFORMANCE */

SELECT TOP 10

    p.ProductID,
    p.Name AS ProductName,

    parent.Name AS MainCategory,
    pc.Name AS SubCategory,

    SUM(sod.OrderQty) AS TotalUnitsSold,

    COUNT(DISTINCT sod.SalesOrderID) AS TotalOrders,

    SUM(sod.LineTotal) AS TotalRevenue

FROM SalesLT.SalesOrderDetail sod

INNER JOIN SalesLT.Product p
    ON sod.ProductID = p.ProductID

LEFT JOIN SalesLT.ProductCategory pc
    ON p.ProductCategoryID = pc.ProductCategoryID

LEFT JOIN SalesLT.ProductCategory parent
    ON pc.ParentProductCategoryID = parent.ProductCategoryID

GROUP BY

    p.ProductID,
    p.Name,
    parent.Name,
    pc.Name

ORDER BY TotalRevenue DESC;

/* 3. PRODUCT CATEGORY PERFORMANCE */

SELECT

    COALESCE(parent.Name, pc.Name, 'Uncategorized')
        AS MainCategory,

    SUM(sod.LineTotal) AS TotalRevenue,

    SUM(sod.OrderQty) AS TotalUnitsSold,

    COUNT(DISTINCT sod.SalesOrderID) AS TotalOrders,

    COUNT(DISTINCT p.ProductID) AS UniqueProducts

FROM SalesLT.SalesOrderDetail sod

INNER JOIN SalesLT.Product p
    ON sod.ProductID = p.ProductID

LEFT JOIN SalesLT.ProductCategory pc
    ON p.ProductCategoryID = pc.ProductCategoryID

LEFT JOIN SalesLT.ProductCategory parent
    ON pc.ParentProductCategoryID = parent.ProductCategoryID

GROUP BY
    COALESCE(parent.Name, pc.Name, 'Uncategorized')

ORDER BY TotalRevenue DESC;


/* 4. CUSTOMER PERFORMANCE */

SELECT TOP 10

    c.CustomerID,

    CASE
        WHEN c.CompanyName IS NOT NULL
            THEN c.CompanyName
        ELSE CONCAT(c.FirstName, ' ', c.LastName)
    END AS CustomerName,

    COUNT(DISTINCT h.SalesOrderID) AS TotalOrders,

    SUM(d.OrderQty) AS TotalUnitsPurchased,

    SUM(d.LineTotal) AS TotalRevenue,

    CAST(
        SUM(d.LineTotal) /
        NULLIF(COUNT(DISTINCT h.SalesOrderID), 0)
        AS DECIMAL(18,2)
    ) AS AverageOrderValue

FROM SalesLT.Customer c

INNER JOIN SalesLT.SalesOrderHeader h
    ON c.CustomerID = h.CustomerID

INNER JOIN SalesLT.SalesOrderDetail d
    ON h.SalesOrderID = d.SalesOrderID

GROUP BY
    c.CustomerID,
    c.CompanyName,
    c.FirstName,
    c.LastName

ORDER BY TotalRevenue DESC;


/* 5. GEOGRAPHIC SALES PERFORMANCE */

SELECT TOP 10

    a.CountryRegion,
    a.StateProvince,
    a.City,

    COUNT(DISTINCT h.SalesOrderID) AS TotalOrders,

    COUNT(DISTINCT h.CustomerID) AS UniqueCustomers,

    SUM(d.OrderQty) AS TotalUnitsSold,

    SUM(d.LineTotal) AS TotalRevenue

FROM SalesLT.SalesOrderHeader h

INNER JOIN SalesLT.SalesOrderDetail d
    ON h.SalesOrderID = d.SalesOrderID

LEFT JOIN SalesLT.Address a
    ON h.ShipToAddressID = a.AddressID

GROUP BY
    a.CountryRegion,
    a.StateProvince,
    a.City

ORDER BY TotalRevenue DESC;


/* 6. OVERALL SALES KPIs */

SELECT

    COUNT(DISTINCT h.SalesOrderID) AS TotalOrders,

    COUNT(DISTINCT h.CustomerID) AS UniqueCustomers,

    COUNT(DISTINCT d.ProductID) AS ProductsSold,

    SUM(d.OrderQty) AS TotalUnitsSold,

    SUM(d.LineTotal) AS TotalRevenue,

    CAST(
        SUM(d.LineTotal) /
        NULLIF(COUNT(DISTINCT h.SalesOrderID), 0)
        AS DECIMAL(18,2)
    ) AS AverageOrderValue

FROM SalesLT.SalesOrderHeader h

INNER JOIN SalesLT.SalesOrderDetail d
    ON h.SalesOrderID = d.SalesOrderID;

-- SQLForge LiveOps - Views Creation Script

USE SQLForgeLiveOps;
GO

-- =============================================
-- ACTIVE CUSTOMERS VIEW
-- =============================================
IF EXISTS (SELECT * FROM sys.views WHERE name = 'vw_ActiveCustomers' AND schema_id = SCHEMA_ID('dbo'))
    DROP VIEW dbo.vw_ActiveCustomers;
GO

CREATE VIEW dbo.vw_ActiveCustomers
AS
SELECT 
    CustomerId,
    Email,
    FirstName,
    LastName,
    Phone,
    DateOfBirth,
    Gender,
    Username,
    Website,
    CompanyName,
    JobTitle,
    ImageUrl,
    CreatedAt,
    UpdatedAt,
    SourceSystem,
    SourceRecordId
FROM dbo.Customers
WHERE IsActive = 1 AND SoftDeletedAt IS NULL;
GO

-- =============================================
-- ORDER SUMMARY VIEW
-- =============================================
IF EXISTS (SELECT * FROM sys.views WHERE name = 'vw_OrderSummary' AND schema_id = SCHEMA_ID('dbo'))
    DROP VIEW dbo.vw_OrderSummary;
GO

CREATE VIEW dbo.vw_OrderSummary
AS
SELECT 
    o.OrderId,
    o.OrderDate,
    o.TotalAmount,
    o.Status,
    o.CustomerId,
    c.Email AS CustomerEmail,
    c.FirstName + ' ' + c.LastName AS CustomerName,
    COUNT(oi.OrderItemId) AS TotalItems,
    SUM(oi.Quantity) AS TotalQuantity
FROM dbo.Orders o
LEFT JOIN dbo.Customers c ON o.CustomerId = c.CustomerId
LEFT JOIN dbo.OrderItems oi ON o.OrderId = oi.OrderId
WHERE o.IsActive = 1 AND o.SoftDeletedAt IS NULL
GROUP BY 
    o.OrderId,
    o.OrderDate,
    o.TotalAmount,
    o.Status,
    o.CustomerId,
    c.Email,
    c.FirstName,
    c.LastName;
GO

-- =============================================
-- PRODUCT CATALOG VIEW
-- =============================================
IF EXISTS (SELECT * FROM sys.views WHERE name = 'vw_ProductCatalog' AND schema_id = SCHEMA_ID('dbo'))
    DROP VIEW dbo.vw_ProductCatalog;
GO

CREATE VIEW dbo.vw_ProductCatalog
AS
SELECT 
    ProductId,
    Title,
    Description,
    Price,
    Category,
    Brand,
    ImageUrl,
    Rating,
    Stock,
    SKU,
    SourceSystem,
    CreatedAt,
    UpdatedAt
FROM dbo.Products
WHERE IsActive = 1 AND SoftDeletedAt IS NULL;
GO

-- =============================================
-- INGESTION STATUS VIEW
-- =============================================
IF EXISTS (SELECT * FROM sys.views WHERE name = 'vw_IngestionStatus' AND schema_id = SCHEMA_ID('dbo'))
    DROP VIEW dbo.vw_IngestionStatus;
GO

CREATE VIEW dbo.vw_IngestionStatus
AS
SELECT 
    ir.RunId,
    ir.RunStartTime,
    ir.RunEndTime,
    ir.Status,
    ir.TotalEndpoints,
    ir.SuccessfulEndpoints,
    ir.FailedEndpoints,
    ir.TotalRowsFetched,
    ir.TotalRowsInserted,
    DATEDIFF(SECOND, ir.RunStartTime, ISNULL(ir.RunEndTime, GETUTCDATE())) AS DurationSeconds,
    ird.SourceSystem,
    ird.Endpoint,
    ird.Status AS EndpointStatus,
    ird.RowsFetched,
    ird.RowsInserted,
    ird.RowsUpdated,
    ird.RowsRejected,
    ird.ErrorMessage
FROM audit.IngestRuns ir
LEFT JOIN audit.IngestRunDetails ird ON ir.RunId = ird.RunId;
GO

-- =============================================
-- DATA QUALITY DASHBOARD VIEW
-- =============================================
IF EXISTS (SELECT * FROM sys.views WHERE name = 'vw_DataQualityDashboard' AND schema_id = SCHEMA_ID('dbo'))
    DROP VIEW dbo.vw_DataQualityDashboard;
GO

CREATE VIEW dbo.vw_DataQualityDashboard
AS
SELECT 
    IssueType,
    Severity,
    TableName,
    COUNT(*) AS IssueCount,
    MIN(DetectedAt) AS FirstDetected,
    MAX(DetectedAt) AS LastDetected,
    SUM(CASE WHEN ResolvedAt IS NOT NULL THEN 1 ELSE 0 END) AS ResolvedCount,
    SUM(CASE WHEN ResolvedAt IS NULL THEN 1 ELSE 0 END) AS OpenCount
FROM audit.DataQualityIssues
GROUP BY IssueType, Severity, TableName;
GO

-- =============================================
-- LATEST INGESTION RUN VIEW
-- =============================================
IF EXISTS (SELECT * FROM sys.views WHERE name = 'vw_LatestIngestionRun' AND schema_id = SCHEMA_ID('dbo'))
    DROP VIEW dbo.vw_LatestIngestionRun;
GO

CREATE VIEW dbo.vw_LatestIngestionRun
AS
SELECT TOP 1
    ir.RunId,
    ir.RunStartTime,
    ir.RunEndTime,
    ir.Status,
    ir.TotalEndpoints,
    ir.SuccessfulEndpoints,
    ir.FailedEndpoints,
    ir.TotalRowsFetched,
    ir.TotalRowsInserted,
    ir.ErrorMessage
FROM audit.IngestRuns ir
ORDER BY ir.RunStartTime DESC;
GO

PRINT 'Views created successfully';
GO


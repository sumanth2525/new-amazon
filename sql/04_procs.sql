-- SQLForge LiveOps - Stored Procedures Script

USE SQLForgeLiveOps;
GO

-- =============================================
-- INGEST SNAPSHOT TO SANDBOX
-- =============================================
IF EXISTS (SELECT * FROM sys.procedures WHERE name = 'usp_IngestSnapshotToSandbox' AND schema_id = SCHEMA_ID('dbo'))
    DROP PROCEDURE dbo.usp_IngestSnapshotToSandbox;
GO

CREATE PROCEDURE dbo.usp_IngestSnapshotToSandbox
AS
BEGIN
    SET NOCOUNT ON;
    
    BEGIN TRY
        BEGIN TRANSACTION;
        
        -- Drop existing sandbox tables
        IF EXISTS (SELECT * FROM sys.tables WHERE name = 'Customers' AND schema_id = SCHEMA_ID('sandbox'))
            DROP TABLE sandbox.Customers;
        IF EXISTS (SELECT * FROM sys.tables WHERE name = 'Products' AND schema_id = SCHEMA_ID('sandbox'))
            DROP TABLE sandbox.Products;
        IF EXISTS (SELECT * FROM sys.tables WHERE name = 'Orders' AND schema_id = SCHEMA_ID('sandbox'))
            DROP TABLE sandbox.Orders;
        IF EXISTS (SELECT * FROM sys.tables WHERE name = 'OrderItems' AND schema_id = SCHEMA_ID('sandbox'))
            DROP TABLE sandbox.OrderItems;
        IF EXISTS (SELECT * FROM sys.tables WHERE name = 'Posts' AND schema_id = SCHEMA_ID('sandbox'))
            DROP TABLE sandbox.Posts;
        IF EXISTS (SELECT * FROM sys.tables WHERE name = 'Comments' AND schema_id = SCHEMA_ID('sandbox'))
            DROP TABLE sandbox.Comments;
        
        -- Create sandbox tables as copies
        SELECT * INTO sandbox.Customers FROM dbo.Customers WHERE IsActive = 1 AND SoftDeletedAt IS NULL;
        SELECT * INTO sandbox.Products FROM dbo.Products WHERE IsActive = 1 AND SoftDeletedAt IS NULL;
        SELECT * INTO sandbox.Orders FROM dbo.Orders WHERE IsActive = 1 AND SoftDeletedAt IS NULL;
        SELECT * INTO sandbox.OrderItems FROM dbo.OrderItems WHERE IsActive = 1 AND SoftDeletedAt IS NULL;
        SELECT * INTO sandbox.Posts FROM dbo.Posts WHERE IsActive = 1 AND SoftDeletedAt IS NULL;
        SELECT * INTO sandbox.Comments FROM dbo.Comments WHERE IsActive = 1 AND SoftDeletedAt IS NULL;
        
        COMMIT TRANSACTION;
        
        SELECT 'Sandbox tables refreshed successfully' AS Result;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;
        
        DECLARE @ErrorMessage NVARCHAR(MAX) = ERROR_MESSAGE();
        THROW 50000, @ErrorMessage, 1;
    END CATCH
END;
GO

-- =============================================
-- SOFT DELETE CUSTOMER
-- =============================================
IF EXISTS (SELECT * FROM sys.procedures WHERE name = 'usp_SoftDeleteCustomer' AND schema_id = SCHEMA_ID('dbo'))
    DROP PROCEDURE dbo.usp_SoftDeleteCustomer;
GO

CREATE PROCEDURE dbo.usp_SoftDeleteCustomer
    @CustomerId INT,
    @DeletedBy NVARCHAR(100) = NULL,
    @Reason NVARCHAR(500) = NULL
AS
BEGIN
    SET NOCOUNT ON;
    
    BEGIN TRY
        BEGIN TRANSACTION;
        
        -- Get original data for ledger
        DECLARE @OriginalData NVARCHAR(MAX);
        SELECT @OriginalData = (
            SELECT * FROM dbo.Customers WHERE CustomerId = @CustomerId
            FOR JSON AUTO
        );
        
        -- Soft delete customer
        UPDATE dbo.Customers
        SET IsActive = 0,
            SoftDeletedAt = GETUTCDATE(),
            UpdatedAt = GETUTCDATE()
        WHERE CustomerId = @CustomerId;
        
        -- Soft delete related addresses
        UPDATE dbo.Addresses
        SET IsActive = 0,
            SoftDeletedAt = GETUTCDATE(),
            UpdatedAt = GETUTCDATE()
        WHERE CustomerId = @CustomerId;
        
        -- Write to deletion ledger
        INSERT INTO audit.DeletionLedger (TableName, RecordId, DeletedBy, Reason, OriginalData)
        VALUES ('Customers', @CustomerId, @DeletedBy, @Reason, @OriginalData);
        
        COMMIT TRANSACTION;
        
        SELECT 'Customer soft deleted successfully' AS Result;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;
        
        DECLARE @ErrorMessage NVARCHAR(MAX) = ERROR_MESSAGE();
        THROW 50000, @ErrorMessage, 1;
    END CATCH
END;
GO

-- =============================================
-- MOVE SOFT DELETED TO LEDGER
-- =============================================
IF EXISTS (SELECT * FROM sys.procedures WHERE name = 'usp_MoveSoftDeletedToLedger' AND schema_id = SCHEMA_ID('dbo'))
    DROP PROCEDURE dbo.usp_MoveSoftDeletedToLedger;
GO

CREATE PROCEDURE dbo.usp_MoveSoftDeletedToLedger
    @TableName NVARCHAR(100),
    @DaysOld INT = 30
AS
BEGIN
    SET NOCOUNT ON;
    
    BEGIN TRY
        BEGIN TRANSACTION;
        
        DECLARE @SQL NVARCHAR(MAX);
        DECLARE @RecordIdColumn NVARCHAR(100);
        
        -- Determine record ID column based on table
        SET @RecordIdColumn = CASE @TableName
            WHEN 'Customers' THEN 'CustomerId'
            WHEN 'Products' THEN 'ProductId'
            WHEN 'Orders' THEN 'OrderId'
            WHEN 'OrderItems' THEN 'OrderItemId'
            WHEN 'Posts' THEN 'PostId'
            WHEN 'Comments' THEN 'CommentId'
            ELSE 'Id'
        END;
        
        -- Build dynamic SQL to move records
        SET @SQL = N'
        INSERT INTO audit.DeletionLedger (TableName, RecordId, DeletedAt, OriginalData)
        SELECT 
            @TableName,
            ' + @RecordIdColumn + ',
            SoftDeletedAt,
            (SELECT * FROM ' + QUOTENAME(@TableName) + ' WHERE ' + @RecordIdColumn + ' = t.' + @RecordIdColumn + ' FOR JSON AUTO)
        FROM ' + QUOTENAME(@TableName) + ' t
        WHERE SoftDeletedAt IS NOT NULL
        AND SoftDeletedAt < DATEADD(DAY, -@DaysOld, GETUTCDATE())
        AND NOT EXISTS (
            SELECT 1 FROM audit.DeletionLedger 
            WHERE TableName = @TableName 
            AND RecordId = t.' + @RecordIdColumn + '
        )';
        
        EXEC sp_executesql @SQL, 
            N'@TableName NVARCHAR(100), @DaysOld INT',
            @TableName = @TableName,
            @DaysOld = @DaysOld;
        
        COMMIT TRANSACTION;
        
        SELECT 'Soft deleted records moved to ledger' AS Result;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;
        
        DECLARE @ErrorMessage NVARCHAR(MAX) = ERROR_MESSAGE();
        THROW 50000, @ErrorMessage, 1;
    END CATCH
END;
GO

-- =============================================
-- MERGE CUSTOMERS FROM STAGING
-- =============================================
IF EXISTS (SELECT * FROM sys.procedures WHERE name = 'usp_MergeCustomersFromStaging' AND schema_id = SCHEMA_ID('dbo'))
    DROP PROCEDURE dbo.usp_MergeCustomersFromStaging;
GO

CREATE PROCEDURE dbo.usp_MergeCustomersFromStaging
    @SourceSystem NVARCHAR(50),
    @SnapshotBatchId UNIQUEIDENTIFIER
AS
BEGIN
    SET NOCOUNT ON;
    
    BEGIN TRY
        BEGIN TRANSACTION;
        
        -- This is a simplified version - actual implementation would parse JSON
        -- and perform MERGE operations based on SourceSystem + SourceRecordId
        
        -- Example structure (would need JSON parsing logic):
        -- MERGE dbo.Customers AS target
        -- USING (SELECT parsed columns FROM staging table WHERE SnapshotBatchId = @SnapshotBatchId) AS source
        -- ON target.SourceSystem = @SourceSystem AND target.SourceRecordId = source.SourceRecordId
        -- WHEN MATCHED THEN UPDATE...
        -- WHEN NOT MATCHED THEN INSERT...
        
        COMMIT TRANSACTION;
        
        SELECT 'Customers merged from staging' AS Result;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;
        
        DECLARE @ErrorMessage NVARCHAR(MAX) = ERROR_MESSAGE();
        THROW 50000, @ErrorMessage, 1;
    END CATCH
END;
GO

-- =============================================
-- MERGE ORDERS FROM STAGING
-- =============================================
IF EXISTS (SELECT * FROM sys.procedures WHERE name = 'usp_MergeOrdersFromStaging' AND schema_id = SCHEMA_ID('dbo'))
    DROP PROCEDURE dbo.usp_MergeOrdersFromStaging;
GO

CREATE PROCEDURE dbo.usp_MergeOrdersFromStaging
    @SourceSystem NVARCHAR(50),
    @SnapshotBatchId UNIQUEIDENTIFIER
AS
BEGIN
    SET NOCOUNT ON;
    
    BEGIN TRY
        BEGIN TRANSACTION;
        
        -- Similar structure to customer merge
        -- Would parse JSON and perform MERGE operations
        
        COMMIT TRANSACTION;
        
        SELECT 'Orders merged from staging' AS Result;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;
        
        DECLARE @ErrorMessage NVARCHAR(MAX) = ERROR_MESSAGE();
        THROW 50000, @ErrorMessage, 1;
    END CATCH
END;
GO

-- =============================================
-- GENERATE DAILY METRICS
-- =============================================
IF EXISTS (SELECT * FROM sys.procedures WHERE name = 'usp_GenerateDailyMetrics' AND schema_id = SCHEMA_ID('dbo'))
    DROP PROCEDURE dbo.usp_GenerateDailyMetrics;
GO

CREATE PROCEDURE dbo.usp_GenerateDailyMetrics
    @Date DATE = NULL
AS
BEGIN
    SET NOCOUNT ON;
    
    IF @Date IS NULL
        SET @Date = CAST(GETUTCDATE() AS DATE);
    
    SELECT 
        @Date AS MetricDate,
        (SELECT COUNT(*) FROM dbo.Customers WHERE IsActive = 1 AND SoftDeletedAt IS NULL) AS TotalCustomers,
        (SELECT COUNT(*) FROM dbo.Products WHERE IsActive = 1 AND SoftDeletedAt IS NULL) AS TotalProducts,
        (SELECT COUNT(*) FROM dbo.Orders WHERE IsActive = 1 AND SoftDeletedAt IS NULL) AS TotalOrders,
        (SELECT COUNT(*) FROM dbo.Orders WHERE CAST(OrderDate AS DATE) = @Date) AS OrdersToday,
        (SELECT SUM(TotalAmount) FROM dbo.Orders WHERE CAST(OrderDate AS DATE) = @Date) AS RevenueToday,
        (SELECT COUNT(*) FROM audit.DataQualityIssues WHERE ResolvedAt IS NULL) AS OpenQualityIssues,
        (SELECT COUNT(*) FROM audit.IngestRuns WHERE CAST(RunStartTime AS DATE) = @Date) AS IngestionRunsToday;
END;
GO

PRINT 'Stored procedures created successfully';
GO


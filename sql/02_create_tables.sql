-- SQLForge LiveOps - Table Creation Script
-- Creates all staging, curated, and audit tables

USE SQLForgeLiveOps;
GO

-- =============================================
-- STAGING TABLES
-- =============================================

-- DummyJSON Tables
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'DummyUsers' AND schema_id = SCHEMA_ID('staging'))
BEGIN
    CREATE TABLE staging.DummyUsers (
        Id INT PRIMARY KEY IDENTITY(1,1),
        RawJson NVARCHAR(MAX) NOT NULL,
        FetchedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        SnapshotBatchId UNIQUEIDENTIFIER NOT NULL DEFAULT NEWID(),
        SourceRecordId NVARCHAR(100) NOT NULL,
        INDEX IX_DummyUsers_FetchedAt (FetchedAt),
        INDEX IX_DummyUsers_SnapshotBatchId (SnapshotBatchId)
    );
END
GO

IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'DummyProducts' AND schema_id = SCHEMA_ID('staging'))
BEGIN
    CREATE TABLE staging.DummyProducts (
        Id INT PRIMARY KEY IDENTITY(1,1),
        RawJson NVARCHAR(MAX) NOT NULL,
        FetchedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        SnapshotBatchId UNIQUEIDENTIFIER NOT NULL DEFAULT NEWID(),
        SourceRecordId NVARCHAR(100) NOT NULL,
        INDEX IX_DummyProducts_FetchedAt (FetchedAt),
        INDEX IX_DummyProducts_SnapshotBatchId (SnapshotBatchId)
    );
END
GO

IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'DummyCarts' AND schema_id = SCHEMA_ID('staging'))
BEGIN
    CREATE TABLE staging.DummyCarts (
        Id INT PRIMARY KEY IDENTITY(1,1),
        RawJson NVARCHAR(MAX) NOT NULL,
        FetchedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        SnapshotBatchId UNIQUEIDENTIFIER NOT NULL DEFAULT NEWID(),
        SourceRecordId NVARCHAR(100) NOT NULL,
        INDEX IX_DummyCarts_FetchedAt (FetchedAt),
        INDEX IX_DummyCarts_SnapshotBatchId (SnapshotBatchId)
    );
END
GO

-- Fake Store API Tables
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'FakeUsers' AND schema_id = SCHEMA_ID('staging'))
BEGIN
    CREATE TABLE staging.FakeUsers (
        Id INT PRIMARY KEY IDENTITY(1,1),
        RawJson NVARCHAR(MAX) NOT NULL,
        FetchedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        SnapshotBatchId UNIQUEIDENTIFIER NOT NULL DEFAULT NEWID(),
        SourceRecordId NVARCHAR(100) NOT NULL,
        INDEX IX_FakeUsers_FetchedAt (FetchedAt),
        INDEX IX_FakeUsers_SnapshotBatchId (SnapshotBatchId)
    );
END
GO

IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'FakeProducts' AND schema_id = SCHEMA_ID('staging'))
BEGIN
    CREATE TABLE staging.FakeProducts (
        Id INT PRIMARY KEY IDENTITY(1,1),
        RawJson NVARCHAR(MAX) NOT NULL,
        FetchedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        SnapshotBatchId UNIQUEIDENTIFIER NOT NULL DEFAULT NEWID(),
        SourceRecordId NVARCHAR(100) NOT NULL,
        INDEX IX_FakeProducts_FetchedAt (FetchedAt),
        INDEX IX_FakeProducts_SnapshotBatchId (SnapshotBatchId)
    );
END
GO

IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'FakeOrders' AND schema_id = SCHEMA_ID('staging'))
BEGIN
    CREATE TABLE staging.FakeOrders (
        Id INT PRIMARY KEY IDENTITY(1,1),
        RawJson NVARCHAR(MAX) NOT NULL,
        FetchedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        SnapshotBatchId UNIQUEIDENTIFIER NOT NULL DEFAULT NEWID(),
        SourceRecordId NVARCHAR(100) NOT NULL,
        INDEX IX_FakeOrders_FetchedAt (FetchedAt),
        INDEX IX_FakeOrders_SnapshotBatchId (SnapshotBatchId)
    );
END
GO

-- Random User API
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'RandomUsers' AND schema_id = SCHEMA_ID('staging'))
BEGIN
    CREATE TABLE staging.RandomUsers (
        Id INT PRIMARY KEY IDENTITY(1,1),
        RawJson NVARCHAR(MAX) NOT NULL,
        FetchedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        SnapshotBatchId UNIQUEIDENTIFIER NOT NULL DEFAULT NEWID(),
        SourceRecordId NVARCHAR(100) NOT NULL,
        INDEX IX_RandomUsers_FetchedAt (FetchedAt),
        INDEX IX_RandomUsers_SnapshotBatchId (SnapshotBatchId)
    );
END
GO

-- JSONPlaceholder Tables
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'JPH_Users' AND schema_id = SCHEMA_ID('staging'))
BEGIN
    CREATE TABLE staging.JPH_Users (
        Id INT PRIMARY KEY IDENTITY(1,1),
        RawJson NVARCHAR(MAX) NOT NULL,
        FetchedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        SnapshotBatchId UNIQUEIDENTIFIER NOT NULL DEFAULT NEWID(),
        SourceRecordId NVARCHAR(100) NOT NULL,
        INDEX IX_JPH_Users_FetchedAt (FetchedAt),
        INDEX IX_JPH_Users_SnapshotBatchId (SnapshotBatchId)
    );
END
GO

IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'JPH_Posts' AND schema_id = SCHEMA_ID('staging'))
BEGIN
    CREATE TABLE staging.JPH_Posts (
        Id INT PRIMARY KEY IDENTITY(1,1),
        RawJson NVARCHAR(MAX) NOT NULL,
        FetchedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        SnapshotBatchId UNIQUEIDENTIFIER NOT NULL DEFAULT NEWID(),
        SourceRecordId NVARCHAR(100) NOT NULL,
        INDEX IX_JPH_Posts_FetchedAt (FetchedAt),
        INDEX IX_JPH_Posts_SnapshotBatchId (SnapshotBatchId)
    );
END
GO

IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'JPH_Comments' AND schema_id = SCHEMA_ID('staging'))
BEGIN
    CREATE TABLE staging.JPH_Comments (
        Id INT PRIMARY KEY IDENTITY(1,1),
        RawJson NVARCHAR(MAX) NOT NULL,
        FetchedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        SnapshotBatchId UNIQUEIDENTIFIER NOT NULL DEFAULT NEWID(),
        SourceRecordId NVARCHAR(100) NOT NULL,
        INDEX IX_JPH_Comments_FetchedAt (FetchedAt),
        INDEX IX_JPH_Comments_SnapshotBatchId (SnapshotBatchId)
    );
END
GO

-- ReqRes API
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'ReqRes_Users' AND schema_id = SCHEMA_ID('staging'))
BEGIN
    CREATE TABLE staging.ReqRes_Users (
        Id INT PRIMARY KEY IDENTITY(1,1),
        RawJson NVARCHAR(MAX) NOT NULL,
        FetchedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        SnapshotBatchId UNIQUEIDENTIFIER NOT NULL DEFAULT NEWID(),
        SourceRecordId NVARCHAR(100) NOT NULL,
        INDEX IX_ReqRes_Users_FetchedAt (FetchedAt),
        INDEX IX_ReqRes_Users_SnapshotBatchId (SnapshotBatchId)
    );
END
GO

-- FakerAPI
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'Faker_Persons' AND schema_id = SCHEMA_ID('staging'))
BEGIN
    CREATE TABLE staging.Faker_Persons (
        Id INT PRIMARY KEY IDENTITY(1,1),
        RawJson NVARCHAR(MAX) NOT NULL,
        FetchedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        SnapshotBatchId UNIQUEIDENTIFIER NOT NULL DEFAULT NEWID(),
        SourceRecordId NVARCHAR(100) NOT NULL,
        INDEX IX_Faker_Persons_FetchedAt (FetchedAt),
        INDEX IX_Faker_Persons_SnapshotBatchId (SnapshotBatchId)
    );
END
GO

-- =============================================
-- CURATED TABLES (DBO)
-- =============================================

-- Customers
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'Customers' AND schema_id = SCHEMA_ID('dbo'))
BEGIN
    CREATE TABLE dbo.Customers (
        CustomerId INT PRIMARY KEY IDENTITY(1,1),
        Email NVARCHAR(255) NOT NULL,
        FirstName NVARCHAR(100) NULL,
        LastName NVARCHAR(100) NULL,
        Phone NVARCHAR(50) NULL,
        DateOfBirth DATE NULL,
        Gender NVARCHAR(20) NULL,
        Username NVARCHAR(100) NULL,
        Website NVARCHAR(255) NULL,
        CompanyName NVARCHAR(255) NULL,
        JobTitle NVARCHAR(100) NULL,
        ImageUrl NVARCHAR(500) NULL,
        CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        UpdatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        SourceSystem NVARCHAR(50) NOT NULL,
        SourceRecordId NVARCHAR(100) NOT NULL,
        IsActive BIT NOT NULL DEFAULT 1,
        SoftDeletedAt DATETIME2 NULL,
        CONSTRAINT UQ_Customers_Email UNIQUE (Email),
        INDEX IX_Customers_Source (SourceSystem, SourceRecordId),
        INDEX IX_Customers_Active (IsActive, SoftDeletedAt)
    );
END
GO

-- Addresses
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'Addresses' AND schema_id = SCHEMA_ID('dbo'))
BEGIN
    CREATE TABLE dbo.Addresses (
        AddressId INT PRIMARY KEY IDENTITY(1,1),
        CustomerId INT NULL FOREIGN KEY REFERENCES dbo.Customers(CustomerId),
        AddressType NVARCHAR(20) NULL,
        Street NVARCHAR(255) NULL,
        City NVARCHAR(100) NULL,
        State NVARCHAR(100) NULL,
        PostalCode NVARCHAR(20) NULL,
        Country NVARCHAR(100) NULL,
        Latitude DECIMAL(10,8) NULL,
        Longitude DECIMAL(11,8) NULL,
        CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        UpdatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        SourceSystem NVARCHAR(50) NOT NULL,
        SourceRecordId NVARCHAR(100) NOT NULL,
        IsActive BIT NOT NULL DEFAULT 1,
        SoftDeletedAt DATETIME2 NULL,
        INDEX IX_Addresses_CustomerId (CustomerId)
    );
END
GO

-- Products
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'Products' AND schema_id = SCHEMA_ID('dbo'))
BEGIN
    CREATE TABLE dbo.Products (
        ProductId INT PRIMARY KEY IDENTITY(1,1),
        Title NVARCHAR(500) NOT NULL,
        Description NVARCHAR(MAX) NULL,
        Price DECIMAL(18,2) NOT NULL,
        Category NVARCHAR(100) NULL,
        Brand NVARCHAR(100) NULL,
        ImageUrl NVARCHAR(500) NULL,
        Rating DECIMAL(3,2) NULL,
        Stock INT NULL,
        SKU NVARCHAR(100) NULL,
        CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        UpdatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        SourceSystem NVARCHAR(50) NOT NULL,
        SourceRecordId NVARCHAR(100) NOT NULL,
        IsActive BIT NOT NULL DEFAULT 1,
        SoftDeletedAt DATETIME2 NULL,
        INDEX IX_Products_Category (Category),
        INDEX IX_Products_Price (Price),
        INDEX IX_Products_Source (SourceSystem, SourceRecordId)
    );
END
GO

-- Orders
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'Orders' AND schema_id = SCHEMA_ID('dbo'))
BEGIN
    CREATE TABLE dbo.Orders (
        OrderId INT PRIMARY KEY IDENTITY(1,1),
        CustomerId INT NULL FOREIGN KEY REFERENCES dbo.Customers(CustomerId),
        OrderDate DATETIME2 NOT NULL,
        TotalAmount DECIMAL(18,2) NOT NULL,
        Status NVARCHAR(50) NULL,
        ShippingAddressId INT NULL FOREIGN KEY REFERENCES dbo.Addresses(AddressId),
        CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        UpdatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        SourceSystem NVARCHAR(50) NOT NULL,
        SourceRecordId NVARCHAR(100) NOT NULL,
        IsActive BIT NOT NULL DEFAULT 1,
        SoftDeletedAt DATETIME2 NULL,
        INDEX IX_Orders_CustomerId (CustomerId),
        INDEX IX_Orders_OrderDate (OrderDate),
        INDEX IX_Orders_Status (Status)
    );
END
GO

-- OrderItems
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'OrderItems' AND schema_id = SCHEMA_ID('dbo'))
BEGIN
    CREATE TABLE dbo.OrderItems (
        OrderItemId INT PRIMARY KEY IDENTITY(1,1),
        OrderId INT NOT NULL FOREIGN KEY REFERENCES dbo.Orders(OrderId),
        ProductId INT NOT NULL FOREIGN KEY REFERENCES dbo.Products(ProductId),
        Quantity INT NOT NULL,
        UnitPrice DECIMAL(18,2) NOT NULL,
        Discount DECIMAL(5,2) NOT NULL DEFAULT 0,
        CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        UpdatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        SourceSystem NVARCHAR(50) NOT NULL,
        SourceRecordId NVARCHAR(100) NOT NULL,
        IsActive BIT NOT NULL DEFAULT 1,
        SoftDeletedAt DATETIME2 NULL,
        INDEX IX_OrderItems_OrderId (OrderId),
        INDEX IX_OrderItems_ProductId (ProductId)
    );
END
GO

-- Posts
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'Posts' AND schema_id = SCHEMA_ID('dbo'))
BEGIN
    CREATE TABLE dbo.Posts (
        PostId INT PRIMARY KEY IDENTITY(1,1),
        CustomerId INT NULL FOREIGN KEY REFERENCES dbo.Customers(CustomerId),
        Title NVARCHAR(500) NOT NULL,
        Body NVARCHAR(MAX) NOT NULL,
        CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        UpdatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        SourceSystem NVARCHAR(50) NOT NULL,
        SourceRecordId NVARCHAR(100) NOT NULL,
        IsActive BIT NOT NULL DEFAULT 1,
        SoftDeletedAt DATETIME2 NULL,
        INDEX IX_Posts_CustomerId (CustomerId)
    );
END
GO

-- Comments
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'Comments' AND schema_id = SCHEMA_ID('dbo'))
BEGIN
    CREATE TABLE dbo.Comments (
        CommentId INT PRIMARY KEY IDENTITY(1,1),
        PostId INT NOT NULL FOREIGN KEY REFERENCES dbo.Posts(PostId),
        CustomerId INT NULL FOREIGN KEY REFERENCES dbo.Customers(CustomerId),
        Name NVARCHAR(255) NULL,
        Email NVARCHAR(255) NULL,
        Body NVARCHAR(MAX) NOT NULL,
        CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        UpdatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        SourceSystem NVARCHAR(50) NOT NULL,
        SourceRecordId NVARCHAR(100) NOT NULL,
        IsActive BIT NOT NULL DEFAULT 1,
        SoftDeletedAt DATETIME2 NULL,
        INDEX IX_Comments_PostId (PostId),
        INDEX IX_Comments_CustomerId (CustomerId)
    );
END
GO

-- =============================================
-- AUDIT TABLES
-- =============================================

-- IngestRuns
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'IngestRuns' AND schema_id = SCHEMA_ID('audit'))
BEGIN
    CREATE TABLE audit.IngestRuns (
        RunId UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
        RunStartTime DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        RunEndTime DATETIME2 NULL,
        Status NVARCHAR(20) NOT NULL,
        TotalEndpoints INT NOT NULL DEFAULT 0,
        SuccessfulEndpoints INT NOT NULL DEFAULT 0,
        FailedEndpoints INT NOT NULL DEFAULT 0,
        TotalRowsFetched BIGINT NOT NULL DEFAULT 0,
        TotalRowsInserted BIGINT NOT NULL DEFAULT 0,
        ErrorMessage NVARCHAR(MAX) NULL,
        CreatedBy NVARCHAR(100) NULL DEFAULT 'system',
        INDEX IX_IngestRuns_StartTime (RunStartTime DESC)
    );
END
GO

-- IngestRunDetails
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'IngestRunDetails' AND schema_id = SCHEMA_ID('audit'))
BEGIN
    CREATE TABLE audit.IngestRunDetails (
        DetailId INT PRIMARY KEY IDENTITY(1,1),
        RunId UNIQUEIDENTIFIER NOT NULL FOREIGN KEY REFERENCES audit.IngestRuns(RunId),
        SourceSystem NVARCHAR(50) NOT NULL,
        Endpoint NVARCHAR(500) NOT NULL,
        Status NVARCHAR(20) NOT NULL,
        RowsFetched INT NOT NULL DEFAULT 0,
        RowsInserted INT NOT NULL DEFAULT 0,
        RowsUpdated INT NOT NULL DEFAULT 0,
        RowsRejected INT NOT NULL DEFAULT 0,
        StartTime DATETIME2 NOT NULL,
        EndTime DATETIME2 NULL,
        ErrorMessage NVARCHAR(MAX) NULL,
        DurationSeconds INT NULL,
        INDEX IX_IngestRunDetails_RunId (RunId),
        INDEX IX_IngestRunDetails_Source (SourceSystem)
    );
END
GO

-- RawEvents
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'RawEvents' AND schema_id = SCHEMA_ID('audit'))
BEGIN
    CREATE TABLE audit.RawEvents (
        EventId BIGINT PRIMARY KEY IDENTITY(1,1),
        RunId UNIQUEIDENTIFIER NULL FOREIGN KEY REFERENCES audit.IngestRuns(RunId),
        SourceSystem NVARCHAR(50) NOT NULL,
        Endpoint NVARCHAR(500) NOT NULL,
        ResponseJson NVARCHAR(MAX) NOT NULL,
        FetchedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        StatusCode INT NULL,
        ResponseSizeBytes INT NULL,
        INDEX IX_RawEvents_RunId (RunId),
        INDEX IX_RawEvents_FetchedAt (FetchedAt)
    );
END
GO

-- DataQualityIssues
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'DataQualityIssues' AND schema_id = SCHEMA_ID('audit'))
BEGIN
    CREATE TABLE audit.DataQualityIssues (
        IssueId INT PRIMARY KEY IDENTITY(1,1),
        IssueType NVARCHAR(50) NOT NULL,
        Severity NVARCHAR(20) NOT NULL,
        TableName NVARCHAR(100) NOT NULL,
        RecordId NVARCHAR(100) NULL,
        ColumnName NVARCHAR(100) NULL,
        IssueDescription NVARCHAR(MAX) NOT NULL,
        DetectedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        ResolvedAt DATETIME2 NULL,
        ResolutionNotes NVARCHAR(MAX) NULL,
        INDEX IX_DataQualityIssues_Type (IssueType),
        INDEX IX_DataQualityIssues_Detected (DetectedAt DESC),
        INDEX IX_DataQualityIssues_Resolved (ResolvedAt)
    );
END
GO

-- DeletionLedger
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'DeletionLedger' AND schema_id = SCHEMA_ID('audit'))
BEGIN
    CREATE TABLE audit.DeletionLedger (
        LedgerId INT PRIMARY KEY IDENTITY(1,1),
        TableName NVARCHAR(100) NOT NULL,
        RecordId INT NOT NULL,
        DeletedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        DeletedBy NVARCHAR(100) NULL,
        Reason NVARCHAR(500) NULL,
        OriginalData NVARCHAR(MAX) NULL,
        INDEX IX_DeletionLedger_Table (TableName, RecordId),
        INDEX IX_DeletionLedger_DeletedAt (DeletedAt DESC)
    );
END
GO

-- SourceWatermarks
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'SourceWatermarks' AND schema_id = SCHEMA_ID('audit'))
BEGIN
    CREATE TABLE audit.SourceWatermarks (
        WatermarkId INT PRIMARY KEY IDENTITY(1,1),
        SourceSystem NVARCHAR(50) NOT NULL,
        Endpoint NVARCHAR(500) NOT NULL,
        LastPage INT NULL,
        LastSkip INT NULL,
        LastCursor NVARCHAR(100) NULL,
        LastFetchedAt DATETIME2 NULL,
        TotalFetched BIGINT NOT NULL DEFAULT 0,
        CONSTRAINT UQ_SourceWatermarks_SourceEndpoint UNIQUE (SourceSystem, Endpoint)
    );
END
GO

-- Errors
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'Errors' AND schema_id = SCHEMA_ID('audit'))
BEGIN
    CREATE TABLE audit.Errors (
        ErrorId INT PRIMARY KEY IDENTITY(1,1),
        ErrorType NVARCHAR(50) NOT NULL,
        ErrorMessage NVARCHAR(MAX) NOT NULL,
        StackTrace NVARCHAR(MAX) NULL,
        RequestContext NVARCHAR(MAX) NULL,
        OccurredAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
        Resolved BIT NOT NULL DEFAULT 0,
        INDEX IX_Errors_OccurredAt (OccurredAt DESC),
        INDEX IX_Errors_Resolved (Resolved)
    );
END
GO

-- =============================================
-- DIMENSION TABLES
-- =============================================

-- DimDate
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'DimDate' AND schema_id = SCHEMA_ID('dbo'))
BEGIN
    CREATE TABLE dbo.DimDate (
        DateKey INT PRIMARY KEY,
        Date DATE NOT NULL UNIQUE,
        Year INT NOT NULL,
        Quarter INT NOT NULL,
        Month INT NOT NULL,
        MonthName NVARCHAR(20) NOT NULL,
        Week INT NOT NULL,
        DayOfYear INT NOT NULL,
        DayOfMonth INT NOT NULL,
        DayOfWeek INT NOT NULL,
        DayName NVARCHAR(20) NOT NULL,
        IsWeekend BIT NOT NULL,
        IsHoliday BIT NOT NULL DEFAULT 0
    );
END
GO

-- DimSource
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'DimSource' AND schema_id = SCHEMA_ID('dbo'))
BEGIN
    CREATE TABLE dbo.DimSource (
        SourceId INT PRIMARY KEY IDENTITY(1,1),
        SourceSystem NVARCHAR(50) NOT NULL UNIQUE,
        DisplayName NVARCHAR(100) NOT NULL,
        BaseUrl NVARCHAR(500) NULL,
        IsActive BIT NOT NULL DEFAULT 1,
        Description NVARCHAR(MAX) NULL,
        CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE()
    );
END
GO

PRINT 'All tables created successfully';
GO


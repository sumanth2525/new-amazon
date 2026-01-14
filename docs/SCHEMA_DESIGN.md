# SQLForge LiveOps - Database Schema Design

## Overview
This document describes the complete database schema for SQLForge LiveOps, a SQL practice platform that ingests data from multiple free APIs and stores it in Microsoft SQL Server.

## Schema Architecture

### Three-Layer Architecture
1. **staging** - Raw data from APIs (one table per source/endpoint)
2. **dbo** - Curated, normalized business tables
3. **audit** - Operational metadata, logs, and quality tracking

---

## STAGING SCHEMA

### Purpose
Store raw API responses with minimal transformation. Enables reprocessing and debugging.

### Tables

#### staging.DummyUsers
- Raw data from https://dummyjson.com/users
- Columns: RawJson (NVARCHAR(MAX)), FetchedAt (DATETIME2), SnapshotBatchId (UNIQUEIDENTIFIER), SourceRecordId (NVARCHAR(100))

#### staging.DummyProducts
- Raw data from https://dummyjson.com/products
- Columns: RawJson (NVARCHAR(MAX)), FetchedAt (DATETIME2), SnapshotBatchId (UNIQUEIDENTIFIER), SourceRecordId (NVARCHAR(100))

#### staging.DummyCarts
- Raw data from https://dummyjson.com/carts
- Columns: RawJson (NVARCHAR(MAX)), FetchedAt (DATETIME2), SnapshotBatchId (UNIQUEIDENTIFIER), SourceRecordId (NVARCHAR(100))

#### staging.FakeUsers
- Raw data from https://fakestoreapi.com/users
- Columns: RawJson (NVARCHAR(MAX)), FetchedAt (DATETIME2), SnapshotBatchId (UNIQUEIDENTIFIER), SourceRecordId (NVARCHAR(100))

#### staging.FakeProducts
- Raw data from https://fakestoreapi.com/products
- Columns: RawJson (NVARCHAR(MAX)), FetchedAt (DATETIME2), SnapshotBatchId (UNIQUEIDENTIFIER), SourceRecordId (NVARCHAR(100))

#### staging.FakeOrders
- Raw data from https://fakestoreapi.com/orders
- Columns: RawJson (NVARCHAR(MAX)), FetchedAt (DATETIME2), SnapshotBatchId (UNIQUEIDENTIFIER), SourceRecordId (NVARCHAR(100))

#### staging.RandomUsers
- Raw data from https://randomuser.me/api/
- Columns: RawJson (NVARCHAR(MAX)), FetchedAt (DATETIME2), SnapshotBatchId (UNIQUEIDENTIFIER), SourceRecordId (NVARCHAR(100))

#### staging.JPH_Users
- Raw data from https://jsonplaceholder.typicode.com/users
- Columns: RawJson (NVARCHAR(MAX)), FetchedAt (DATETIME2), SnapshotBatchId (UNIQUEIDENTIFIER), SourceRecordId (NVARCHAR(100))

#### staging.JPH_Posts
- Raw data from https://jsonplaceholder.typicode.com/posts
- Columns: RawJson (NVARCHAR(MAX)), FetchedAt (DATETIME2), SnapshotBatchId (UNIQUEIDENTIFIER), SourceRecordId (NVARCHAR(100))

#### staging.JPH_Comments
- Raw data from https://jsonplaceholder.typicode.com/comments
- Columns: RawJson (NVARCHAR(MAX)), FetchedAt (DATETIME2), SnapshotBatchId (UNIQUEIDENTIFIER), SourceRecordId (NVARCHAR(100))

#### staging.ReqRes_Users
- Raw data from https://reqres.in/api/users
- Columns: RawJson (NVARCHAR(MAX)), FetchedAt (DATETIME2), SnapshotBatchId (UNIQUEIDENTIFIER), SourceRecordId (NVARCHAR(100))

#### staging.Faker_Persons
- Raw data from https://fakerapi.it/api/v1/persons
- Columns: RawJson (NVARCHAR(MAX)), FetchedAt (DATETIME2), SnapshotBatchId (UNIQUEIDENTIFIER), SourceRecordId (NVARCHAR(100))

---

## DBO SCHEMA (Curated Business Tables)

### Purpose
Normalized, production-ready tables for SQL practice. All tables include audit columns.

### Standard Audit Columns (All Curated Tables)
- CreatedAt (DATETIME2) NOT NULL DEFAULT GETUTCDATE()
- UpdatedAt (DATETIME2) NOT NULL DEFAULT GETUTCDATE()
- SourceSystem (NVARCHAR(50)) NOT NULL
- SourceRecordId (NVARCHAR(100)) NOT NULL
- IsActive (BIT) NOT NULL DEFAULT 1
- SoftDeletedAt (DATETIME2) NULL

### Core Tables

#### dbo.Customers
- CustomerId (INT) PRIMARY KEY IDENTITY(1,1)
- Email (NVARCHAR(255)) UNIQUE NOT NULL
- FirstName (NVARCHAR(100))
- LastName (NVARCHAR(100))
- Phone (NVARCHAR(50))
- DateOfBirth (DATE) NULL
- Gender (NVARCHAR(20)) NULL
- Username (NVARCHAR(100)) NULL
- Website (NVARCHAR(255)) NULL
- CompanyName (NVARCHAR(255)) NULL
- JobTitle (NVARCHAR(100)) NULL
- ImageUrl (NVARCHAR(500)) NULL
- + Standard Audit Columns

#### dbo.Addresses
- AddressId (INT) PRIMARY KEY IDENTITY(1,1)
- CustomerId (INT) FOREIGN KEY REFERENCES dbo.Customers(CustomerId)
- AddressType (NVARCHAR(20)) -- 'billing', 'shipping', 'home', 'work'
- Street (NVARCHAR(255))
- City (NVARCHAR(100))
- State (NVARCHAR(100))
- PostalCode (NVARCHAR(20))
- Country (NVARCHAR(100))
- Latitude (DECIMAL(10,8)) NULL
- Longitude (DECIMAL(11,8)) NULL
- + Standard Audit Columns

#### dbo.Products
- ProductId (INT) PRIMARY KEY IDENTITY(1,1)
- Title (NVARCHAR(500)) NOT NULL
- Description (NVARCHAR(MAX)) NULL
- Price (DECIMAL(18,2)) NOT NULL
- Category (NVARCHAR(100)) NULL
- Brand (NVARCHAR(100)) NULL
- ImageUrl (NVARCHAR(500)) NULL
- Rating (DECIMAL(3,2)) NULL
- Stock (INT) NULL
- SKU (NVARCHAR(100)) NULL
- + Standard Audit Columns

#### dbo.Orders
- OrderId (INT) PRIMARY KEY IDENTITY(1,1)
- CustomerId (INT) FOREIGN KEY REFERENCES dbo.Customers(CustomerId) NULL
- OrderDate (DATETIME2) NOT NULL
- TotalAmount (DECIMAL(18,2)) NOT NULL
- Status (NVARCHAR(50)) -- 'pending', 'completed', 'cancelled', etc.
- ShippingAddressId (INT) FOREIGN KEY REFERENCES dbo.Addresses(AddressId) NULL
- + Standard Audit Columns

#### dbo.OrderItems
- OrderItemId (INT) PRIMARY KEY IDENTITY(1,1)
- OrderId (INT) FOREIGN KEY REFERENCES dbo.Orders(OrderId) NOT NULL
- ProductId (INT) FOREIGN KEY REFERENCES dbo.Products(ProductId) NOT NULL
- Quantity (INT) NOT NULL
- UnitPrice (DECIMAL(18,2)) NOT NULL
- Discount (DECIMAL(5,2)) DEFAULT 0
- + Standard Audit Columns

#### dbo.Posts
- PostId (INT) PRIMARY KEY IDENTITY(1,1)
- CustomerId (INT) FOREIGN KEY REFERENCES dbo.Customers(CustomerId) NULL
- Title (NVARCHAR(500)) NOT NULL
- Body (NVARCHAR(MAX)) NOT NULL
- + Standard Audit Columns

#### dbo.Comments
- CommentId (INT) PRIMARY KEY IDENTITY(1,1)
- PostId (INT) FOREIGN KEY REFERENCES dbo.Posts(PostId) NOT NULL
- CustomerId (INT) FOREIGN KEY REFERENCES dbo.Customers(CustomerId) NULL
- Name (NVARCHAR(255)) NULL
- Email (NVARCHAR(255)) NULL
- Body (NVARCHAR(MAX)) NOT NULL
- + Standard Audit Columns

---

## AUDIT SCHEMA

### Purpose
Track all operational activities, data quality, and enable observability.

### Tables

#### audit.IngestRuns
- RunId (UNIQUEIDENTIFIER) PRIMARY KEY DEFAULT NEWID()
- RunStartTime (DATETIME2) NOT NULL DEFAULT GETUTCDATE()
- RunEndTime (DATETIME2) NULL
- Status (NVARCHAR(20)) NOT NULL -- 'running', 'completed', 'failed', 'partial'
- TotalEndpoints (INT) DEFAULT 0
- SuccessfulEndpoints (INT) DEFAULT 0
- FailedEndpoints (INT) DEFAULT 0
- TotalRowsFetched (BIGINT) DEFAULT 0
- TotalRowsInserted (BIGINT) DEFAULT 0
- ErrorMessage (NVARCHAR(MAX)) NULL
- CreatedBy (NVARCHAR(100)) DEFAULT 'system'

#### audit.IngestRunDetails
- DetailId (INT) PRIMARY KEY IDENTITY(1,1)
- RunId (UNIQUEIDENTIFIER) FOREIGN KEY REFERENCES audit.IngestRuns(RunId) NOT NULL
- SourceSystem (NVARCHAR(50)) NOT NULL
- Endpoint (NVARCHAR(500)) NOT NULL
- Status (NVARCHAR(20)) NOT NULL
- RowsFetched (INT) DEFAULT 0
- RowsInserted (INT) DEFAULT 0
- RowsUpdated (INT) DEFAULT 0
- RowsRejected (INT) DEFAULT 0
- StartTime (DATETIME2) NOT NULL
- EndTime (DATETIME2) NULL
- ErrorMessage (NVARCHAR(MAX)) NULL
- DurationSeconds (INT) NULL

#### audit.RawEvents
- EventId (BIGINT) PRIMARY KEY IDENTITY(1,1)
- RunId (UNIQUEIDENTIFIER) FOREIGN KEY REFERENCES audit.IngestRuns(RunId) NULL
- SourceSystem (NVARCHAR(50)) NOT NULL
- Endpoint (NVARCHAR(500)) NOT NULL
- ResponseJson (NVARCHAR(MAX)) NOT NULL
- FetchedAt (DATETIME2) NOT NULL DEFAULT GETUTCDATE()
- StatusCode (INT) NULL
- ResponseSizeBytes (INT) NULL

#### audit.DataQualityIssues
- IssueId (INT) PRIMARY KEY IDENTITY(1,1)
- IssueType (NVARCHAR(50)) NOT NULL -- 'missing_email', 'missing_name', 'duplicate_email', 'invalid_phone', 'orphan_order', etc.
- Severity (NVARCHAR(20)) NOT NULL -- 'error', 'warning', 'info'
- TableName (NVARCHAR(100)) NOT NULL
- RecordId (NVARCHAR(100)) NULL
- ColumnName (NVARCHAR(100)) NULL
- IssueDescription (NVARCHAR(MAX) NOT NULL
- DetectedAt (DATETIME2) NOT NULL DEFAULT GETUTCDATE()
- ResolvedAt (DATETIME2) NULL
- ResolutionNotes (NVARCHAR(MAX)) NULL

#### audit.DeletionLedger
- LedgerId (INT) PRIMARY KEY IDENTITY(1,1)
- TableName (NVARCHAR(100)) NOT NULL
- RecordId (INT) NOT NULL
- DeletedAt (DATETIME2) NOT NULL DEFAULT GETUTCDATE()
- DeletedBy (NVARCHAR(100)) NULL
- Reason (NVARCHAR(500)) NULL
- OriginalData (NVARCHAR(MAX)) NULL -- JSON snapshot

#### audit.SourceWatermarks
- WatermarkId (INT) PRIMARY KEY IDENTITY(1,1)
- SourceSystem (NVARCHAR(50)) NOT NULL
- Endpoint (NVARCHAR(500)) NOT NULL
- LastPage (INT) NULL
- LastSkip (INT) NULL
- LastCursor (NVARCHAR(100)) NULL
- LastFetchedAt (DATETIME2) NULL
- TotalFetched (BIGINT) DEFAULT 0
- UNIQUE (SourceSystem, Endpoint)

#### audit.Errors
- ErrorId (INT) PRIMARY KEY IDENTITY(1,1)
- ErrorType (NVARCHAR(50)) NOT NULL
- ErrorMessage (NVARCHAR(MAX)) NOT NULL
- StackTrace (NVARCHAR(MAX)) NULL
- RequestContext (NVARCHAR(MAX)) NULL -- JSON
- OccurredAt (DATETIME2) NOT NULL DEFAULT GETUTCDATE()
- Resolved (BIT) DEFAULT 0

---

## DIMENSION TABLES

### dbo.DimDate
- DateKey (INT) PRIMARY KEY -- YYYYMMDD format
- Date (DATE) NOT NULL UNIQUE
- Year (INT) NOT NULL
- Quarter (INT) NOT NULL
- Month (INT) NOT NULL
- MonthName (NVARCHAR(20)) NOT NULL
- Week (INT) NOT NULL
- DayOfYear (INT) NOT NULL
- DayOfMonth (INT) NOT NULL
- DayOfWeek (INT) NOT NULL
- DayName (NVARCHAR(20)) NOT NULL
- IsWeekend (BIT) NOT NULL
- IsHoliday (BIT) DEFAULT 0

### dbo.DimSource
- SourceId (INT) PRIMARY KEY IDENTITY(1,1)
- SourceSystem (NVARCHAR(50)) NOT NULL UNIQUE
- DisplayName (NVARCHAR(100)) NOT NULL
- BaseUrl (NVARCHAR(500)) NULL
- IsActive (BIT) NOT NULL DEFAULT 1
- Description (NVARCHAR(MAX)) NULL
- CreatedAt (DATETIME2) NOT NULL DEFAULT GETUTCDATE()

---

## SANDBOX SCHEMA (For SQL Practice)

### Purpose
Read-only copies of curated tables for safe SQL execution.

### Tables
- sandbox.Customers (copy of dbo.Customers)
- sandbox.Products (copy of dbo.Products)
- sandbox.Orders (copy of dbo.Orders)
- sandbox.OrderItems (copy of dbo.OrderItems)
- sandbox.Posts (copy of dbo.Posts)
- sandbox.Comments (copy of dbo.Comments)

---

## INDEXES

### Performance Indexes
- Customers: Email (UNIQUE), SourceSystem + SourceRecordId
- Addresses: CustomerId
- Products: Category, Price
- Orders: CustomerId, OrderDate, Status
- OrderItems: OrderId, ProductId
- Posts: CustomerId
- Comments: PostId, CustomerId
- IngestRuns: RunStartTime DESC
- IngestRunDetails: RunId, SourceSystem
- DataQualityIssues: IssueType, DetectedAt DESC, ResolvedAt

---

## VIEWS

### dbo.vw_ActiveCustomers
- Filtered view of Customers WHERE IsActive = 1 AND SoftDeletedAt IS NULL

### dbo.vw_OrderSummary
- Orders with customer info, total items, total amount

### dbo.vw_ProductCatalog
- Products with category and brand info

### dbo.vw_IngestionStatus
- Latest ingestion run status with endpoint details

### dbo.vw_DataQualityDashboard
- Aggregated data quality issues by type and severity

---

## STORED PROCEDURES

### dbo.usp_IngestSnapshotToSandbox
- Rebuilds sandbox tables from curated snapshots

### dbo.usp_SoftDeleteCustomer @CustomerId
- Soft deletes a customer and related records

### dbo.usp_MoveSoftDeletedToLedger
- Moves soft-deleted records to deletion ledger

### dbo.usp_MergeCustomersFromStaging
- Merges customer data from staging to curated

### dbo.usp_MergeOrdersFromStaging
- Merges order data from staging to curated

### dbo.usp_GenerateDailyMetrics
- Generates daily KPI metrics

---

## DATA FLOW

1. **Ingestion**: API → staging tables → RawEvents
2. **Transformation**: staging → curated (dbo) via stored procedures
3. **Quality Checks**: Automated checks → DataQualityIssues
4. **Sandbox Refresh**: dbo → sandbox (for practice)
5. **Audit Trail**: All operations → audit tables

---

## KEY DESIGN DECISIONS

1. **Idempotency**: Use SourceSystem + SourceRecordId as natural key
2. **Soft Deletes**: Never hard delete; use IsActive and SoftDeletedAt
3. **Unlimited Data**: Use SnapshotBatchId to track batches; no overwrites
4. **Reprocessing**: RawEvents table enables full reprocessing
5. **Safety**: Sandbox schema isolates practice queries from production data
6. **Observability**: Comprehensive audit trail for all operations


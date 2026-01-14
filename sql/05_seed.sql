-- SQLForge LiveOps - Seed Data Script

USE SQLForgeLiveOps;
GO

-- =============================================
-- SEED DIM SOURCE
-- =============================================
IF NOT EXISTS (SELECT * FROM dbo.DimSource WHERE SourceSystem = 'DummyJSON')
BEGIN
    INSERT INTO dbo.DimSource (SourceSystem, DisplayName, BaseUrl, Description)
    VALUES 
        ('DummyJSON', 'DummyJSON API', 'https://dummyjson.com', 'Provides dummy users, products, and carts data');
END
GO

IF NOT EXISTS (SELECT * FROM dbo.DimSource WHERE SourceSystem = 'FakeStore')
BEGIN
    INSERT INTO dbo.DimSource (SourceSystem, DisplayName, BaseUrl, Description)
    VALUES 
        ('FakeStore', 'Fake Store API', 'https://fakestoreapi.com', 'E-commerce API with users, products, and orders');
END
GO

IF NOT EXISTS (SELECT * FROM dbo.DimSource WHERE SourceSystem = 'RandomUser')
BEGIN
    INSERT INTO dbo.DimSource (SourceSystem, DisplayName, BaseUrl, Description)
    VALUES 
        ('RandomUser', 'Random User API', 'https://randomuser.me', 'Generates random user profiles');
END
GO

IF NOT EXISTS (SELECT * FROM dbo.DimSource WHERE SourceSystem = 'JSONPlaceholder')
BEGIN
    INSERT INTO dbo.DimSource (SourceSystem, DisplayName, BaseUrl, Description)
    VALUES 
        ('JSONPlaceholder', 'JSONPlaceholder', 'https://jsonplaceholder.typicode.com', 'Fake REST API for testing');
END
GO

IF NOT EXISTS (SELECT * FROM dbo.DimSource WHERE SourceSystem = 'ReqRes')
BEGIN
    INSERT INTO dbo.DimSource (SourceSystem, DisplayName, BaseUrl, Description)
    VALUES 
        ('ReqRes', 'ReqRes API', 'https://reqres.in', 'Test API for frontend developers');
END
GO

IF NOT EXISTS (SELECT * FROM dbo.DimSource WHERE SourceSystem = 'FakerAPI')
BEGIN
    INSERT INTO dbo.DimSource (SourceSystem, DisplayName, BaseUrl, Description)
    VALUES 
        ('FakerAPI', 'FakerAPI', 'https://fakerapi.it', 'Generate fake data for testing');
END
GO

-- =============================================
-- SEED DIM DATE (Last 2 years + Next 1 year)
-- =============================================
DECLARE @StartDate DATE = DATEADD(YEAR, -2, GETDATE());
DECLARE @EndDate DATE = DATEADD(YEAR, 1, GETDATE());
DECLARE @CurrentDate DATE = @StartDate;

WHILE @CurrentDate <= @EndDate
BEGIN
    IF NOT EXISTS (SELECT * FROM dbo.DimDate WHERE Date = @CurrentDate)
    BEGIN
        INSERT INTO dbo.DimDate (
            DateKey, Date, Year, Quarter, Month, MonthName, Week, 
            DayOfYear, DayOfMonth, DayOfWeek, DayName, IsWeekend, IsHoliday
        )
        VALUES (
            CAST(FORMAT(@CurrentDate, 'yyyyMMdd') AS INT),
            @CurrentDate,
            YEAR(@CurrentDate),
            DATEPART(QUARTER, @CurrentDate),
            MONTH(@CurrentDate),
            DATENAME(MONTH, @CurrentDate),
            DATEPART(WEEK, @CurrentDate),
            DATEPART(DAYOFYEAR, @CurrentDate),
            DAY(@CurrentDate),
            DATEPART(WEEKDAY, @CurrentDate),
            DATENAME(WEEKDAY, @CurrentDate),
            CASE WHEN DATEPART(WEEKDAY, @CurrentDate) IN (1, 7) THEN 1 ELSE 0 END,
            0
        );
    END
    
    SET @CurrentDate = DATEADD(DAY, 1, @CurrentDate);
END
GO

PRINT 'Seed data inserted successfully';
GO


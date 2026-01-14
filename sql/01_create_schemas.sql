-- SQLForge LiveOps - Schema Creation Script
-- Run this first to create all required schemas

USE master;
GO

-- Create database if it doesn't exist
IF NOT EXISTS (SELECT * FROM sys.databases WHERE name = 'SQLForgeLiveOps')
BEGIN
    CREATE DATABASE SQLForgeLiveOps;
END
GO

USE SQLForgeLiveOps;
GO

-- Create schemas
IF NOT EXISTS (SELECT * FROM sys.schemas WHERE name = 'staging')
BEGIN
    EXEC('CREATE SCHEMA staging');
END
GO

IF NOT EXISTS (SELECT * FROM sys.schemas WHERE name = 'audit')
BEGIN
    EXEC('CREATE SCHEMA audit');
END
GO

IF NOT EXISTS (SELECT * FROM sys.schemas WHERE name = 'sandbox')
BEGIN
    EXEC('CREATE SCHEMA sandbox');
END
GO

PRINT 'Schemas created successfully: staging, audit, sandbox';
GO


# Quick Start Guide - Run SQLForge LiveOps

## Step 1: Create Database in SQL Server

1. **Open SQL Server Management Studio (SSMS)**
2. **Connect** to your server: `SUMANTH\SQLEXPRESS`
3. **Run these SQL scripts IN ORDER** (right-click → Execute):

   ```
   sql/01_create_schemas.sql    ← Creates database and schemas
   sql/02_create_tables.sql     ← Creates all tables
   sql/03_views.sql             ← Creates views
   sql/04_procs.sql             ← Creates stored procedures
   sql/05_seed.sql              ← Seeds initial data
   ```

4. **Verify** database exists:
   ```sql
   USE SQLForgeLiveOps;
   SELECT * FROM dbo.DimSource;
   ```

## Step 2: Start Backend Server

**Option A: Double-click** `start_backend.bat`

**Option B: Command line**
```bash
uvicorn app.main:app --reload
```

Backend will run at: **http://localhost:8000**

## Step 3: Start Frontend

**Option A: Double-click** `start_frontend.bat`

**Option B: Command line**
```bash
cd frontend
python -m http.server 8080
```

Frontend will be at: **http://localhost:8080**

## Step 4: Open Dashboard

Open your browser and go to:
**http://localhost:8080**

## Step 5: Initialize Sandbox (First Time)

In SSMS, run:
```sql
USE SQLForgeLiveOps;
EXEC dbo.usp_IngestSnapshotToSandbox;
```

## Step 6: Trigger First Ingestion

1. Go to **Admin** tab in dashboard
2. Click **"Trigger Ingestion"** button
3. Wait for data to be fetched from APIs
4. Check **Live Monitor** tab to see status

## Troubleshooting

**Database connection error?**
- Make sure SQL Server is running
- Verify database exists: `SELECT name FROM sys.databases WHERE name = 'SQLForgeLiveOps'`
- Check server name in connection string matches your server

**Port already in use?**
- Change port in `.env` file or command line
- Kill process using port: `netstat -ano | findstr :8000`

**No data in tables?**
- Run ingestion from Admin tab
- Check `audit.IngestRuns` table for status
- Review `audit.Errors` for issues

---

**Ready to practice SQL! 🚀**


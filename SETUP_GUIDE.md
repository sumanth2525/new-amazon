# SQLForge LiveOps - Setup Guide

## Step-by-Step Setup Instructions

### Step 1: Prerequisites Check

1. **Python 3.9+** installed
   ```bash
   python --version
   ```

2. **SQL Server** running (local or remote)
   - SQL Server Management Studio (SSMS) installed
   - SQL Server instance accessible

3. **ODBC Driver** for SQL Server
   - Download from Microsoft if not installed
   - Verify installation: Check in ODBC Data Source Administrator

### Step 2: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment

1. Create `.env` file in project root:
   ```bash
   # Copy from example
   cp .env.example .env
   ```

2. Edit `.env` with your SQL Server details:
   ```env
   SQL_SERVER=localhost\SQLEXPRESS
   SQL_DATABASE=SQLForgeLiveOps
   SQL_TRUSTED_CONNECTION=True
   # OR use username/password:
   # SQL_USER=sa
   # SQL_PASSWORD=YourPassword
   ```

### Step 4: Create Database in SQL Server

1. Open **SQL Server Management Studio (SSMS)**
2. Connect to your SQL Server instance
3. Run SQL scripts **in order**:

   ```sql
   -- 1. Create database and schemas
   -- Run: sql/01_create_schemas.sql
   
   -- 2. Create all tables
   -- Run: sql/02_create_tables.sql
   
   -- 3. Create views
   -- Run: sql/03_views.sql
   
   -- 4. Create stored procedures
   -- Run: sql/04_procs.sql
   
   -- 5. Seed initial data
   -- Run: sql/05_seed.sql
   ```

4. Verify database created:
   ```sql
   USE SQLForgeLiveOps;
   SELECT * FROM dbo.DimSource;
   ```

### Step 5: Test Database Connection

```bash
python -c "from app.db.connection import test_connection; print('Connected!' if test_connection() else 'Failed!')"
```

### Step 6: Start Backend Server

```bash
uvicorn app.main:app --reload
```

Backend will start at `http://localhost:8000`

Test health endpoint:
```bash
curl http://localhost:8000/health
```

### Step 7: Open Frontend Dashboard

**Option 1: Direct file open**
- Open `frontend/index.html` in your web browser
- Note: Some features may not work due to CORS if opened as file://

**Option 2: Simple HTTP server**
```bash
cd frontend
python -m http.server 8080
```
Then open: `http://localhost:8080`

**Option 3: Use a web server**
- Serve `frontend/` directory with any web server
- Configure CORS if needed

### Step 8: Initialize Sandbox Tables

Before practicing SQL, create sandbox tables:

1. In SSMS, run:
   ```sql
   USE SQLForgeLiveOps;
   EXEC dbo.usp_IngestSnapshotToSandbox;
   ```

2. Or via API (if admin key set):
   ```bash
   curl -X POST http://localhost:8000/admin/sandbox/refresh \
     -H "X-Admin-Key: your-admin-key"
   ```

### Step 9: Trigger First Ingestion

1. **Via Dashboard**: Click "Trigger Ingestion" in Admin tab
2. **Via API**:
   ```bash
   curl -X POST http://localhost:8000/ingest/run \
     -H "Content-Type: application/json" \
     -H "X-Admin-Key: your-admin-key" \
     -d '{"sources": null, "force_refresh": false}'
   ```
3. **Automatic**: Scheduler runs every 5 minutes (configurable)

### Step 10: Verify Everything Works

1. **Check Ingestion Status**:
   - Dashboard → Live Monitor tab
   - Should show latest run with rows fetched/inserted

2. **Browse Data**:
   - Dashboard → Data Explorer tab
   - Select table (Customers/Products/Orders)
   - Should see data

3. **Practice SQL**:
   - Dashboard → SQL Practice tab
   - Try: `SELECT TOP 10 * FROM sandbox.Customers`
   - Click "Run Query"

## Troubleshooting

### Connection Issues

**Error: "Login failed for user"**
- Check SQL Server authentication mode
- Verify username/password in `.env`
- Try `SQL_TRUSTED_CONNECTION=True` for Windows auth

**Error: "Driver not found"**
- Install ODBC Driver 17 for SQL Server
- Update `SQL_DRIVER` in `.env` to match installed driver

**Error: "Cannot open database"**
- Verify database exists: `SELECT name FROM sys.databases`
- Check database name in `.env` matches

### Ingestion Issues

**No data in tables**
- Check API endpoints are accessible
- Review `audit.Errors` table for details
- Check network connectivity
- Verify ingestion ran: `SELECT * FROM audit.IngestRuns`

**Ingestion fails silently**
- Check backend logs
- Review `audit.IngestRunDetails` for endpoint errors
- Verify API endpoints haven't changed

### SQL Practice Issues

**Error: "Invalid object name 'sandbox.Customers'"**
- Run: `EXEC dbo.usp_IngestSnapshotToSandbox;`
- Verify sandbox tables exist: `SELECT * FROM sandbox.Customers`

**Query blocked**
- Only SELECT queries allowed
- DROP, TRUNCATE, DELETE, etc. are blocked
- Use sandbox schema for practice

### Frontend Issues

**CORS errors**
- Backend CORS is configured for all origins
- If issues persist, check browser console
- Verify backend is running on correct port

**API calls fail**
- Verify backend URL in `index.html` (default: `http://localhost:8000`)
- Check backend is running
- Verify CORS settings

## Next Steps

1. **Customize Configuration**:
   - Adjust `INGEST_INTERVAL_SECONDS` for ingestion frequency
   - Set `ADMIN_KEY` for write endpoint security
   - Configure API timeouts

2. **Add More Sources**:
   - Extend `source_clients.py` with new APIs
   - Add parsing logic in `data_parser.py`
   - Update ingestion runner

3. **Create Custom Tasks**:
   - Add tasks to `practice_engine.py`
   - Base tasks on your data quality issues
   - Create progressive difficulty levels

4. **Monitor Data Quality**:
   - Review `audit.DataQualityIssues` table
   - Set up alerts for critical issues
   - Create remediation workflows

## Production Deployment

For production:
1. Set strong `ADMIN_KEY`
2. Configure proper CORS origins
3. Use SQL Server authentication (not trusted connection)
4. Set up proper logging
5. Configure HTTPS
6. Set up monitoring/alerting
7. Regular database backups

## Support

- Check `audit.Errors` table for errors
- Review backend logs
- Check SQL Server error logs
- Verify API endpoints are accessible

---

**Ready to practice SQL! 🚀**


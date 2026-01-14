# SQLForge LiveOps - Ingestion Schedule & Data Flow

## 📅 Automatic Ingestion Schedule

### Default Schedule
- **Interval**: Every **5 minutes** (300 seconds)
- **Runs**: Continuously in background
- **Status**: Automatic (no manual intervention needed)

### Configuration
The ingestion interval is controlled by the `INGEST_INTERVAL_SECONDS` environment variable in `.env`:

```env
INGEST_INTERVAL_SECONDS=300  # 5 minutes (default)
```

### Custom Intervals
You can change the interval to any value:

```env
# Run every 1 minute (60 seconds)
INGEST_INTERVAL_SECONDS=60

# Run every 10 minutes (600 seconds)
INGEST_INTERVAL_SECONDS=600

# Run every hour (3600 seconds)
INGEST_INTERVAL_SECONDS=3600
```

## 🔄 Data Ingestion Process

### Step 1: API Fetching (Automatic)
**When**: Every 5 minutes (or your configured interval)

**What happens**:
1. Scheduler triggers ingestion
2. Fetches data from 6+ APIs:
   - DummyJSON (users, products, carts)
   - FakeStore (users, products, orders)
   - RandomUser (random profiles)
   - JSONPlaceholder (users, posts, comments)
   - ReqRes (users)
   - FakerAPI (persons)
3. Saves raw JSON to **staging tables**
4. Records run in `audit.IngestRuns`

**Duration**: 30-60 seconds per run

### Step 2: Data Transformation (Manual or Scheduled)
**When**: After ingestion completes

**What happens**:
1. Parses JSON from staging tables
2. Normalizes data structure
3. Inserts/updates **curated tables** (dbo.Customers, dbo.Products, etc.)
4. Handles duplicates using SourceSystem + SourceRecordId

**How to run**:
```bash
python transform_data.py
```

**Or via API** (if implemented):
```bash
POST /admin/transform
```

### Step 3: Sandbox Refresh (Manual)
**When**: After transformation, or when you want fresh practice data

**What happens**:
1. Copies active data from curated tables
2. Creates read-only copies in **sandbox schema**
3. Safe for SQL practice queries

**How to run**:
```bash
python refresh_sandbox.py
```

**Or in SSMS**:
```sql
EXEC dbo.usp_IngestSnapshotToSandbox;
```

## 📊 Data Flow Timeline

```
Time 0:00  → Ingestion starts (API fetch)
Time 0:30  → Ingestion completes → Data in staging
Time 0:35  → Transform runs → Data in curated
Time 0:40  → Sandbox refresh → Data in sandbox

Time 5:00  → Next ingestion cycle starts
Time 5:30  → Next ingestion completes
... (repeats every 5 minutes)
```

## 🎯 When Data is Available

### Staging Tables
- **Available**: Immediately after ingestion (every 5 min)
- **Contains**: Raw JSON from APIs
- **Use**: For debugging, reprocessing

### Curated Tables
- **Available**: After running `transform_data.py`
- **Contains**: Normalized business data
- **Use**: For reporting, analytics

### Sandbox Tables
- **Available**: After running `refresh_sandbox.py`
- **Contains**: Read-only copies for practice
- **Use**: For SQL practice queries

## 🔍 Monitoring Ingestion

### Check Status via Dashboard
1. Open http://localhost:8080
2. Go to **Live Monitor** tab
3. See latest run status, rows fetched, errors

### Check Status via Database
```sql
-- Latest ingestion run
SELECT TOP 1 * FROM audit.IngestRuns 
ORDER BY RunStartTime DESC;

-- Per-endpoint details
SELECT * FROM audit.IngestRunDetails 
WHERE RunId = (SELECT TOP 1 RunId FROM audit.IngestRuns ORDER BY RunStartTime DESC)
ORDER BY StartTime DESC;
```

### Check Status via Command
```bash
python check_data.py
```

## ⚙️ Manual Triggers

### Trigger Ingestion Now
**Via Dashboard**:
1. Go to **Admin** tab
2. Click **"Trigger Ingestion"** button

**Via Command**:
```bash
python trigger_ingestion.py
```

**Via API**:
```bash
curl -X POST http://localhost:8000/ingest/run \
  -H "Content-Type: application/json" \
  -H "X-Admin-Key: your-key" \
  -d '{"sources": null, "force_refresh": false}'
```

## 📈 Expected Data Volumes

### Per Ingestion Run
- **DummyJSON**: ~60 users, ~60 products, ~60 carts
- **FakeStore**: ~20 users, ~40 products, ~0-20 orders
- **RandomUser**: ~100-200 random profiles
- **JSONPlaceholder**: ~20 users, ~200 posts, ~1000 comments
- **ReqRes**: ~6-12 users
- **FakerAPI**: ~100-200 persons

**Total**: ~1,500-2,000 rows per run

### Over Time (5-minute intervals)
- **Per hour**: ~12 runs = ~18,000-24,000 rows
- **Per day**: ~288 runs = ~432,000-576,000 rows
- **Per week**: ~2,016 runs = ~3M-4M rows

## ⚠️ Important Notes

1. **Staging tables grow continuously** - Consider archiving old data
2. **Curated tables use MERGE** - Duplicates are handled automatically
3. **Sandbox is read-only** - Safe for practice, refreshed manually
4. **API rate limits** - Some APIs may throttle requests
5. **Network dependency** - Ingestion requires internet connection

## 🛠️ Troubleshooting

### No data after 5 minutes?
1. Check backend logs for errors
2. Verify scheduler is running
3. Check `audit.Errors` table
4. Verify API endpoints are accessible

### Data not in curated tables?
- Run `python transform_data.py` manually
- Check for transformation errors in logs

### Sandbox empty?
- Run `python refresh_sandbox.py`
- Verify curated tables have data first

---

**Summary**: Data is fetched automatically every 5 minutes. Transform and sandbox refresh are manual steps you run when needed.


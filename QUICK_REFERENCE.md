# Quick Reference - Ingestion Schedule

## ⏰ When Data is Fetched

### Automatic Schedule
- **Frequency**: Every **5 minutes** (300 seconds)
- **Runs**: Automatically in background
- **No action needed**: Just keep backend running

### Timeline Example
```
12:00 PM → Ingestion starts → Fetches from APIs
12:00:30 → Ingestion completes → Data saved to staging
12:05 PM → Next ingestion starts
12:05:30 → Next ingestion completes
... (repeats every 5 minutes)
```

## 📊 Data Availability

### After Each Ingestion (Every 5 min):
✅ **Staging tables** - Raw API data available immediately

### After Transformation (Manual):
✅ **Curated tables** - Run: `python transform_data.py`

### After Sandbox Refresh (Manual):
✅ **Sandbox tables** - Run: `python refresh_sandbox.py`

## 🔧 Change Schedule

Edit `.env` file:
```env
# Run every 1 minute
INGEST_INTERVAL_SECONDS=60

# Run every 10 minutes  
INGEST_INTERVAL_SECONDS=600

# Run every hour
INGEST_INTERVAL_SECONDS=3600
```

Then restart backend server.

## 📈 Expected Data Per Run

- ~1,500-2,000 rows per ingestion
- ~18,000-24,000 rows per hour
- ~432,000-576,000 rows per day

---

**Bottom line**: Data is fetched automatically every 5 minutes. You just need to transform and refresh sandbox when you want to use it.


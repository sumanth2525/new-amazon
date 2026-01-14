# SQLForge LiveOps

**Real-time API → SQL Server → Practice like a pro.**

A complete branded project that ingests data from multiple FREE public APIs into Microsoft SQL Server (SSMS) using a Python backend, and exposes a single-page web dashboard for monitoring ingestion logs and generating SQL practice tasks.

## 🎯 Project Overview

SQLForge LiveOps is designed to help you practice SQL on realistic, continuously-updated data from real APIs. The system:

- **Ingests** data from 6+ free public APIs
- **Stores** data in SQL Server with staging → curated → sandbox architecture
- **Monitors** ingestion in real-time via web dashboard
- **Generates** SQL practice tasks based on actual data
- **Executes** your SQL queries safely in a sandbox environment

## 🏗️ Architecture

### Three-Layer Database Design

1. **staging** - Raw JSON from APIs (enables reprocessing)
2. **dbo** - Curated, normalized business tables
3. **sandbox** - Read-only copies for safe SQL practice
4. **audit** - Operational metadata, logs, and quality tracking

### Tech Stack

- **Backend**: Python FastAPI
- **Database**: Microsoft SQL Server (SSMS)
- **Frontend**: Single-page HTML/JavaScript application
- **APIs**: DummyJSON, FakeStore, RandomUser, JSONPlaceholder, ReqRes, FakerAPI

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- Microsoft SQL Server (local or remote)
- ODBC Driver 17 for SQL Server (or compatible)

### Installation

1. **Clone the repository**
   ```bash
   cd "New Amazon"
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your SQL Server credentials
   ```

4. **Create database and schemas**
   - Open SQL Server Management Studio (SSMS)
   - Run SQL scripts in order:
     - `sql/01_create_schemas.sql`
     - `sql/02_create_tables.sql`
     - `sql/03_views.sql`
     - `sql/04_procs.sql`
     - `sql/05_seed.sql`

5. **Start the backend**
   ```bash
   uvicorn app.main:app --reload
   ```
   Backend will be available at `http://localhost:8000`

6. **Open the frontend**
   - Open `frontend/index.html` in your web browser
   - Or serve it with a simple HTTP server:
     ```bash
     cd frontend
     python -m http.server 8080
     ```
   - Access at `http://localhost:8080`

## 📊 Features

### 1. Live Ingestion Monitor
- Real-time status of ingestion runs
- Per-endpoint metrics (rows fetched, inserted, errors)
- Success/failure tracking

### 2. Data Explorer
- Browse Customers, Products, Orders
- Filter and paginate results
- View data from curated tables

### 3. Logs & Errors
- Complete audit trail of all ingestion runs
- Error logs with stack traces
- Data quality issue tracking

### 4. SQL Practice Arena
- **6 levels** of SQL practice tasks:
  - Level 1: SELECT, WHERE, ORDER BY, TOP, DISTINCT
  - Level 2: JOINs, GROUP BY, HAVING, CASE
  - Level 3: Window functions, partitions, ranking
  - Level 4: Subqueries, correlated subqueries, APPLY
  - Level 5: Stored procedures, transactions, MERGE
  - Level 6: Performance tuning, indexes, execution plans
- **Safe SQL execution** in sandbox schema
- **Query validation** blocks destructive operations
- **Results display** with execution time

### 5. Admin Controls
- Manual ingestion triggers
- Sandbox refresh
- Configuration management

## 🔧 Configuration

Edit `.env` file to configure:

```env
# SQL Server
SQL_SERVER=localhost\SQLEXPRESS
SQL_DATABASE=SQLForgeLiveOps
SQL_TRUSTED_CONNECTION=True

# Ingestion
INGEST_INTERVAL_SECONDS=300  # 5 minutes
API_TIMEOUT_SECONDS=30

# API
API_PORT=8000
ADMIN_KEY=your-secret-key  # Optional, for write endpoints
```

## 📡 API Endpoints

### Health & Status
- `GET /health` - Health check
- `GET /ingest/status` - Latest ingestion status
- `POST /ingest/run` - Trigger manual ingestion (requires admin key)

### Data Access
- `GET /customers` - Get customers (paginated)
- `GET /products` - Get products (paginated)
- `GET /orders` - Get orders (paginated)

### SQL Practice
- `GET /practice/tasks` - Get practice tasks (optional `?level=1`)
- `POST /practice/submit` - Execute SQL query safely

### Schema & Logs
- `GET /schema` - Get database schema
- `GET /logs` - Get audit logs (paginated)

## 🗄️ Database Schema

### Staging Tables
- `staging.DummyUsers`, `staging.DummyProducts`, `staging.DummyCarts`
- `staging.FakeUsers`, `staging.FakeProducts`, `staging.FakeOrders`
- `staging.RandomUsers`
- `staging.JPH_Users`, `staging.JPH_Posts`, `staging.JPH_Comments`
- `staging.ReqRes_Users`
- `staging.Faker_Persons`

### Curated Tables
- `dbo.Customers` - Normalized customer data
- `dbo.Addresses` - Customer addresses
- `dbo.Products` - Product catalog
- `dbo.Orders` - Order headers
- `dbo.OrderItems` - Order line items
- `dbo.Posts` - User posts
- `dbo.Comments` - Post comments

### Audit Tables
- `audit.IngestRuns` - Ingestion run tracking
- `audit.IngestRunDetails` - Per-endpoint details
- `audit.RawEvents` - Raw API responses
- `audit.DataQualityIssues` - Data quality tracking
- `audit.DeletionLedger` - Soft delete audit
- `audit.SourceWatermarks` - Pagination tracking
- `audit.Errors` - Error logs

### Dimension Tables
- `dbo.DimDate` - Date dimension
- `dbo.DimSource` - Source system dimension

## 🔒 Security

- **SQL Injection Protection**: All user queries are validated and executed in sandbox schema
- **Blocked Operations**: DROP, TRUNCATE, ALTER, DELETE, INSERT, UPDATE are blocked
- **Read-Only Sandbox**: Practice queries run on read-only copies
- **Admin Key**: Optional authentication for write endpoints

## 🧪 SQL Practice Tasks

Tasks are generated based on:
- Current data in tables
- Data quality issues (missing emails, names, etc.)
- Real-world scenarios (orphan orders, duplicate customers)
- Progressive difficulty levels

Example tasks:
- "Find customers without email addresses"
- "Calculate total sales per product"
- "Rank customers by order value using window functions"
- "Find products never ordered using subqueries"

## 📈 Data Quality

Automated checks flag:
- Missing emails → set to 'no_email'
- Missing names → flag for remediation
- Duplicate emails → dedupe strategy
- Invalid phone formats → flag
- Orphan orders → flag missing customer links

## 🐳 Docker Support (Coming Soon)

Docker Compose setup for:
- FastAPI backend
- SQL Server container
- Frontend serving

## 📝 Development

### Project Structure

```
.
├── app/
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration
│   ├── db/
│   │   └── connection.py    # Database connection
│   ├── ingest/
│   │   ├── source_clients.py    # API clients
│   │   ├── data_parser.py        # Data parsing
│   │   └── ingest_runner.py     # Ingestion orchestration
│   ├── models/
│   │   ├── domain.py        # Domain models
│   │   └── schemas.py       # Pydantic schemas
│   └── services/
│       ├── practice_engine.py   # Task generation
│       └── sql_executor.py      # Safe SQL execution
├── frontend/
│   └── index.html           # Single-page dashboard
├── sql/
│   ├── 01_create_schemas.sql
│   ├── 02_create_tables.sql
│   ├── 03_views.sql
│   ├── 04_procs.sql
│   └── 05_seed.sql
├── requirements.txt
├── .env.example
└── README.md
```

## 🤝 Contributing

This is a practice project. Feel free to:
- Add more API sources
- Create additional SQL practice tasks
- Improve the frontend UI
- Add more data quality checks

## 📄 License

This project is for educational and practice purposes.

## 🎓 Learning Path

1. **Start with Level 1**: Basic SELECT queries
2. **Progress to Level 2**: JOINs and aggregations
3. **Master Level 3**: Window functions
4. **Tackle Level 4**: Complex subqueries
5. **Advanced Level 5**: Stored procedures and transactions
6. **Expert Level 6**: Performance optimization

## 🐛 Troubleshooting

### Connection Issues
- Verify SQL Server is running
- Check ODBC driver is installed
- Test connection with `test_connection()` in Python

### Ingestion Failures
- Check API endpoints are accessible
- Review `audit.Errors` table
- Check network connectivity

### SQL Execution Errors
- Ensure sandbox tables exist (run stored procedure `usp_IngestSnapshotToSandbox`)
- Check query syntax
- Verify table/column names

## 📞 Support

For issues or questions:
1. Check the logs in `audit.Errors` table
2. Review ingestion status in dashboard
3. Check SQL Server error logs

---

**Happy SQL Practicing! 🚀**


"""SQL Practice Task Generator"""
import logging
from typing import List, Dict, Any
from app.db.connection import get_db_connection
from app.models.schemas import SQLTaskResponse

logger = logging.getLogger(__name__)


class PracticeEngine:
    """Generates SQL practice tasks based on current data"""
    
    def __init__(self):
        self.tasks = []
        self._load_tasks()
    
    def _load_tasks(self):
        """Load predefined task templates"""
        self.tasks = [
            # Level 1: Basic SELECT
            {
                "id": "L1-001",
                "level": 1,
                "title": "Find Active Customers",
                "description": "Retrieve all active customers from the database",
                "scenario": "You need to get a list of all customers who are currently active in the system.",
                "required_columns": ["CustomerId", "Email", "FirstName", "LastName"],
                "constraints": ["Only return active customers (IsActive = 1)", "Exclude soft-deleted records"],
                "hint": "Use WHERE clause to filter active records",
                "expected_row_count": None
            },
            {
                "id": "L1-002",
                "level": 1,
                "title": "Customers Without Email",
                "description": "Find customers who don't have an email address",
                "scenario": "Data quality check: identify customers missing email addresses for communication.",
                "required_columns": ["CustomerId", "FirstName", "LastName", "Phone"],
                "constraints": ["Email is NULL or empty", "Only active customers"],
                "hint": "Use IS NULL or = '' to check for missing values",
                "expected_row_count": None
            },
            {
                "id": "L1-003",
                "level": 1,
                "title": "Top 10 Most Expensive Products",
                "description": "Get the 10 most expensive products",
                "scenario": "Marketing wants to feature premium products on the homepage.",
                "required_columns": ["ProductId", "Title", "Price", "Category"],
                "constraints": ["Order by price descending", "Return only top 10"],
                "hint": "Use TOP or ORDER BY with DESC",
                "expected_row_count": 10
            },
            # Level 2: JOINs
            {
                "id": "L2-001",
                "level": 2,
                "title": "Orders with Customer Information",
                "description": "Get orders with customer details",
                "scenario": "Create a report showing orders with customer names and emails.",
                "required_columns": ["OrderId", "OrderDate", "TotalAmount", "CustomerEmail", "CustomerName"],
                "constraints": ["Join Orders with Customers", "Include all orders even if customer is missing"],
                "hint": "Use LEFT JOIN to include orders without customers",
                "expected_row_count": None
            },
            {
                "id": "L2-002",
                "level": 2,
                "title": "Product Sales Summary",
                "description": "Calculate total sales per product",
                "scenario": "Analyze which products are selling the most.",
                "required_columns": ["ProductId", "ProductTitle", "TotalQuantity", "TotalRevenue"],
                "constraints": ["Group by product", "Sum quantities and calculate revenue"],
                "hint": "Use GROUP BY with SUM and aggregate functions",
                "expected_row_count": None
            },
            {
                "id": "L2-003",
                "level": 2,
                "title": "Customers with Multiple Addresses",
                "description": "Find customers who have more than one address",
                "scenario": "Identify customers with multiple shipping addresses.",
                "required_columns": ["CustomerId", "Email", "AddressCount"],
                "constraints": ["Count addresses per customer", "Only customers with > 1 address"],
                "hint": "Use GROUP BY with HAVING clause",
                "expected_row_count": None
            },
            # Level 3: Window Functions
            {
                "id": "L3-001",
                "level": 3,
                "title": "Customer Order Ranking",
                "description": "Rank customers by total order value",
                "scenario": "Identify top customers for a loyalty program.",
                "required_columns": ["CustomerId", "Email", "TotalOrderValue", "Rank"],
                "constraints": ["Calculate total order value per customer", "Rank by value descending"],
                "hint": "Use ROW_NUMBER() or RANK() window function",
                "expected_row_count": None
            },
            {
                "id": "L3-002",
                "level": 3,
                "title": "Running Total of Orders",
                "description": "Calculate cumulative order totals over time",
                "scenario": "Track cumulative revenue growth month by month.",
                "required_columns": ["OrderDate", "MonthlyTotal", "RunningTotal"],
                "constraints": ["Group by month", "Calculate running total"],
                "hint": "Use SUM() OVER (ORDER BY ...) for running totals",
                "expected_row_count": None
            },
            # Level 4: Subqueries
            {
                "id": "L4-001",
                "level": 4,
                "title": "Products Never Ordered",
                "description": "Find products that have never been ordered",
                "scenario": "Identify products that need marketing attention.",
                "required_columns": ["ProductId", "Title", "Price"],
                "constraints": ["Products not in any order", "Use subquery or NOT EXISTS"],
                "hint": "Use NOT IN or NOT EXISTS with subquery",
                "expected_row_count": None
            },
            {
                "id": "L4-002",
                "level": 4,
                "title": "Customers with Above Average Order Value",
                "description": "Find customers whose average order value exceeds the overall average",
                "scenario": "Target customers for premium product recommendations.",
                "required_columns": ["CustomerId", "Email", "AvgOrderValue"],
                "constraints": ["Compare to overall average", "Use correlated subquery"],
                "hint": "Calculate average per customer and compare to overall average",
                "expected_row_count": None
            },
            # Level 5: Advanced
            {
                "id": "L5-001",
                "level": 5,
                "title": "Data Quality Report",
                "description": "Generate a comprehensive data quality report",
                "scenario": "Create a report showing all data quality issues across tables.",
                "required_columns": ["TableName", "IssueType", "IssueCount", "Severity"],
                "constraints": ["Aggregate by table and issue type", "Include severity breakdown"],
                "hint": "Query audit.DataQualityIssues with GROUP BY",
                "expected_row_count": None
            }
        ]
    
    def get_tasks(self, level: int = None) -> List[SQLTaskResponse]:
        """Get practice tasks, optionally filtered by level"""
        tasks = self.tasks
        if level:
            tasks = [t for t in tasks if t["level"] == level]
        
        # Check if sample data is available
        for task in tasks:
            task["sample_data_available"] = self._check_sample_data(task)
        
        return [SQLTaskResponse(**task) for task in tasks]
    
    def _check_sample_data(self, task: Dict[str, Any]) -> bool:
        """Check if sample data exists for the task"""
        try:
            with get_db_connection() as conn:
                cursor = conn.cursor()
                # Simple check - see if tables have data
                if "Customer" in task.get("required_columns", []):
                    cursor.execute("SELECT COUNT(*) FROM sandbox.Customers")
                    count = cursor.fetchone()[0]
                    return count > 0
                elif "Product" in task.get("required_columns", []):
                    cursor.execute("SELECT COUNT(*) FROM sandbox.Products")
                    count = cursor.fetchone()[0]
                    return count > 0
                elif "Order" in task.get("required_columns", []):
                    cursor.execute("SELECT COUNT(*) FROM sandbox.Orders")
                    count = cursor.fetchone()[0]
                    return count > 0
                return True
        except Exception as e:
            logger.error(f"Error checking sample data: {e}")
            return False
    
    def get_task_by_id(self, task_id: str) -> SQLTaskResponse:
        """Get a specific task by ID"""
        task = next((t for t in self.tasks if t["id"] == task_id), None)
        if not task:
            raise ValueError(f"Task {task_id} not found")
        return SQLTaskResponse(**task)


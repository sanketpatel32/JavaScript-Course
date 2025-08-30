/Interview Prep/SQL/SQL Query Optimization.md

# SQL Query Optimization (EXPLAIN, ANALYZE)

## Concept
SQL Query Optimization is the process of improving query performance by analyzing execution plans and adjusting queries, indexes, or schema.  

- **EXPLAIN** → Shows how the database will execute a query (query plan).  
- **ANALYZE** → Runs the query and provides actual runtime statistics.  
- Optimizing queries involves reducing full table scans, leveraging indexes, and minimizing unnecessary operations.

---

## Key Points (Theory)
- Query optimizers choose between **sequential scan**, **index scan**, **nested loop joins**, **hash joins**, etc.  
- `EXPLAIN` helps detect when the DB is scanning an entire table instead of using an index.  
- `ANALYZE` provides actual execution time, useful for comparing expected vs actual performance.  
- Indexes help only when used properly (e.g., avoid wrapping indexed columns in functions).  
- Query performance can also be improved by:  
  - Reducing SELECTed columns (`SELECT *` is slower).  
  - Adding appropriate indexes.  
  - Using `LIMIT` for pagination.  
  - Avoiding unnecessary joins or subqueries.  
- Optimizers differ by DBMS (PostgreSQL, MySQL, SQL Server).  

---

## Real-World Use Cases (Theory)
- Detecting why a query is slow and finding missing indexes.  
- Optimizing reporting dashboards to avoid long-running queries.  
- Analyzing joins in e-commerce order analytics queries.  
- Checking execution cost for batch processing jobs.  

---

## Interview Traps (Theory)
- Believing indexes always improve performance (can slow down writes).  
- Forgetting to compare **estimated cost vs actual runtime** (`EXPLAIN` vs `EXPLAIN ANALYZE`).  
- Assuming optimizer behavior is the same across all databases.  
- Over-indexing a table (too many indexes can degrade performance).  
- Using `SELECT *` in production queries.  

---

## Code Examples (All together)

```sql
/* ---------- 1) Using EXPLAIN ----------
   Show how the query will be executed (estimated plan).
*/
EXPLAIN
SELECT * FROM Orders WHERE CustomerID = 5;

/* ---------- 2) Using EXPLAIN with Joins ----------
   Check join strategy chosen by optimizer.
*/
EXPLAIN
SELECT c.CustomerName, o.OrderID, o.TotalAmount
FROM Customers c
JOIN Orders o ON o.CustomerID = c.CustomerID
WHERE o.TotalAmount > 1000;

/* ---------- 3) Using EXPLAIN ANALYZE ----------
   Provides actual runtime execution stats (PostgreSQL).
*/
EXPLAIN ANALYZE
SELECT * FROM Orders WHERE TotalAmount > 5000;

/* Example output (simplified):
Seq Scan on Orders  (cost=0.00..35.50 rows=10 width=48) (actual time=0.023..0.027)
  Filter: (TotalAmount > 5000)
  Rows Removed by Filter: 95
Execution Time: 0.030 ms
*/

/* ---------- 4) Add Index to Improve ----------
   Create index so DB uses Index Scan instead of Seq Scan.
*/
CREATE INDEX idx_orders_totalamount ON Orders(TotalAmount);

EXPLAIN
SELECT * FROM Orders WHERE TotalAmount > 5000;

/* ---------- 5) Bad vs Good Query Example ----------
   BAD: Index not used due to function on indexed column
*/
SELECT * FROM Employees WHERE YEAR(HireDate) = 2024;

-- GOOD: Use range query instead
SELECT * FROM Employees
WHERE HireDate >= '2024-01-01' AND HireDate < '2025-01-01';

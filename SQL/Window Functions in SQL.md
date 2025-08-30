
# Window Functions in SQL (ROW_NUMBER, RANK, OVER)

## Concept
Window functions perform calculations across a set of rows related to the current row, without collapsing them into a single result (unlike GROUP BY).  
They use the **OVER()** clause to define the "window" (partition and order).

- **ROW_NUMBER()** → Assigns a unique sequential number to each row within a partition.  
- **RANK()** → Assigns a rank to rows, with ties receiving the same rank and gaps left in sequence.  
- **DENSE_RANK()** → Similar to RANK but without gaps in ranking sequence.  
- **OVER()** → Defines how rows are partitioned and ordered for window functions.  

---

## Key Points (Theory)
- Unlike aggregates, window functions **do not collapse rows**; original rows remain.  
- `PARTITION BY` divides data into groups (like GROUP BY).  
- `ORDER BY` inside OVER() defines calculation order.  
- Useful for ranking, running totals, moving averages, and top-N per group.  
- Can be combined with aggregates to provide more advanced analytics.  

---

## Real-World Use Cases (Theory)
- **ROW_NUMBER** → Paginating query results with sequential numbering.  
- **RANK/DENSE_RANK** → Ranking students by marks, or employees by salary.  
- **Running Totals** → Tracking cumulative sales per month.  
- **Analytics** → Finding top 3 products per category.  

---

## Interview Traps (Theory)
- Confusing `RANK()` and `DENSE_RANK()` (gaps vs no gaps).  
- Forgetting that window functions run **after WHERE but before ORDER BY in final output**.  
- Assuming window functions always perform well (large datasets need indexing).  
- Trying to use window functions in WHERE (must use subquery or CTE).  

---

## Code Examples (All together)

```sql
/* ---------- 1) ROW_NUMBER ----------
   Assign row numbers per department.
*/
SELECT EmpID, DepartmentID, Salary,
       ROW_NUMBER() OVER(PARTITION BY DepartmentID ORDER BY Salary DESC) AS RowNum
FROM Employees;

/* ---------- 2) RANK ----------
   Rank employees by salary within a department (with gaps).
*/
SELECT EmpID, DepartmentID, Salary,
       RANK() OVER(PARTITION BY DepartmentID ORDER BY Salary DESC) AS SalaryRank
FROM Employees;

/* Example:
Salaries: 9000, 9000, 8000 → RANK: 1, 1, 3
*/

/* ---------- 3) DENSE_RANK ----------
   Same as RANK but no gaps.
*/
SELECT EmpID, DepartmentID, Salary,
       DENSE_RANK() OVER(PARTITION BY DepartmentID ORDER BY Salary DESC) AS DenseSalaryRank
FROM Employees;

/* Example:
Salaries: 9000, 9000, 8000 → DENSE_RANK: 1, 1, 2
*/

/* ---------- 4) Running Total ----------
   Cumulative sales per customer.
*/
SELECT CustomerID, OrderDate, Amount,
       SUM(Amount) OVER(PARTITION BY CustomerID ORDER BY OrderDate) AS RunningTotal
FROM Orders;

/* ---------- 5) Moving Average ----------
   3-order moving average of sales.
*/
SELECT CustomerID, OrderDate, Amount,
       AVG(Amount) OVER(PARTITION BY CustomerID ORDER BY OrderDate ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS MovingAvg
FROM Orders;

/* ---------- 6) Top-N per Group ----------
   Get top 3 earners per department.
*/
WITH RankedSalaries AS (
  SELECT EmpID, DepartmentID, Salary,
         ROW_NUMBER() OVER(PARTITION BY DepartmentID ORDER BY Salary DESC) AS rn
  FROM Employees
)
SELECT * FROM RankedSalaries WHERE rn <= 3;

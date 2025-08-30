/Interview Prep/SQL/CTEs in SQL.md

# Common Table Expressions (CTEs) in SQL

## Concept
A **CTE (Common Table Expression)** is a temporary named result set defined within the execution scope of a single SQL statement.  
It is created using the `WITH` keyword and can be referenced like a table.

- **Non-recursive CTE** → Simplifies complex queries by breaking them into readable parts.  
- **Recursive CTE** → References itself, useful for hierarchical or tree-structured data.

---

## Key Points (Theory)
- Improves **query readability** compared to deeply nested subqueries.  
- A CTE exists only during query execution (not stored like a view).  
- Can be referenced multiple times within the same query.  
- Recursive CTEs require:
  - **Anchor member** → Base result.  
  - **Recursive member** → References the CTE itself.  
  - **Termination condition** to avoid infinite recursion.  
- Performance-wise, a CTE may or may not be optimized better than a subquery, depending on the DBMS.  

---

## Real-World Use Cases (Theory)
- **Breaking down complex queries** into steps.  
- **Hierarchical queries** like employee-manager relationships.  
- **Graph traversal** (e.g., finding shortest paths).  
- **Recursive bill of materials** in manufacturing.  
- **Pagination queries** with `ROW_NUMBER` or `RANK`.  

---

## Interview Traps (Theory)
- Thinking CTEs are always faster than subqueries (depends on optimizer).  
- Forgetting recursive CTEs need a **termination condition**.  
- Assuming a CTE persists beyond the statement (it does not).  
- Using too many nested CTEs can harm performance readability.  

---

## Code Examples (All together)

```sql
/* ---------- 1) Basic CTE ----------
   Get high-salary employees using a CTE instead of subquery.
*/
WITH HighSalary AS (
  SELECT EmpID, Name, Salary
  FROM Employees
  WHERE Salary > 50000
)
SELECT * FROM HighSalary;

/* ---------- 2) CTE with Joins ----------
   Use CTE to simplify multi-join queries.
*/
WITH DeptSalary AS (
  SELECT DepartmentID, AVG(Salary) AS AvgSalary
  FROM Employees
  GROUP BY DepartmentID
)
SELECT d.DepartmentName, ds.AvgSalary
FROM Departments d
JOIN DeptSalary ds ON d.DepartmentID = ds.DepartmentID;

/* ---------- 3) Recursive CTE ----------
   Employee hierarchy: find all subordinates of a manager.
*/
WITH RECURSIVE EmployeeHierarchy AS (
  -- Anchor member: start with manager ID = 1
  SELECT EmpID, ManagerID, Name, 1 AS Level
  FROM Employees
  WHERE EmpID = 1

  UNION ALL

  -- Recursive member: find employees reporting to previous level
  SELECT e.EmpID, e.ManagerID, e.Name, eh.Level + 1
  FROM Employees e
  JOIN EmployeeHierarchy eh ON e.ManagerID = eh.EmpID
)
SELECT * FROM EmployeeHierarchy;

/* ---------- 4) Recursive CTE for Numbers ----------
   Generate a sequence of numbers 1 to 10.
*/
WITH RECURSIVE Numbers AS (
  SELECT 1 AS n
  UNION ALL
  SELECT n + 1 FROM Numbers WHERE n < 10
)
SELECT * FROM Numbers;

/* ---------- 5) Pagination using CTE + ROW_NUMBER ----------
   Get employees 11–20 by salary ranking.
*/
WITH RankedEmployees AS (
  SELECT EmpID, Name, Salary,
         ROW_NUMBER() OVER (ORDER BY Salary DESC) AS rn
  FROM Employees
)
SELECT * FROM RankedEmployees
WHERE rn BETWEEN 11 AND 20;

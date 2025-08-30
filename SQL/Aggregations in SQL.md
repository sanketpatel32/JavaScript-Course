# Aggregations in SQL (GROUP BY, HAVING, COUNT, SUM, AVG)

## Concept
Aggregations are operations that summarize data across multiple rows.  
They are usually combined with `GROUP BY` to compute results per group.

- **COUNT** → Returns the number of rows (or non-NULL values if column specified).  
- **SUM** → Returns the total of numeric column values.  
- **AVG** → Returns the average of numeric column values.  
- **GROUP BY** → Groups rows sharing a column value so aggregate functions can be applied.  
- **HAVING** → Filters groups after aggregation (similar to `WHERE`, but for groups).

---

## Key Points (Theory)
- **WHERE** filters rows *before* grouping; **HAVING** filters *after* grouping.  
- All non-aggregated columns in the `SELECT` list must appear in `GROUP BY`.  
- `COUNT(*)` counts all rows, `COUNT(column)` counts only non-NULL values.  
- Aggregates ignore `NULL` values by default (except `COUNT(*)`).  
- Aggregate functions can be combined with joins, subqueries, and window functions.  
- In large datasets, aggregations are often optimized using **indexes** or **materialized views**.

---

## Real-World Use Cases (Theory)
- **E-commerce**: Total sales per month, number of orders per customer.  
- **Banking**: Average account balance per branch.  
- **Education**: Count students per course, average grades per department.  
- **Analytics**: Top-performing products based on total revenue.

---

## Interview Traps (Theory)
- Misusing `WHERE` instead of `HAVING` for group filters.  
- Selecting columns not in `GROUP BY` without aggregates → error in strict SQL modes.  
- Forgetting that aggregates skip `NULL` values.  
- Using `COUNT(column)` instead of `COUNT(*)` when wanting all rows (including rows where that column is NULL).  
- Believing aggregation always needs `GROUP BY` (single overall aggregate doesn’t).

---

## Code Examples (All together)

```sql
/* ---------- 1) Basic Aggregates ----------
   Get overall statistics from a table.
*/
SELECT COUNT(*) AS total_employees,
       AVG(salary) AS avg_salary,
       SUM(salary) AS total_salary
FROM employees;

/* ---------- 2) GROUP BY ----------
   Count employees per department.
*/
SELECT department_id,
       COUNT(*) AS emp_count
FROM employees
GROUP BY department_id;

/* ---------- 3) GROUP BY with multiple aggregates ----------
   Average and total salary per department.
*/
SELECT department_id,
       COUNT(*)    AS emp_count,
       AVG(salary) AS avg_salary,
       SUM(salary) AS total_salary
FROM employees
GROUP BY department_id;

/* ---------- 4) HAVING vs WHERE ----------
   Find departments with average salary above 50,000.
   Note: WHERE cannot use aggregate functions.
*/
SELECT department_id,
       AVG(salary) AS avg_salary
FROM employees
GROUP BY department_id
HAVING AVG(salary) > 50000;

/* ---------- 5) GROUP BY multiple columns ----------
   Count employees by department and job role.
*/
SELECT department_id, job_id,
       COUNT(*) AS emp_count
FROM employees
GROUP BY department_id, job_id;

/* ---------- 6) NULL behavior ----------
   Count only non-null commission_pct values.
*/
SELECT COUNT(commission_pct) AS non_null_commissions,
       COUNT(*) AS total_rows
FROM employees;

/* ---------- 7) Aggregation + Join ----------
   Total sales per customer by joining orders and order_items.
*/
SELECT c.customer_id,
       c.customer_name,
       SUM(oi.quantity * p.price) AS total_spent
FROM customers c
JOIN orders o      ON o.customer_id = c.customer_id
JOIN order_items oi ON oi.order_id   = o.order_id
JOIN products p     ON p.product_id  = oi.product_id
GROUP BY c.customer_id, c.customer_name
ORDER BY total_spent DESC;

/* ---------- 8) Aggregation without GROUP BY ----------
   Overall company-wide average salary.
*/
SELECT AVG(salary) AS company_avg_salary
FROM employees;

# SQL Joins

## 🔹 Concept
A **JOIN** combines rows from two (or more) tables based on a related column. The relationship is expressed through keys (usually a primary key in one table and a foreign key in the other).

---

## 🔹 Key Points
- **INNER JOIN**: returns rows where the join condition matches in **both** tables.
- **LEFT JOIN** (LEFT OUTER): returns **all** rows from the left table and the matching rows from the right; non-matches on the right become `NULL`.
- **RIGHT JOIN** (RIGHT OUTER): symmetric to LEFT JOIN.
- **FULL OUTER JOIN**: returns **all** rows from both tables; non-matches become `NULL` on the missing side. (Not in MySQL; emulate with `UNION` of left+right.)
- **CROSS JOIN**: Cartesian product; every left row with every right row (use carefully).
- **SELF JOIN**: a table joined to itself (e.g., employees ↔ managers).
- **JOIN conditions** go in `ON` (preferred) rather than `WHERE` to avoid turning outer joins into inner joins accidentally.
- **Many-to-many** joins go through a **junction table** (e.g., `post_tags`).

---

## 🔹 Interview Traps
- ❌ Putting the join predicate in `WHERE` with an outer join → collapses it to an inner join.
- ❌ Selecting `*` from both tables with overlapping column names → ambiguous columns; alias carefully.
- ❌ Confusing **filtering rows** (`WHERE`) vs **filtering groups** (`HAVING`) after aggregation.
- ❌ Assuming **FULL OUTER JOIN** exists in every DB (it doesn’t in MySQL).
- ❌ Using `CROSS JOIN` unintentionally by forgetting an `ON` with a regular `JOIN`.

---

## 🔹 Code Examples
```sql
-- Sample schema
-- users(id PK, name)
-- orders(id PK, user_id FK -> users.id, total)

-- 1) INNER JOIN: only users with orders
SELECT u.id, u.name, o.id AS order_id, o.total
FROM users u
INNER JOIN orders o
  ON o.user_id = u.id;

-- 2) LEFT JOIN: all users, orders if any
SELECT u.id, u.name, o.id AS order_id, o.total
FROM users u
LEFT JOIN orders o
  ON o.user_id = u.id
ORDER BY u.id;

-- 3) RIGHT JOIN: all orders, users if any (less common)
SELECT u.id, u.name, o.id AS order_id, o.total
FROM users u
RIGHT JOIN orders o
  ON o.user_id = u.id;

-- 4) FULL OUTER JOIN (Postgres)
SELECT u.id AS user_id, u.name, o.id AS order_id, o.total
FROM users u
FULL OUTER JOIN orders o
  ON o.user_id = u.id;

-- 4b) FULL OUTER JOIN emulation in MySQL
SELECT u.id AS user_id, u.name, o.id AS order_id, o.total
FROM users u
LEFT JOIN orders o ON o.user_id = u.id
UNION
SELECT u.id AS user_id, u.name, o.id AS order_id, o.total
FROM users u
RIGHT JOIN orders o ON o.user_id = u.id;

-- 5) CROSS JOIN: every user with every order (careful!)
SELECT u.name, o.id AS order_id
FROM users u
CROSS JOIN orders o;

-- 6) SELF JOIN: employee -> manager
-- employees(id, name, manager_id -> employees.id)
SELECT e.name AS employee, m.name AS manager
FROM employees e
LEFT JOIN employees m
  ON e.manager_id = m.id;

-- 7) Many-to-many via junction table
-- posts(id), tags(id), post_tags(post_id, tag_id)
SELECT p.id AS post_id, t.id AS tag_id, t.name
FROM posts p
JOIN post_tags pt ON pt.post_id = p.id
JOIN tags t      ON t.id = pt.tag_id;

-- 8) Join + aggregate: users with order counts
SELECT u.id, u.name, COUNT(o.id) AS orders_count, COALESCE(SUM(o.total), 0) AS total_spent
FROM users u
LEFT JOIN orders o ON o.user_id = u.id
GROUP BY u.id, u.name
ORDER BY total_spent DESC;

-- 9) Filtering after join:
-- Only users who have at least 3 orders and spent > 500
SELECT u.id, u.name, COUNT(o.id) AS orders_count, SUM(o.total) AS total_spent
FROM users u
JOIN orders o ON o.user_id = u.id
GROUP BY u.id, u.name
HAVING COUNT(o.id) >= 3 AND SUM(o.total) > 500;

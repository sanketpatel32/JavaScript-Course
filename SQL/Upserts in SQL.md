
# Upserts in SQL (ON CONFLICT, ON DUPLICATE KEY UPDATE)

## Concept
An **upsert** is a database operation that inserts a row if it does not exist, or updates it if it already exists.  
It’s shorthand for "update or insert."

- **PostgreSQL** → `INSERT ... ON CONFLICT ... DO UPDATE`.  
- **MySQL** → `INSERT ... ON DUPLICATE KEY UPDATE`.  
- **SQL Server / Oracle** → `MERGE` statement is commonly used.  

---

## Key Points (Theory)
- Prevents **duplicate key errors** when inserting.  
- Requires a **unique key or primary key** to detect conflicts.  
- More efficient than separate SELECT + UPDATE/INSERT logic.  
- Behavior differs by database engine (syntax is not fully standard).  
- Should be used carefully to avoid unintentional overwrites.  

---

## Real-World Use Cases (Theory)
- **User registration**: Insert new user, or update details if email already exists.  
- **Inventory management**: Add stock if new product, update stock if existing.  
- **Analytics counters**: Insert row if first time, otherwise increment count.  
- **Caching tables**: Refreshing data when key already exists.  

---

## Interview Traps (Theory)
- Forgetting that upserts need a **unique constraint** to detect conflicts.  
- Misusing upserts in bulk inserts can lead to deadlocks.  
- Assuming all databases support the same syntax.  
- Accidentally overwriting values when you only intended to insert.  

---

## Code Examples (All together)

```sql
/* ---------- 1) PostgreSQL ----------
   Insert a user, or update email if username already exists.
*/
CREATE TABLE Users (
  UserID SERIAL PRIMARY KEY,
  Username VARCHAR(100) UNIQUE,
  Email VARCHAR(150)
);

INSERT INTO Users (Username, Email)
VALUES ('john_doe', 'john@example.com')
ON CONFLICT (Username)
DO UPDATE SET Email = EXCLUDED.Email;

/* ---------- 2) PostgreSQL - Ignore conflict ----------
   Insert only if Username does not exist, otherwise skip.
*/
INSERT INTO Users (Username, Email)
VALUES ('jane_doe', 'jane@example.com')
ON CONFLICT (Username) DO NOTHING;

/* ---------- 3) MySQL ----------
   Insert product, or update stock if already exists.
*/
CREATE TABLE Products (
  ProductID INT PRIMARY KEY,
  Name VARCHAR(100),
  Stock INT
);

INSERT INTO Products (ProductID, Name, Stock)
VALUES (1, 'Laptop', 10)
ON DUPLICATE KEY UPDATE Stock = Stock + VALUES(Stock);

/* ---------- 4) SQL Server MERGE ----------
   Merge (insert or update) employees.
*/
MERGE Employees AS target
USING (VALUES (1, 'Alice', 50000)) AS source(EmpID, Name, Salary)
ON (target.EmpID = source.EmpID)
WHEN MATCHED THEN
  UPDATE SET Salary = source.Salary
WHEN NOT MATCHED THEN
  INSERT (EmpID, Name, Salary)
  VALUES (source.EmpID, source.Name, source.Salary);

/* ---------- 5) Oracle MERGE ----------
   Same pattern as SQL Server.
*/
MERGE INTO Employees e
USING (SELECT 2 AS EmpID, 'Bob' AS Name, 60000 AS Salary FROM dual) s
ON (e.EmpID = s.EmpID)
WHEN MATCHED THEN
  UPDATE SET e.Salary = s.Salary
WHEN NOT MATCHED THEN
  INSERT (EmpID, Name, Salary) VALUES (s.EmpID, s.Name, s.Salary);

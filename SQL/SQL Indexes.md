/Interview Prep/SQL/SQL Indexes.md

# SQL Indexes (Clustered, Non-Clustered, Composite)

## Concept
An **index** is a data structure that improves the speed of data retrieval operations on a database table at the cost of additional writes and storage.  
Indexes act like a "lookup table" for the database engine.

- **Clustered Index** → Sorts and stores the actual table rows in order of the index key. One per table.  
- **Non-Clustered Index** → Separate structure that holds the key values and pointers to actual table rows. Multiple allowed.  
- **Composite Index** → An index on multiple columns (useful for multi-column searches).

---

## Key Points (Theory)
- **Clustered Index** defines the physical storage order of table data (the table is the index).  
- A table can have only **one clustered index** (usually on the PK).  
- **Non-clustered Indexes** don’t affect the table order; they store pointers to rows.  
- **Composite Indexes** are effective when queries filter by multiple columns in left-to-right order of definition.  
- Indexes **speed up SELECT** queries but **slow down INSERT, UPDATE, DELETE** due to maintenance overhead.  
- Too many indexes can harm performance instead of improving it.  
- **Covering Index** → When all queried columns are part of the index, no table lookup is required.  

---

## Real-World Use Cases (Theory)
- **Clustered Index** → On `OrderID` in Orders table for fast retrieval of specific orders.  
- **Non-Clustered Index** → On `Email` in Users table for quick lookups.  
- **Composite Index** → On `(LastName, FirstName)` for frequent searches by both fields.  
- **Covering Index** → On `(OrderDate, TotalAmount)` when queries only use those columns.  

---

## Interview Traps (Theory)
- Thinking you can have multiple clustered indexes (only one allowed).  
- Forgetting column order matters in composite indexes.  
- Believing indexes always help — they can slow down writes.  
- Not knowing that indexes increase **storage usage**.  
- Assuming foreign keys are automatically indexed (depends on DBMS).  

---

## Code Examples (All together)

```sql
/* ---------- 1) Clustered Index ----------
   In most DBs, PRIMARY KEY creates a clustered index by default.
*/
CREATE TABLE Orders (
  OrderID INT PRIMARY KEY,  -- Clustered index on OrderID
  CustomerID INT,
  OrderDate DATE,
  TotalAmount DECIMAL(10,2)
);

/* ---------- 2) Non-Clustered Index ----------
   Create an index on CustomerID for quick lookups.
*/
CREATE INDEX idx_orders_customerid
ON Orders(CustomerID);

/* ---------- 3) Composite Index ----------
   Useful when searching by both LastName and FirstName.
*/
CREATE TABLE Employees (
  EmpID INT PRIMARY KEY,
  FirstName VARCHAR(50),
  LastName VARCHAR(50),
  DepartmentID INT
);

CREATE INDEX idx_emp_name
ON Employees(LastName, FirstName);

/* Query that benefits */
SELECT * FROM Employees
WHERE LastName = 'Sharma' AND FirstName = 'Raj';

/* ---------- 4) Covering Index ----------
   Query that can be satisfied entirely from the index.
*/
CREATE INDEX idx_orders_date_amount
ON Orders(OrderDate, TotalAmount);

-- Index alone covers this query (no table lookup needed)
SELECT OrderDate, TotalAmount
FROM Orders
WHERE OrderDate >= '2025-01-01';

/* ---------- 5) Dropping an Index ----------
   If no longer useful or harming performance.
*/
DROP INDEX idx_orders_customerid;

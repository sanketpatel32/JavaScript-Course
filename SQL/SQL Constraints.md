/Interview Prep/SQL/SQL Constraints.md

# SQL Constraints (PK, FK, UNIQUE, NOT NULL, CHECK)

## Concept
Constraints are rules applied to table columns to enforce data integrity and consistency. They prevent invalid data from being inserted into the database.

- **PRIMARY KEY (PK)** → Uniquely identifies each row. Automatically `UNIQUE + NOT NULL`.  
- **FOREIGN KEY (FK)** → Establishes a link between two tables, enforcing referential integrity.  
- **UNIQUE** → Ensures all values in a column (or set of columns) are distinct.  
- **NOT NULL** → Prevents null (missing) values in a column.  
- **CHECK** → Enforces a condition on values being inserted/updated.

---

## Key Points (Theory)
- A table can have **only one PRIMARY KEY**, but it may consist of multiple columns (composite key).  
- A table can have **multiple UNIQUE constraints**.  
- `PRIMARY KEY` implicitly enforces both **NOT NULL** and **UNIQUE**.  
- **FOREIGN KEY** can restrict deletes/updates (`ON DELETE CASCADE`, `ON UPDATE SET NULL`).  
- **CHECK** constraints are evaluated on insert and update.  
- Constraints are enforced at the **database level** (safer than just app-level validation).  

---

## Real-World Use Cases (Theory)
- **PK**: CustomerID in a Customers table.  
- **FK**: Order table linking to CustomerID.  
- **UNIQUE**: Email column to prevent duplicate registrations.  
- **NOT NULL**: Username field must always be present.  
- **CHECK**: Salary must be greater than 0, Age must be ≥ 18.

---

## Interview Traps (Theory)
- Thinking a **FOREIGN KEY** automatically creates an index (not always).  
- Forgetting **PK is always NOT NULL + UNIQUE** even without explicitly stating.  
- Assuming **CHECK** works in all DB engines (MySQL historically ignored them before 8.0).  
- Confusing **UNIQUE NULL behavior** (multiple NULLs allowed in many DBs).  

---

## Code Examples (All together)

```sql
/* ---------- 1) PRIMARY KEY ----------
   Each employee must have a unique EmpID.
*/
CREATE TABLE Employees (
  EmpID INT PRIMARY KEY,
  Name VARCHAR(100) NOT NULL
);

/* ---------- 2) COMPOSITE PRIMARY KEY ----------
   OrderItems uniquely identified by (OrderID, ProductID).
*/
CREATE TABLE OrderItems (
  OrderID INT,
  ProductID INT,
  Quantity INT,
  PRIMARY KEY (OrderID, ProductID)
);

/* ---------- 3) FOREIGN KEY ----------
   Orders linked to Customers.
*/
CREATE TABLE Customers (
  CustomerID INT PRIMARY KEY,
  Name VARCHAR(100) NOT NULL
);

CREATE TABLE Orders (
  OrderID INT PRIMARY KEY,
  CustomerID INT,
  OrderDate DATE,
  FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID)
);

/* With cascading behavior */
CREATE TABLE Orders_Cascade (
  OrderID INT PRIMARY KEY,
  CustomerID INT,
  FOREIGN KEY (CustomerID)
    REFERENCES Customers(CustomerID)
    ON DELETE CASCADE
    ON UPDATE CASCADE
);

/* ---------- 4) UNIQUE ----------
   Email must be unique across customers.
*/
CREATE TABLE Users (
  UserID INT PRIMARY KEY,
  Email VARCHAR(150) UNIQUE,
  Username VARCHAR(50) NOT NULL
);

/* Composite unique */
ALTER TABLE Users
ADD CONSTRAINT unique_email_username UNIQUE (Email, Username);

/* ---------- 5) NOT NULL ----------
   Username cannot be NULL.
*/
CREATE TABLE Accounts (
  AccountID INT PRIMARY KEY,
  Username VARCHAR(50) NOT NULL,
  PasswordHash VARCHAR(255) NOT NULL
);

/* ---------- 6) CHECK ----------
   Salary must be greater than 0.
   Age must be at least 18.
*/
CREATE TABLE Employees_Check (
  EmpID INT PRIMARY KEY,
  Salary DECIMAL(10,2) CHECK (Salary > 0),
  Age INT CHECK (Age >= 18)
);

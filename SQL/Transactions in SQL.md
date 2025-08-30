/Interview Prep/SQL/Transactions in SQL.md

# Transactions in SQL (BEGIN, COMMIT, ROLLBACK)

## Concept
A **transaction** is a sequence of one or more SQL operations executed as a single logical unit of work.  
It ensures the **ACID properties** (Atomicity, Consistency, Isolation, Durability).

- **BEGIN / START TRANSACTION** → Marks the start of a transaction.  
- **COMMIT** → Saves all changes made in the transaction permanently.  
- **ROLLBACK** → Undoes all changes made in the current transaction.  

---

## Key Points (Theory)
- Transactions guarantee **all-or-nothing** execution.  
- Useful when multiple statements must succeed together.  
- Some databases use **autocommit mode** (each statement is committed unless explicitly wrapped in a transaction).  
- **SAVEPOINT** can be used for partial rollbacks inside a transaction.  
- **DDL statements** (like `CREATE TABLE`) often commit implicitly in many RDBMS.  

---

## Real-World Use Cases (Theory)
- **Banking**: Deducting money from one account and adding to another.  
- **E-commerce**: Placing an order, updating stock, and recording payment.  
- **Airline booking**: Reserving a seat while reducing available inventory.  
- **Payroll system**: Updating multiple related salary records at once.  

---

## Interview Traps (Theory)
- Forgetting that **ROLLBACK** undoes all uncommitted work.  
- Assuming transactions always roll back automatically on error (varies by RDBMS).  
- Ignoring **autocommit** behavior → can accidentally commit partial work.  
- Believing **DDL always participates in transactions** (in MySQL, DDL auto-commits).  

---

## Code Examples (All together)

```sql
/* ---------- 1) Simple Transaction ----------
   Transfer money between two accounts.
*/
BEGIN;

UPDATE accounts SET balance = balance - 500 WHERE id = 1;
UPDATE accounts SET balance = balance + 500 WHERE id = 2;

COMMIT;

/* ---------- 2) Rollback on Failure ----------
   If one update fails, revert the whole transaction.
*/
BEGIN;

UPDATE accounts SET balance = balance - 500 WHERE id = 1;
-- Next line fails (invalid ID)
UPDATE accounts SET balance = balance + 500 WHERE id = 999;

ROLLBACK;

/* ---------- 3) Using SAVEPOINT ----------
   Rollback only part of the transaction.
*/
BEGIN;

UPDATE accounts SET balance = balance - 200 WHERE id = 1;
SAVEPOINT step1;

UPDATE accounts SET balance = balance + 200 WHERE id = 2;
-- Suppose we detect a problem with the second update
ROLLBACK TO step1;

-- Continue with a safe update
UPDATE accounts SET balance = balance + 200 WHERE id = 3;

COMMIT;

/* ---------- 4) Autocommit Behavior ----------
   In many DBs (like MySQL), each statement commits automatically unless explicitly in a transaction.
   Disable autocommit to use manual transactions.
*/
SET autocommit = 0;

BEGIN;
UPDATE products SET stock = stock - 1 WHERE product_id = 101;
UPDATE orders SET status = 'confirmed' WHERE order_id = 2001;
COMMIT;

SET autocommit = 1;

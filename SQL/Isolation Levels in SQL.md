/Interview Prep/SQL/Isolation Levels in SQL.md

# Isolation Levels in SQL (Read Uncommitted, Read Committed, Repeatable Read, Serializable)

## Concept
Isolation levels define how concurrent transactions interact with each other.  
They determine the visibility of changes made by one transaction to others before they are committed.  

SQL standard defines **four isolation levels**:

- **Read Uncommitted** → Transactions can see uncommitted changes from others (dirty reads allowed).  
- **Read Committed** → Transactions only see committed data (prevents dirty reads).  
- **Repeatable Read** → Ensures that if a row is read twice in the same transaction, it will not change (prevents dirty + non-repeatable reads).  
- **Serializable** → Strictest isolation, transactions behave as if executed sequentially (prevents dirty, non-repeatable, and phantom reads).  

---

## Key Points (Theory)
- Trade-off: Higher isolation → stronger consistency but lower concurrency/performance.  
- Common anomalies:  
  - **Dirty Read** → Reading uncommitted data from another transaction.  
  - **Non-Repeatable Read** → Same query returns different results within one transaction.  
  - **Phantom Read** → New rows appear/disappear in repeated queries.  
- Different RDBMS have different **default isolation levels**:  
  - MySQL (InnoDB) → Repeatable Read  
  - PostgreSQL → Read Committed  
  - SQL Server → Read Committed  

---

## Real-World Use Cases (Theory)
- **Read Uncommitted** → Rarely used, maybe for analytics where accuracy is not critical.  
- **Read Committed** → Most common, balances consistency and performance (e.g., general OLTP apps).  
- **Repeatable Read** → Useful in banking to avoid balance mismatches during long-running transactions.  
- **Serializable** → Critical systems like stock trading or ticket booking where absolute correctness is required.  

---

## Interview Traps (Theory)
- Assuming all databases support all levels in the same way (implementations differ).  
- Forgetting **phantom reads** are still possible under Repeatable Read (only Serializable prevents them).  
- Mixing up **Read Committed** and **Repeatable Read**.  
- Assuming Serializable always locks entire tables (some engines use MVCC instead).  

---

## Code Examples (All together)

```sql
/* ---------- 1) Set Isolation Level ----------
   Set the isolation level before starting a transaction.
*/
SET TRANSACTION ISOLATION LEVEL READ COMMITTED;
BEGIN;
SELECT * FROM accounts WHERE balance > 1000;
COMMIT;

/* ---------- 2) Read Uncommitted ----------
   Transaction can see uncommitted data (dirty read possible).
*/
SET TRANSACTION ISOLATION LEVEL READ UNCOMMITTED;
BEGIN;
SELECT * FROM orders;
COMMIT;

/* ---------- 3) Read Committed ----------
   Prevents dirty reads but allows non-repeatable reads.
*/
SET TRANSACTION ISOLATION LEVEL READ COMMITTED;
BEGIN;
SELECT balance FROM accounts WHERE id = 1; -- Suppose it returns 500
-- Another transaction updates balance = 1000 and commits
SELECT balance FROM accounts WHERE id = 1; -- Now returns 1000
COMMIT;

/* ---------- 4) Repeatable Read ----------
   Prevents dirty and non-repeatable reads, but phantom reads still possible.
*/
SET TRANSACTION ISOLATION LEVEL REPEATABLE READ;
BEGIN;
SELECT balance FROM accounts WHERE id = 1; -- Suppose it returns 500
-- Another transaction updates balance, but this transaction won't see the change
SELECT balance FROM accounts WHERE id = 1; -- Still 500
COMMIT;

/* ---------- 5) Serializable ----------
   Prevents dirty, non-repeatable, and phantom reads. Highest isolation.
*/
SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;
BEGIN;
SELECT COUNT(*) FROM orders WHERE amount > 100;
-- Another transaction cannot insert new matching rows until this transaction ends
COMMIT;

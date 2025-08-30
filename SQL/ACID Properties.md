# ACID Properties in SQL

## Concept
ACID stands for **Atomicity, Consistency, Isolation, Durability**. These are the fundamental guarantees that make database transactions reliable.

- **Atomicity** → A transaction is all-or-nothing. Either every operation succeeds, or none are applied.  
- **Consistency** → A transaction moves the database from one valid state to another, enforcing integrity constraints.  
- **Isolation** → Concurrent transactions should not interfere; each transaction behaves as if it ran alone.  
- **Durability** → Once a transaction is committed, its effects remain permanent even after crashes or power loss.

---

## Key Points
- Maintains **data integrity** in concurrent, multi-user environments.  
- Without ACID → risks like **lost updates, dirty reads, phantom reads, inconsistent states**.  
- Database engines implement ACID via **write-ahead logs, locks, and MVCC (multi-version concurrency control)**.  
- Strong ACID guarantees may come at the cost of **performance**.

---

## Real-World Use Cases
- **Banking**: Transfer funds between two accounts → debit + credit must both succeed.  
- **E-commerce**: Order placement + inventory reduction must remain consistent.  
- **Ticket booking**: Isolation ensures no two users book the same seat.  
- **Crash recovery**: Durability guarantees committed transactions persist.

---

## Interview Traps
- Mixing up **Atomicity** (all-or-nothing) with **Isolation** (independent execution).  
- Assuming every database is strictly ACID → many NoSQL systems relax it.  
- Forgetting that **isolation levels** balance integrity vs performance.  
- Believing ACID automatically improves speed → in reality, stricter ACID can slow throughput.

---

## Code Examples

### Example 1: Atomicity (Bank Transfer)
```sql
BEGIN;

UPDATE accounts SET balance = balance - 500 WHERE id = 1;
UPDATE accounts SET balance = balance + 500 WHERE id = 2;

COMMIT; -- both succeed or rollback
```

### Example 2: Rollback (Failure → Atomicity Preserved)
```sql
BEGIN;

UPDATE accounts SET balance = balance - 500 WHERE id = 1;
-- Suppose system crashes or next query fails
UPDATE accounts SET balance = balance + 500 WHERE id = 999; -- invalid ID

ROLLBACK; -- undoes first deduction

```


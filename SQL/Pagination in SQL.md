/Interview Prep/SQL/Pagination in SQL.md

# Pagination in SQL (OFFSET/LIMIT vs Seek Method)

## Concept
Pagination is the process of retrieving a subset of rows (a "page") from a larger result set.  
It is commonly used in applications to display results page by page instead of loading everything at once.

- **OFFSET/LIMIT** → Skip a number of rows, then return the next N rows.  
- **Seek Method (Keyset Pagination)** → Uses a WHERE clause with the last-seen key to fetch the next set of rows.  

---

## Key Points (Theory)
- **OFFSET/LIMIT** is simple but inefficient for large page numbers (DB must scan & skip many rows).  
- **Seek Method** is faster for large datasets since it uses indexed lookups rather than skipping rows.  
- Seek requires a **stable sort key** (e.g., `id`, `created_at`).  
- OFFSET pagination is better when users can jump to arbitrary pages; Seek is better for infinite scrolling.  
- Proper indexing on the sort key is critical for performance.  

---

## Real-World Use Cases (Theory)
- **E-commerce**: Showing 20 products per page.  
- **Social Media Feeds**: Infinite scroll using seek method.  
- **Admin dashboards**: Paginating logs, users, or analytics results.  
- **APIs**: Returning results in chunks to prevent overload.  

---

## Interview Traps (Theory)
- Thinking OFFSET is efficient at high page numbers (it degrades badly).  
- Forgetting Seek pagination requires ordering by a unique key.  
- Assuming Seek works well for arbitrary page jumps (it does not).  
- Ignoring the need for indexes when paginating large tables.  

---

## Code Examples (All together)

```sql
/* ---------- 1) OFFSET + LIMIT ----------
   Get page 3 of results (rows 21–30).
*/
SELECT * 
FROM Products
ORDER BY ProductID
LIMIT 10 OFFSET 20;

/* ---------- 2) OFFSET Performance Issue ----------
   Page 1000 (rows 9991–10000) → DB still scans 10,000 rows.
*/
SELECT * 
FROM Products
ORDER BY ProductID
LIMIT 10 OFFSET 9990;

/* ---------- 3) Seek Method (Keyset Pagination) ----------
   Get the next 10 rows after ProductID = 20.
*/
SELECT * 
FROM Products
WHERE ProductID > 20
ORDER BY ProductID
LIMIT 10;

/* ---------- 4) Seek with Timestamps ----------
   Get next posts after a given created_at timestamp.
*/
SELECT * 
FROM Posts
WHERE CreatedAt < '2025-08-20 12:00:00'
ORDER BY CreatedAt DESC
LIMIT 10;

/* ---------- 5) Seek with Composite Key ----------
   If multiple rows have the same CreatedAt, use (CreatedAt, ID).
*/
SELECT * 
FROM Posts
WHERE (CreatedAt, ID) < ('2025-08-20 12:00:00', 1500)
ORDER BY CreatedAt DESC, ID DESC
LIMIT 10;

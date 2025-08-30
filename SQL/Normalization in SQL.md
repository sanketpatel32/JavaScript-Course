# Normalization in SQL

## 🔹 Concept
**Normalization** is the process of organizing data in a database to reduce **redundancy** (duplicate data) and improve **data integrity**.  
It involves splitting large, unstructured tables into smaller, related ones.

---

## 🔹 Why Normalize?
- Avoid redundant data storage.  
- Ensure data consistency (update in one place only).  
- Save storage and reduce anomalies.  
- Improve query efficiency in many cases.  

---

## 🔹 Normal Forms
### 1NF (First Normal Form)
- Each cell has **atomic values** (no arrays, no repeating groups).  
- Each row is unique.  

✅ Example (Bad → Good):  
Bad table:  
| user_id | name  | phones           |  
|---------|-------|------------------|  
| 1       | Alice | 123, 456         |  

Normalized (1NF):  
| user_id | name  | phone |  
|---------|-------|-------|  
| 1       | Alice | 123   |  
| 1       | Alice | 456   |  

---

### 2NF (Second Normal Form)
- Must already be in 1NF.  
- Every **non-key column** must depend on the **whole primary key**, not part of it.  
(Applies when you have composite keys.)  

✅ Example:  
Bad table:  
| order_id | product_id | product_name |  
Primary Key = (order_id, product_id)  

Problem: `product_name` depends only on `product_id`, not the whole key.  

Fix: Split into:  
- Orders(order_id, …)  
- Products(product_id, product_name)  
- OrderDetails(order_id, product_id, qty)  

---

### 3NF (Third Normal Form)
- Must already be in 2NF.  
- **No transitive dependencies** → non-key columns should not depend on other non-key columns.  

✅ Example:  
Bad table:  
| student_id | student_name | dept_id | dept_name |  

Problem: `dept_name` depends on `dept_id`, not `student_id`.  

Fix: Split into:  
- Students(student_id, student_name, dept_id)  
- Departments(dept_id, dept_name)  

---

## 🔹 Real-World Use Cases
- Banking systems (avoid inconsistencies in account balances).  
- E-commerce (products, categories, orders separated).  
- University databases (students, courses, enrollments).  

---

## 🔹 Interview Traps
- ❌ Confusing 1NF (atomic values) with 2NF (full key dependency).  
- ❌ Forgetting that normalization can **hurt performance** in read-heavy systems (too many joins).  
- ❌ Thinking 3NF is always enough — higher normal forms exist (BCNF, 4NF), but rarely asked in interviews.  
- ❌ Not recognizing when **denormalization** is better (analytics, caching).  

---

## 🔹 Example SQL Implementation
```sql
-- Bad table (not normalized)
CREATE TABLE orders (
  order_id INT,
  product_id INT,
  product_name VARCHAR(100),
  PRIMARY KEY (order_id, product_id)
);

-- Normalized into separate tables
CREATE TABLE products (
  product_id INT PRIMARY KEY,
  product_name VARCHAR(100)
);

CREATE TABLE orders (
  order_id INT PRIMARY KEY,
  order_date DATE
);

CREATE TABLE order_items (
  order_id INT,
  product_id INT,
  qty INT,
  PRIMARY KEY (order_id, product_id),
  FOREIGN KEY (order_id) REFERENCES orders(order_id),
  FOREIGN KEY (product_id) REFERENCES products(product_id)
);

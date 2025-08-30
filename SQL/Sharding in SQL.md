# Sharding in SQL (When to Use, Pros/Cons)

## Concept
**Sharding** is a database partitioning technique where a large dataset is split into smaller, more manageable pieces called **shards**, each stored on a separate database server.  
Each shard holds a portion of the data, typically based on a **shard key** (e.g., user_id, region).

- Horizontal partitioning → rows are distributed across shards.  
- Shards are usually independent but collectively form the full dataset.  

---

## Key Points (Theory)
- Sharding improves **scalability** by distributing load across multiple servers.  
- Reduces single-node storage and query bottlenecks.  
- Requires choosing a **good shard key** that evenly distributes data and queries.  
- Queries involving multiple shards (cross-shard queries) are expensive.  
- Adds operational complexity: re-sharding, balancing, failover.  
- Common shard keys: user_id, customer_id, geo-region, hash-based keys.  

---

## Real-World Use Cases (Theory)
- **Social media**: Distribute users across shards to handle billions of profiles.  
- **E-commerce**: Partition orders by region or customer ID.  
- **Multitenant SaaS**: Each client/tenant stored in a separate shard.  
- **Large-scale logging/analytics**: Shard logs by time or hash to spread load.  

---

## Pros (Theory)
- Improves **horizontal scalability** → handle more data by adding servers.  
- Reduces load on a single DB server.  
- Enables geo-distribution (data closer to users).  
- Supports high write throughput.  

## Cons (Theory)
- **Cross-shard joins** and aggregations are hard.  
- Shard rebalancing (moving data when shards fill unevenly) is complex.  
- Increases operational complexity (routing, failover, backups).  
- Requires app logic or middleware to determine correct shard.  

---

## Interview Traps (Theory)
- Choosing a **bad shard key** (e.g., sequential IDs → hotspot on one shard).  
- Assuming sharding is always necessary (only for very large datasets).  
- Forgetting that **transactions across shards** are hard to implement.  
- Overlooking simpler scaling techniques (indexes, replication, caching) before sharding.  

---

## Code Examples (All together)

```sql
/* ---------- 1) Logical Example of Sharding ----------
   Suppose we shard Users table across 2 DB servers:
   - Shard 1 → user_id 1–1000000
   - Shard 2 → user_id 1000001–2000000
*/

/* Shard 1 */
CREATE TABLE Users_1 (
  UserID INT PRIMARY KEY,
  Name VARCHAR(100),
  Region VARCHAR(50)
);

/* Shard 2 */
CREATE TABLE Users_2 (
  UserID INT PRIMARY KEY,
  Name VARCHAR(100),
  Region VARCHAR(50)
);

/* ---------- 2) Query Routing (App Layer Pseudocode) ----------
   In reality, the application decides which shard to query.
*/
-- Pseudocode
IF user_id <= 1000000 THEN
   QUERY Shard1.Users_1
ELSE
   QUERY Shard2.Users_2
END IF;

/* ---------- 3) Hash-based Sharding ----------
   Distribute rows based on a hash function.
   Example: user_id % 4 → determines shard number.
*/
-- Shard key routing
ShardNumber = user_id % 4;

/* ---------- 4) Problem: Cross-Shard Query ----------
   Get total number of users across all shards:
*/
-- Run on each shard separately
SELECT COUNT(*) FROM Users_1;
SELECT COUNT(*) FROM Users_2;

-- Aggregate in application/middleware:
Total = Count(Shard1) + Count(Shard2);

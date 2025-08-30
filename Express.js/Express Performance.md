# Express Performance Optimization

## 🔹 Concept
Performance in Express apps comes down to **reducing response times**, **optimizing resource usage**, and **scaling efficiently**.  
You optimize at three levels: **middleware**, **database**, and **infrastructure**.

---

## 🔹 Key Points
### Middleware/Server-Level
- Use `compression` → Gzip responses to reduce size.  
- Use caching (`etag`, Redis, in-memory).  
- Limit body size (`express.json({ limit })`).  
- Avoid unnecessary global middleware → attach per-route.  

### Database-Level
- Implement **pagination** (never fetch all rows).  
- Use **indexes** for frequent queries.  
- Cache results of expensive queries (Redis).  
- Avoid N+1 queries with joins or batching.  

### Scaling/Infra
- Use **clustering** (Node Cluster module, PM2).  
- Load balance across instances.  
- Use reverse proxy (Nginx).  
- Profile app with `clinic`, `0x`, or Chrome DevTools.  

---

## 🔹 Real-World Use Cases
- API response caching for public endpoints (e.g., product listings).  
- Paginated queries for dashboards.  
- Using Redis cache for user sessions or repeated queries.  
- Compressing JSON/HTML responses in production.  

---

## 🔹 Interview Traps
- ❌ Returning **all data at once** instead of paginating.  
- ❌ Forgetting compression → larger payloads hurt performance.  
- ❌ Overusing `console.log` in production (sync I/O slows app).  
- ❌ Not handling backpressure when streaming large files.  

---

## 🔹 Code Examples
```js
// Install: npm i compression apicache
const express = require("express");
const compression = require("compression");
const apicache = require("apicache");

const app = express();

// Gzip compression
app.use(compression());

// Caching with apicache
let cache = apicache.middleware;
app.get("/products", cache("5 minutes"), (req, res) => {
  res.json({ products: ["Book", "Laptop", "Phone"] });
});

// Pagination example
app.get("/items", (req, res) => {
  const page = parseInt(req.query.page) || 1;
  const limit = 10;
  const start = (page - 1) * limit;
  const end = page * limit;

  const items = Array.from({ length: 100 }, (_, i) => `Item ${i + 1}`);
  res.json({ page, results: items.slice(start, end) });
});

app.listen(3000, () => console.log("Optimized server running on 3000"));

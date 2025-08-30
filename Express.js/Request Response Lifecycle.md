# Request-Response Lifecycle in Express.js

## 🔹 Concept
The **request-response lifecycle** is the journey of an HTTP request through your Express app until a response is sent.  
It follows the **middleware chain**: each middleware/route handler can modify the request, stop it, or pass it along using `next()`.

---

## 🔹 Key Points
### The Flow
1. **Incoming HTTP Request** → handled by Node’s `http` module.  
2. Express **parses request** and passes it through middleware.  
3. Middleware may:
   - Log the request.
   - Authenticate the user.
   - Parse body data (`req.body`).
   - Attach query/params.  
4. The request reaches a **route handler**, which generates a response.  
5. The response is sent back via `res.send`, `res.json`, `res.status`, etc.  
6. If an error occurs → forwarded to error-handling middleware.  

---

## 🔹 Request Object (`req`)
- `req.query` → query params (e.g., `/users?age=20`).  
- `req.params` → route params (e.g., `/users/:id`).  
- `req.body` → parsed body (requires middleware like `express.json()`).  
- `req.headers` → request headers.  
- `req.method`, `req.url`, `req.path`.  

---

## 🔹 Response Object (`res`)
- `res.send()` → send plain text, HTML, or buffer.  
- `res.json()` → send JSON (auto sets content-type).  
- `res.status(code)` → set HTTP status.  
- `res.redirect(url)` → redirect to another route.  
- `res.end()` → end response without data.  

---

## 🔹 Real-World Use Cases
- `req.query` for filters in APIs (`/products?category=books`).  
- `req.params` for RESTful IDs (`/users/123`).  
- `req.body` for POST/PUT requests (form submissions, JSON payloads).  
- `res.json()` for API responses.  

---

## 🔹 Interview Traps
- ❌ Forgetting to use `express.json()` before accessing `req.body`.  
- ❌ Calling `res.send()` multiple times (response already ended).  
- ❌ Mixing `res.json()` and `res.send()` — pick one.  
- ❌ Assuming `req.query` and `req.params` are interchangeable.  

---

## 🔹 Code Examples
```js
const express = require("express");
const app = express();

// Middleware to parse JSON
app.use(express.json());

// Query params
app.get("/search", (req, res) => {
  res.json({ query: req.query });
});

// Route params
app.get("/users/:id", (req, res) => {
  res.json({ userId: req.params.id });
});

// Body
app.post("/users", (req, res) => {
  res.json({ newUser: req.body });
});

// Headers
app.get("/headers", (req, res) => {
  res.json({ headers: req.headers });
});

// Sending response
app.get("/", (req, res) => {
  res.status(200).send("Hello World");
});
```

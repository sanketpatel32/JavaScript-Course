# Async Error Handling in Express.js

## 🔹 Concept
- Express does not automatically catch errors thrown inside `async/await` route handlers.  
- If an async function throws an error without a `try/catch`, the process can crash.  
- To fix this, we wrap async route handlers and forward errors to Express’s **error-handling middleware** using `next(err)`.

---

## 🔹 Key Points
- Always wrap `async` route handlers to catch errors.  
- Common patterns:
  - **Manual try/catch** inside every route.  
  - **Wrapper function** that catches and forwards errors.  
  - **Third-party libraries** like `express-async-errors`.  
- Centralized error handling improves maintainability.  

---

## 🔹 Real-World Use Cases
- Database query failures (e.g., `await db.find()` fails).  
- External API calls (e.g., `await fetch()` rejects).  
- Authentication/authorization checks.  

---

## 🔹 Interview Traps
- ❌ Assuming Express automatically catches async errors.  
- ❌ Forgetting to call `next(err)` → error middleware won’t run.  
- ❌ Logging raw errors with stack traces in production.  

---

## 🔹 Code Examples
```js
const express = require("express");
const app = express();

// Manual try/catch
app.get("/manual", async (req, res, next) => {
  try {
    throw new Error("Manual async error!");
  } catch (err) {
    next(err); // forwards to error handler
  }
});
```

```js
// Wrapper function for async routes
const asyncHandler = (fn) => (req, res, next) => {
  Promise.resolve(fn(req, res, next)).catch(next);
};

// Using wrapper
app.get("/wrapped", asyncHandler(async (req, res) => {
  const data = await Promise.reject("DB failed");
  res.json({ data });
}));
```

```js
// Error handling middleware
app.use((err, req, res, next) => {
  console.error("Error:", err);
  res.status(500).json({ error: "Internal Server Error" });
});
```

```js
// Using express-async-errors (third-party)
require("express-async-errors");

app.get("/lib", async (req, res) => {
  throw new Error("Caught automatically by library");
});
```

```js
```

# Error Handling Middleware in Express.js

## 🔹 Concept
- Error-handling middleware in Express is **a special type of middleware** defined with **four arguments**:  
  `(err, req, res, next)`  
- Express treats it differently from normal middleware: it only runs when an error is passed via `next(err)` or when an error is thrown inside async code.  

---

## 🔹 Key Points
- Must always be the **last middleware** in the chain.  
- Handles both **sync** and **async errors**.  
- Without error middleware, unhandled errors may crash the server or return generic responses.  
- Good error handling improves security (don’t expose stack traces to clients).  

---

## 🔹 Real-World Use Cases
- Logging errors to a file/monitoring system.  
- Sending consistent error responses (JSON format).  
- Hiding sensitive stack traces in production.  
- Catching async validation or DB errors.  

---

## 🔹 Interview Traps
- ❌ Forgetting the **4th argument (`err`)** → Express won’t treat it as error middleware.  
- ❌ Not calling `next(err)` → error won’t reach the handler.  
- ❌ Throwing inside async functions without try/catch → requires wrapper or will crash app.  
- ❌ Returning stack traces in production → security risk.  

---

## 🔹 Code Examples
```js
const express = require("express");
const app = express();

// Route that throws error
app.get("/fail", (req, res, next) => {
  try {
    throw new Error("Something went wrong!");
  } catch (err) {
    next(err); // pass to error middleware
  }
});

// Async error handling
app.get("/async-fail", async (req, res, next) => {
  try {
    throw new Error("Async error!");
  } catch (err) {
    next(err);
  }
});

// Error handling middleware (must be last)
app.use((err, req, res, next) => {
  console.error("Error:", err.message);
  res.status(500).json({ error: "Internal Server Error" });
});

app.listen(3000, () => console.log("Server running on port 3000"));
```

```js
// Advanced: centralized error handler
function errorHandler(err, req, res, next) {
  console.error(err.stack);

  const status = err.status || 500;
  const message = err.message || "Something broke!";

  res.status(status).json({ error: message });
}

app.use(errorHandler);
```


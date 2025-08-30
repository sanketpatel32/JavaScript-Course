# Middleware in Express.js

## 🔹 Concept
- Middleware in Express are **functions that run between the request and the response**.  
- Each middleware has access to `req`, `res`, and `next`.  
- Middleware can modify the request, send a response, or pass control to the next function.  

---

## 🔹 Key Points
### Types of Middleware
1. **Application-level middleware** → bound to app using `app.use()` or `app.METHOD()`.  
2. **Router-level middleware** → bound to an instance of `express.Router()`.  
3. **Built-in middleware**:
   - `express.json()` → parse JSON body.  
   - `express.urlencoded()` → parse form data.  
   - `express.static()` → serve static files.  
4. **Third-party middleware**:
   - `morgan` → logging.  
   - `helmet` → security headers.  
   - `cors` → enable cross-origin requests.  
5. **Error-handling middleware** → defined with 4 args `(err, req, res, next)`.  

---

## 🔹 Real-World Use Cases
- Logging requests (`morgan`).  
- Authentication/authorization middleware.  
- Validating request body before hitting controllers.  
- Serving static files (images, CSS, JS).  
- Handling errors gracefully.  

---

## 🔹 Interview Traps
- ❌ Forgetting to call `next()` → request hangs.  
- ❌ Misplacing error-handling middleware (must be last in chain).  
- ❌ Thinking built-in `express.json()` parses all data — it only parses `application/json`.  
- ❌ Using middleware globally when it should be route-specific (hurts performance).  

---

## 🔹 Code Examples
```js
const express = require("express");
const app = express();

// Built-in middleware
app.use(express.json());

// Application-level middleware
app.use((req, res, next) => {
  console.log(`${req.method} ${req.url}`);
  next();
});

// Router-level middleware
const router = express.Router();
router.use((req, res, next) => {
  console.log("Router-level middleware");
  next();
});
router.get("/hello", (req, res) => res.send("Hello from router!"));
app.use("/api", router);

// Third-party middleware
const morgan = require("morgan");
app.use(morgan("dev"));

// Error-handling middleware
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).send("Something broke!");
});

app.listen(3000, () => console.log("Server running on port 3000"));


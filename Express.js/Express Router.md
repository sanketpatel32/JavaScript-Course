# Express Router

## 🔹 Concept
- `express.Router()` allows you to create **modular, mountable route handlers**.  
- Instead of putting all routes in one file, you can split them by feature (users, auth, products).  
- Each router is like a mini Express app, with its own middleware and routes.  

---

## 🔹 Key Points
- Define routes in a separate file, then `module.exports = router`.  
- Mount router in the main app with `app.use("/path", router)`.  
- Supports route parameters, middleware, and nested routers.  
- Helps keep large applications organized.  

---

## 🔹 Real-World Use Cases
- Separate **user routes** (`/users`), **auth routes** (`/auth`), **product routes** (`/products`).  
- Applying middleware only to specific groups of routes (e.g., auth check only for `/api/private`).  
- Reusable modules (mounting routers inside larger apps).  

---

## 🔹 Interview Traps
- ❌ Forgetting to export the router (`module.exports = router`).  
- ❌ Using absolute paths inside routers → better to use relative (`router.get("/")`).  
- ❌ Not applying middleware correctly (must attach to router, not app, if scoped).  

---

## 🔹 Code Examples
```js
// userRoutes.js
const express = require("express");
const router = express.Router();

// Middleware for this router
router.use((req, res, next) => {
  console.log("User route hit:", req.method, req.url);
  next();
});

// Routes
router.get("/", (req, res) => res.send("Get all users"));
router.get("/:id", (req, res) => res.send(`Get user ${req.params.id}`));
router.post("/", (req, res) => res.send("Create user"));

module.exports = router;
```

```js
// app.js
const express = require("express");
const app = express();
const userRoutes = require("./userRoutes");

// Mount router at /users
app.use("/users", userRoutes);

app.listen(3000, () => console.log("Server running on 3000"));

```

```js
// Example: nested routers
const adminRouter = express.Router();
adminRouter.get("/dashboard", (req, res) => res.send("Admin Dashboard"));

// Mount inside main app
app.use("/admin", adminRouter);

```

```js
```

# What is Express.js

## 🔹 Concept
- **Express.js** is a lightweight, unopinionated web framework for Node.js.  
- It provides an easy way to build APIs and web servers using **middleware** and **routing**.  
- Built on top of Node’s `http` module, but adds abstraction and developer-friendly APIs.  

---

## 🔹 Key Points
- **Minimal**: doesn’t enforce project structure — you decide.  
- **Middleware-driven**: every request passes through middleware functions before response.  
- **Routing**: supports parameterized routes, route groups, modular routers.  
- **Extensible**: thousands of npm middleware packages (auth, logging, validation).  
- **Integrations**: works well with ORMs (Sequelize, Prisma), view engines (EJS, Handlebars).  

---

## 🔹 Real-World Use Cases
- REST APIs (CRUD apps).  
- Authentication systems (JWT, OAuth).  
- File upload services.  
- Web apps with templating engines.  
- API gateways in microservices.  

---

## 🔹 Interview Traps
- ❌ Thinking Express replaces Node → it runs *on top of* Node.  
- ❌ Forgetting Express is **unopinionated** → interviewer may ask about “best practices” (you must design structure).  
- ❌ Confusing middleware vs route handlers (all are functions, but middleware typically calls `next()`).  
- ❌ Not handling async errors properly (async/await needs error handling middleware).  

---

## 🔹 Code Examples
```js
const express = require("express");
const app = express();

// Middleware to parse JSON
app.use(express.json());

// Route handler
app.get("/", (req, res) => {
  res.send("Hello World!");
});

// Route with params
app.get("/user/:id", (req, res) => {
  res.json({ userId: req.params.id });
});

// POST route with body
app.post("/data", (req, res) => {
  res.json({ received: req.body });
});

// Start server
app.listen(3000, () => {
  console.log("Server running on port 3000");
});

# JWT Authentication in Express.js

## 🔹 Concept
- **JWT (JSON Web Token)** is a compact, URL-safe token used for authentication and authorization.  
- A JWT consists of **Header + Payload + Signature**.  
- Express apps commonly use JWTs for **stateless authentication** (no server-side sessions).  

---

## 🔹 Key Points
- Client logs in → server issues JWT signed with a secret key.  
- JWT is stored on client (localStorage, cookies, etc.).  
- Client sends JWT in `Authorization: Bearer <token>` header.  
- Server verifies token using the secret.  
- JWTs are **stateless** → server doesn’t need to store session info.  

### JWT Structure
- Header → algorithm & token type.  
- Payload → user claims (id, role, exp).  
- Signature → ensures integrity (signed with secret).  

---

## 🔹 Real-World Use Cases
- Protecting API routes (`/api/private`).  
- Role-based access (admin vs user).  
- Stateless authentication in microservices.  
- Mobile/web apps login.  

---

## 🔹 Interview Traps
- ❌ Storing JWT in **localStorage** → vulnerable to XSS (cookies with HttpOnly + Secure are safer).  
- ❌ Forgetting to set expiration (`exp`) → tokens live forever if not invalidated.  
- ❌ Confusing JWT with encryption → JWT is **signed**, not encrypted (payload is visible).  
- ❌ Forgetting to verify signature on protected routes.  

---

## 🔹 Code Examples
```js
// Install: npm install express jsonwebtoken bcryptjs
const express = require("express");
const jwt = require("jsonwebtoken");
const bcrypt = require("bcryptjs");
const app = express();

app.use(express.json());

const SECRET = "supersecret";

// Mock DB
const users = [];

// Register
app.post("/register", async (req, res) => {
  const { username, password } = req.body;
  const hashed = await bcrypt.hash(password, 10);
  users.push({ username, password: hashed });
  res.json({ message: "User registered" });
});

// Login
app.post("/login", async (req, res) => {
  const { username, password } = req.body;
  const user = users.find(u => u.username === username);
  if (!user) return res.status(400).json({ error: "User not found" });

  const valid = await bcrypt.compare(password, user.password);
  if (!valid) return res.status(401).json({ error: "Invalid credentials" });

  const token = jwt.sign({ username }, SECRET, { expiresIn: "1h" });
  res.json({ token });
});

// Middleware to protect routes
function authMiddleware(req, res, next) {
  const authHeader = req.headers["authorization"];
  if (!authHeader) return res.status(401).json({ error: "No token" });

  const token = authHeader.split(" ")[1];
  jwt.verify(token, SECRET, (err, user) => {
    if (err) return res.status(403).json({ error: "Invalid token" });
    req.user = user;
    next();
  });
}

// Protected route
app.get("/private", authMiddleware, (req, res) => {
  res.json({ message: `Welcome ${req.user.username}` });
});

app.listen(3000, () => console.log("Server running on 3000"));

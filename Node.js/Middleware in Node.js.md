# Middleware in Node.js (Core Concept)

## 🔹 Concept
- A **middleware** is any function that sits **between the request and the response**, performing operations like logging, validation, authentication, or error handling.  
- In plain Node.js (without Express), middleware is **just a function that takes `req`, `res`, and a `next` callback**.  

---

## 🔹 Key Points
- Middleware can be **chained** → each function decides whether to pass control to the next.  
- Common tasks:
  - Logging requests.  
  - Authentication & authorization.  
  - Parsing body data.  
  - Error handling.  
- Express.js builds its middleware system on top of this same idea.  

---

## 🔹 Real-World Use Cases
- Building your own mini-framework (like a simplified Express).  
- API security checks before handling logic.  
- Debugging with request/response logging.  

---

## 🔹 Interview Traps
- ❌ Forgetting to call `next()` → request hangs forever.  
- ❌ Confusing Node’s core HTTP API with Express — Node itself doesn’t provide middleware by default, you have to implement it.  
- ❌ Not handling errors → unhandled exceptions crash the server.  

---

## 🔹 Code Examples
```js
// Simple custom middleware system in plain Node.js
const http = require("http");

function logger(req, res, next) {
  console.log(`${req.method} ${req.url}`);
  next();
}

function auth(req, res, next) {
  if (req.url === "/secret") {
    res.writeHead(403);
    res.end("Forbidden");
  } else {
    next();
  }
}

function hello(req, res) {
  res.writeHead(200);
  res.end("Hello World");
}

// Middleware runner
function runMiddleware(req, res, middlewares) {
  let i = 0;
  function next() {
    const mw = middlewares[i++];
    if (mw) mw(req, res, next);
  }
  next();
}

const server = http.createServer((req, res) => {
  runMiddleware(req, res, [logger, auth, hello]);
});

server.listen(3000, () => console.log("Server on port 3000"));
```

```js
// Error handling middleware
function errorHandler(err, req, res, next) {
  console.error("Error:", err.message);
  res.writeHead(500);
  res.end("Internal Server Error");
}
```
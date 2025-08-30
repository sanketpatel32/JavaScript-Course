# HTTP Status Codes

## 🔹 Concept
HTTP status codes are **3-digit responses** from a server that indicate the outcome of a request.  
They are grouped by the first digit (1xx–5xx).

---

## 🔹 Key Points
### 1xx → Informational
- **100 Continue** → Request received, continue sending body.  
- **101 Switching Protocols** → Protocol upgrade (e.g., WebSocket).  

### 2xx → Success
- **200 OK** → Request succeeded.  
- **201 Created** → Resource successfully created (common in POST/PUT).  
- **204 No Content** → Request succeeded, no body returned.  

### 3xx → Redirection
- **301 Moved Permanently** → Resource moved (update your URL).  
- **302 Found** → Temporary redirect.  
- **304 Not Modified** → Resource not changed; use cached version.  

### 4xx → Client Errors
- **400 Bad Request** → Invalid request syntax/params.  
- **401 Unauthorized** → Authentication required or failed.  
- **403 Forbidden** → Authenticated, but not allowed to access resource.  
- **404 Not Found** → Resource doesn’t exist.  
- **409 Conflict** → Resource state conflict (e.g., duplicate record).  

### 5xx → Server Errors
- **500 Internal Server Error** → Generic server failure.  
- **502 Bad Gateway** → Invalid response from upstream server.  
- **503 Service Unavailable** → Server overloaded or under maintenance.  
- **504 Gateway Timeout** → Upstream server didn’t respond in time.  

---

## 🔹 Interview Traps
- ❌ Mixing up **401 vs 403** → 401 = unauthenticated, 403 = authenticated but not authorized.  
- ❌ Forgetting **201** is specifically for resource creation.  
- ❌ Thinking **500** always means backend crash — it could be misconfiguration.  
- ❌ Confusing **302** vs **307** → 302 may change HTTP method, 307 preserves it.  

---

## 🔹 Code Examples
```js
// Express example
app.post("/users", (req, res) => {
  // If success:
  res.status(201).json({ message: "User created" });

  // If invalid input:
  // res.status(400).json({ error: "Invalid data" });

  // If unauthorized:
  // res.status(401).json({ error: "Not authorized" });
});

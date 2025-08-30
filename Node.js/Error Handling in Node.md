# Error Handling in Node.js

## 🔹 Concept
Error handling in Node.js is tricky because it mixes **synchronous code**, **callbacks**, **promises/async-await**, and **event-driven errors**.  
The goal is to catch errors gracefully, avoid crashes, and return meaningful responses.

---

## 🔹 Key Points
### Synchronous Errors
- Handled with `try/catch`.
- Example: JSON parsing, invalid function calls.

### Asynchronous (Callback-style)
- Node.js follows **error-first callbacks**:  
  `(err, result) => { ... }`
- If `err` is truthy → handle it, else use `result`.

### Promises / Async-Await
- Use `.catch()` with promises.  
- Use `try/catch` inside `async` functions.  
- Unhandled promise rejections can crash the process in newer Node versions.

### EventEmitter Errors
- If an `error` event is emitted without a listener → process crashes.  
- Always listen for `"error"` events.

### Global Error Handlers
- `process.on("uncaughtException", cb)` → catches sync errors not handled.  
- `process.on("unhandledRejection", cb)` → catches rejected promises without `.catch()`.  
⚠️ Use for logging + graceful shutdown, not for recovery.

---

## 🔹 Real-World Use Cases
- Express error middleware to return `500 Internal Server Error`.  
- Database query failures (e.g., connection timeout).  
- File system operations (`fs.readFile`) with error-first callbacks.  
- Handling external API failures gracefully.  

---

## 🔹 Interview Traps
- ❌ Forgetting to handle `error` events in streams/EventEmitter.  
- ❌ Ignoring rejected promises — in Node 15+, this **crashes the process**.  
- ❌ Thinking `try/catch` works for async callbacks — it doesn’t (use error-first or async/await).  
- ❌ Relying only on global handlers — they’re for logging, not fixing errors.  

---

## 🔹 Code Examples
```js
// 1) Sync error handling
try {
  JSON.parse("{bad json}");
} catch (err) {
  console.error("Caught sync error:", err.message);
}
```

```js
// 2) Callback-style async error
const fs = require("fs");
fs.readFile("missing.txt", "utf8", (err, data) => {
  if (err) {
    console.error("Error reading file:", err.message);
    return;
  }
  console.log(data);
});

```


```js
// 3) Async/Await
async function fetchData() {
  try {
    throw new Error("DB connection failed");
  } catch (err) {
    console.error("Caught in async:", err.message);
  }
}
fetchData();

```


```js
// 4) EventEmitter error handling
const EventEmitter = require("events");
const emitter = new EventEmitter();

emitter.on("error", (err) => {
  console.error("Handled error:", err.message);
});

emitter.emit("error", new Error("Something broke"));

```

```js
// 5) Global error handling
process.on("uncaughtException", (err) => {
  console.error("Uncaught Exception:", err);
  process.exit(1);
});

process.on("unhandledRejection", (reason) => {
  console.error("Unhandled Rejection:", reason);
  process.exit(1);
});

```

```js

```
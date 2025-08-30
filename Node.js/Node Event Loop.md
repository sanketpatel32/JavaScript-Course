# Node.js Event Loop

## 🔹 Concept
Node.js is **single-threaded** but highly concurrent thanks to the **Event Loop**, powered by the **libuv** library.  
The Event Loop allows Node.js to perform **non-blocking I/O operations** by offloading tasks to the OS or thread pool.  

---

## 🔹 Key Points
- **Call Stack** → Executes JS code (synchronous tasks).  
- **Node APIs / libuv** → Handles async tasks (I/O, timers, networking, FS).  
- **Queues** → Tasks are queued and processed in order:
  - **Timers** → `setTimeout`, `setInterval`.  
  - **Pending Callbacks** → OS callbacks like TCP errors.  
  - **Idle, Prepare** → internal use (skip).  
  - **Poll Phase** → fetch new I/O events, execute callbacks.  
  - **Check Phase** → `setImmediate` callbacks.  
  - **Close Callbacks** → e.g., `socket.on("close")`.  
- **Microtask Queue** → `process.nextTick()` and resolved Promises run **before** the next phase.  

---

## 🔹 Real-World Use Case
- Explains how Node handles thousands of concurrent requests without threads per request.  
- Helps debug performance issues (why `process.nextTick` may starve the loop).  
- Understanding phases is key for designing efficient APIs/middleware.  

---

## 🔹 Interview Traps
- ❌ Thinking Node is multithreaded → the **event loop itself is single-threaded**, but libuv uses a **thread pool** for I/O.  
- ❌ Forgetting `process.nextTick` runs **before Promises**, making it higher priority.  
- ❌ Assuming timers (`setTimeout(fn, 0)`) run instantly → they wait until the next **timers phase**.  
- ❌ Confusing `setImmediate` vs `setTimeout(0)` → order differs depending on phase.  

---

## 🔹 Code Examples
```js
console.log("A");

setTimeout(() => console.log("B (timeout)"), 0);
setImmediate(() => console.log("C (immediate)"));

Promise.resolve().then(() => console.log("D (promise)"));

process.nextTick(() => console.log("E (nextTick)"));

console.log("F");

// Order: A, F, E, D, B/C (timing dependent)
```

```js
// Demonstrating setImmediate vs setTimeout
setTimeout(() => console.log("timeout"), 0);
setImmediate(() => console.log("immediate"));
// Order may vary: depends on poll phase timing

```

```js
// nextTick starvation
function repeat() {
  process.nextTick(repeat); // never yields to event loop
}
repeat(); // blocks forever

```

```js

```
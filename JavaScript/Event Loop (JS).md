# JavaScript Event Loop

## 🔹 Concept
The **Event Loop** is the mechanism that allows JavaScript (which is single-threaded) to handle asynchronous operations without blocking.  
It works by coordinating the **Call Stack**, **Web APIs**, **Callback Queue (Macrotask Queue)**, and **Microtask Queue**.  

---

## 🔹 Key Points
- **Call Stack** → executes synchronous code, one frame at a time.  
- **Web APIs** → handle async tasks like `setTimeout`, `fetch`, DOM events.  
- **Callback Queue (Macrotask Queue)** → holds tasks like `setTimeout`, `setInterval`, I/O callbacks.  
- **Microtask Queue** → holds Promises (`.then/.catch/.finally`) and `queueMicrotask`.  
- **Priority** → Event loop clears the Call Stack → runs all Microtasks → then moves to the Callback Queue.  
- This is why Promise callbacks run before setTimeout, even with `0` delay.  

---

## 🔹 Real-World Use Case
- Explains why async code (like DB queries or API calls) doesn’t block other requests in Node.js.  
- Important for debugging race conditions, UI rendering order in browsers, and request handling order in backend apps.  

---

## 🔹 Interview Traps
- ❌ Believing setTimeout(0) runs immediately → it runs after the current stack + microtasks are done.  
- ❌ Confusing synchronous vs async execution order.  
- ❌ Forgetting that Promises always go into the microtask queue, ahead of macrotasks.  
- ❌ Assuming Node.js and browser event loops are identical — Node has extra queues (e.g., `process.nextTick`).  

---

## 🔹 Code Examples
```js
console.log("A");

setTimeout(() => console.log("B (macrotask)"), 0);

Promise.resolve().then(() => console.log("C (microtask)"));

console.log("D");

// Execution order: A, D, C, B
```
`
```js
// Node.js specific: process.nextTick
console.log("start");

process.nextTick(() => console.log("nextTick")); // microtask (runs before Promises)
Promise.resolve().then(() => console.log("promise"));

console.log("end");

// Order: start, end, nextTick, promise

```


```js
// Nested async example
setTimeout(() => {
  console.log("timeout 1");
  Promise.resolve().then(() => console.log("promise inside timeout"));
}, 0);

// Order: timeout 1, then promise inside timeout

```


```js
```

```js
```

```js
```

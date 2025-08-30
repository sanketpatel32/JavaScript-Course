# Events & EventEmitter in Node.js

## 🔹 Concept
Node.js is built on an **event-driven architecture**.  
The `events` module provides the **EventEmitter** class for handling custom events.  
Many built-in modules (e.g., `http`, `fs`, `net`) extend EventEmitter to handle events like `request`, `close`, `data`, etc.

---

## 🔹 Key Points
- `emitter.on(event, listener)` → subscribe to an event.  
- `emitter.emit(event, ...args)` → trigger event.  
- `emitter.once(event, listener)` → subscribe for one-time execution.  
- `emitter.removeListener(event, listener)` or `emitter.removeAllListeners(event)` → cleanup listeners.  
- EventEmitter runs **synchronously by default** (all listeners execute immediately when `emit` is called).  

---

## 🔹 Real-World Use Cases
- Express.js request/response cycle uses EventEmitter under the hood.  
- Streams (`fs.createReadStream`) emit `data`, `end`, `error`.  
- WebSocket/chat apps → messages emitted as events.  
- Custom logging & monitoring systems.  

---

## 🔹 Interview Traps
- ❌ Forgetting EventEmitter is **synchronous** unless you defer with `setImmediate` or `process.nextTick`.  
- ❌ Not handling `error` events — if emitted without a listener, the process **crashes**.  
- ❌ Memory leaks by adding too many listeners and never removing them.  
- ❌ Confusing EventEmitter events with DOM/browser events (different APIs).  

---

## 🔹 Code Examples
```js
// 1) Basic usage
const EventEmitter = require("events");
const emitter = new EventEmitter();

emitter.on("greet", (name) => {
  console.log("Hello", name);
});

emitter.emit("greet", "Alice"); 
// Output: Hello Alice
```

```js
// 2) once (runs only once)
emitter.once("hi", () => console.log("Hi there!"));
emitter.emit("hi"); // Hi there!
emitter.emit("hi"); // ignored

```


```js
// 3) Removing listeners
function logMessage(msg) {
  console.log("Message:", msg);
}
emitter.on("msg", logMessage);

emitter.emit("msg", "First call"); // prints
emitter.removeListener("msg", logMessage);
emitter.emit("msg", "Second call"); // nothing

```


```js
// 4) Error handling (must add listener)
const emitter2 = new EventEmitter();
emitter2.on("error", (err) => {
  console.error("Handled error:", err.message);
});
emitter2.emit("error", new Error("Something went wrong"));

```

```js
// 5) Real-world: HTTP server events
const http = require("http");
const server = http.createServer((req, res) => {
  res.end("Hello World");
});

server.on("request", (req, res) => {
  console.log("Request received:", req.url);
});

server.listen(3000, () => console.log("Server running on port 3000"));

```

```js

```
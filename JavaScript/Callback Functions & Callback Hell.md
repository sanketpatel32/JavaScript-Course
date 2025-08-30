# Callback Functions & Callback Hell

## 🔹 Concept
- A **callback function** is a function passed as an argument to another function, to be executed later.  
- They are fundamental to JavaScript’s asynchronous behavior (e.g., file reading, network requests, event listeners).  
- **Callback Hell** (aka "Pyramid of Doom") happens when callbacks are nested inside other callbacks, making code messy, hard to read, and difficult to debug.  

---

## 🔹 Key Points
- Callbacks are used in **asynchronous APIs** (e.g., `fs.readFile`, `setTimeout`).  
- Nested callbacks → readability and maintainability issues.  
- Callback Hell leads to:  
  - Deeply nested code structure.  
  - Harder error handling.  
  - Difficult debugging.  
- Promises and `async/await` solve Callback Hell.  

---

## 🔹 Interview Traps
- ❌ Forgetting to handle **errors** in callbacks (Node.js convention: `callback(err, result)`).  
- ❌ Confusing synchronous vs asynchronous callbacks (e.g., `forEach` vs `setTimeout`).  
- ❌ Thinking “callbacks are bad” — they aren’t; the issue is uncontrolled nesting.  

---

## 🔹 Code Examples
```js
// Basic callback
function greet(name, callback) {
  console.log("Hello, " + name);
  callback();
}

greet("Alice", () => {
  console.log("Greeting complete!");
});
```


```js
// Callback Hell example
doSomething((result1) => {
  doSomethingElse(result1, (result2) => {
    doThirdThing(result2, (result3) => {
      console.log("Final result:", result3);
    });
  });
});

```

```js
// Node.js style callback (error-first)
const fs = require("fs");
fs.readFile("file.txt", "utf8", (err, data) => {
  if (err) {
    console.error("Error reading file:", err);
    return;
  }
  console.log("File content:", data);
});

```

```js
// Solution with Promises
doSomething()
  .then(result1 => doSomethingElse(result1))
  .then(result2 => doThirdThing(result2))
  .then(result3 => console.log("Final result:", result3))
  .catch(err => console.error(err));

```

```js
// Solution with Async/Await
async function runTasks() {
  try {
    const r1 = await doSomething();
    const r2 = await doSomethingElse(r1);
    const r3 = await doThirdThing(r2);
    console.log("Final result:", r3);
  } catch (err) {
    console.error(err);
  }
}
runTasks();

```

# Async / Await

## 🔹 Concept
- **async/await** is syntactic sugar built on top of Promises.  
- An `async` function always returns a Promise.  
- The `await` keyword pauses execution until a Promise settles (fulfilled or rejected).  

---

## 🔹 Key Points
- `await` can only be used inside `async` functions (or at top-level in modern runtimes).  
- Sequential execution: each `await` waits for the previous one.  
- Parallel execution: use `Promise.all` if tasks don’t depend on each other.  
- Errors should be caught with `try/catch`.  
- Async functions always return a Promise, even if returning a plain value.  

---

## 🔹 Limitations
- `await` blocks execution **within its function**, but not the whole program (event loop keeps running).  
- Using multiple `await`s back-to-back = sequential → can hurt performance if tasks are independent.  
- Doesn’t cancel Promises → if you `await` a fetch and abort halfway, the fetch still runs unless you explicitly use `AbortController`.  
- Error handling must be explicit (`try/catch`) or bubble up.  

---

## 🔹 Interview Traps
- ❌ Forgetting that `async` always wraps return value in a Promise.  
- ❌ Mixing `then` and `await` in the same chain (code smells, confusing flow).  
- ❌ Using `await` inside `forEach` → doesn’t work as expected, use `for...of`.  
- ❌ Thinking `await` blocks the entire thread — it only pauses the async function.  

---

## 🔹 Code Examples
```js
// 1) async function always returns a Promise
async function greet() {
  return "Hello!";
}
greet().then(msg => console.log(msg)); // Hello!

// Equivalent
function greet2() {
  return Promise.resolve("Hello!");
}
```


```js
// 2) Sequential awaits (bad if independent)
async function seq() {
  const a = await fetchA();
  const b = await fetchB(); // waits for A
  return [a, b];
}

```

```js
// 3) Parallel with Promise.all (better)
async function parallel() {
  const [a, b] = await Promise.all([fetchA(), fetchB()]);
  return [a, b];
}

```

```js
// 4) Error handling with try/catch
async function safe() {
  try {
    const res = await fetchData();
    return res;
  } catch (err) {
    console.error("Error:", err);
    throw err; // bubble up if needed
  }
}

```

```js
// 5) await inside loop
const items = [1, 2, 3];
for (const item of items) {
  await processItem(item); // ✅ sequential
}

// DON'T DO THIS
items.forEach(async (item) => {
  await processItem(item); // ❌ won't wait properly
});

```

```js
// 6) AbortController for cancellation
const controller = new AbortController();
const res = fetch("https://api.example.com", { signal: controller.signal });
// cancel
controller.abort();

```

```js
```

```js
```

```js
```

```js
```

```js
```

# Promises

## 🔹 Concept
A **Promise** is an object that represents the eventual result (or failure) of an asynchronous operation.  
It has three states: **pending → fulfilled** (resolved with a value) or **rejected** (failed with a reason).

---

## 🔹 Key Points
- **Creation**: `new Promise((resolve, reject) => { ... })`
- **Consumption**: `.then(onFulfilled)`, `.catch(onRejected)`, `.finally(onSettled)`
- **Chaining**: `.then` returns a **new promise**, enabling flat, readable async flows.
- **Microtasks**: Promise callbacks (`then/catch/finally`) run in the **microtask queue** (before macrotasks like `setTimeout`).
- **Error bubbling**: Throw inside `then` or reject → next `.catch` handles it; `.finally` doesn’t receive the value/error.
- **Idempotent settle**: Only the **first** call to `resolve` or `reject` takes effect.

---

## 🔹 Common Methods (Static)
- `Promise.all(iterable)`  
  - Resolves when **all** fulfill → array of values.  
  - **Rejects fast** on first rejection.
- `Promise.allSettled(iterable)`  
  - Resolves when **all settle** → array of `{ status, value | reason }`.  
  - Never rejects.
- `Promise.race(iterable)`  
  - Settles with the **first settled** (fulfill or reject).
- `Promise.any(iterable)`  
  - Resolves with the **first fulfillment**; rejects with **AggregateError** if all reject.
- `Promise.resolve(value)` / `Promise.reject(reason)`  
  - Wrap immediate values or errors into promises.

---

## 🔹 Patterns
- **Sequential**: `await` each step in order (dependent tasks).  
- **Parallel**: fire tasks, then `await Promise.all([...])` (independent tasks).  
- **Timeout/Abort**: race your task with a timeout promise; or use AbortController with fetch.  
- **Retry with backoff**: loop and catch; delay between attempts.

---

## 🔹 Interview Traps
- ❌ Mixing `then` chains and `async/await` haphazardly causing double handling.  
- ❌ Forgetting to `return` a promise inside `then`, breaking the chain.  
- ❌ Assuming `finally` can change the result — it can’t.  
- ❌ Using `Promise.all` when you actually need partial results → use `allSettled`.  
- ❌ Not understanding microtask priority → promises run before `setTimeout`.

---

## 🔹 Code Examples

```js
// 1) Basic creation & consumption
const p = new Promise((resolve, reject) => {
  const ok = true;
  setTimeout(() => (ok ? resolve("done") : reject(new Error("fail"))), 100);
});

p.then(v => console.log("fulfilled:", v))
 .catch(e => console.error("rejected:", e.message))
 .finally(() => console.log("settled"));
```

```js
// 2) Chaining (return a promise)
doStep1()
  .then(r1 => doStep2(r1))   // return promise
  .then(r2 => doStep3(r2))
  .then(r3 => console.log("result:", r3))
  .catch(err => console.error("error chain:", err));

```

```js
// 3) Async/Await (sequential)
async function runSequential() {
  try {
    const a = await stepA();
    const b = await stepB(a);
    const c = await stepC(b);
    return c;
  } catch (e) {
    console.error("seq error:", e);
    throw e; // rethrow if caller must know
  }
}


```

```js
// 4) Parallel with Promise.all
async function runParallel() {
  const [user, posts, comments] = await Promise.all([
    fetchUser(), fetchPosts(), fetchComments()
  ]);
  return { user, posts, comments };
}

```

```js
// 5) allSettled vs all
const tasks = [taskOk(), taskFail(), taskOk()];
const settled = await Promise.allSettled(tasks);
// [{status:'fulfilled', value:...}, {status:'rejected', reason:...}, ...]

const onlyValues = settled
  .filter(r => r.status === 'fulfilled')
  .map(r => r.value);

```

```js
// 6) race: timeout wrapper
function timeout(ms) {
  return new Promise((_, reject) =>
    setTimeout(() => reject(new Error(`Timeout after ${ms}ms`)), ms)
  );
}
const result = await Promise.race([fetchData(), timeout(2000)]);

```

```js
// 7) any: first fulfillment (ignore rejects)
try {
  const fastest = await Promise.any([mirror1(), mirror2(), mirror3()]);
  console.log("first success:", fastest);
} catch (e) {
  // AggregateError if all fail
  console.error("all failed:", e.errors);
}

```

```js
// 8) Microtask ordering demo
console.log("A");
setTimeout(() => console.log("E (macrotask)"), 0);
Promise.resolve().then(() => console.log("B (microtask)"));
console.log("C");
// Order: A, C, B, E

```

```js
// 9) Retry with exponential backoff
async function retry(fn, attempts = 3) {
  let delay = 200;
  for (let i = 0; i < attempts; i++) {
    try { return await fn(); }
    catch (e) {
      if (i === attempts - 1) throw e;
      await new Promise(r => setTimeout(r, delay));
      delay *= 2;
    }
  }
}

```


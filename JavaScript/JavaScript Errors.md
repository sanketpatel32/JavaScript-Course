# JavaScript Errors

## 🔹 Concept
JavaScript has built-in **error types** that describe what went wrong in code execution.  
Understanding them helps with debugging and explaining runtime issues in interviews.

---

## 🔹 Key Points
- **ReferenceError**
  - Thrown when accessing a variable that doesn’t exist or is in the Temporal Dead Zone.
  - Example: `console.log(x); // ReferenceError`

- **TypeError**
  - Thrown when a value is used in an invalid way (wrong type of operation).
  - Example: calling something that’s not a function, or modifying a frozen object.

- **SyntaxError**
  - Thrown when the code has invalid JavaScript syntax.
  - Happens at parse/compile time, before execution.
  - Example: missing brackets, invalid tokens.

- **RangeError**
  - (Bonus) Thrown when a number is outside of its allowed range.
  - Example: `new Array(-5)`.

---

## 🔹 Real-World Use Case
- **ReferenceError** → helps catch variable scoping or TDZ issues in large codebases.  
- **TypeError** → very common in Node.js/Express when working with undefined request body fields or null DB results.  
- **SyntaxError** → prevents bad deployments (CI/CD pipelines catch these during build).  

---

## 🔹 Interview Traps
- ❌ Confusing ReferenceError with TypeError → ReferenceError means “not found,” TypeError means “found, but misused.”  
- ❌ Forgetting that SyntaxErrors are thrown **before execution** → they stop the script from even running.  
- ❌ Assuming `null` and `undefined` behave the same → can cause unexpected TypeErrors.  

---

## 🔹 Code Examples
```js
// ReferenceError
console.log(a); // ReferenceError: a is not defined

// TypeError
let num = 5;
num(); // ❌ TypeError: num is not a function

const frozen = Object.freeze({ name: "Alice" });
frozen.name = "Bob"; // ❌ TypeError: Cannot assign to read-only property

// SyntaxError
try {
  eval('foo bar'); // ❌ SyntaxError: Unexpected identifier
} catch (e) {
  console.log(e.message);
}

// RangeError
try {
  new Array(-1); // ❌ RangeError: Invalid array length
} catch (e) {
  console.log(e.message);
}

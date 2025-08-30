# Temporal Dead Zone (TDZ)

## 🔹 Concept
The **Temporal Dead Zone (TDZ)** is the period between when a variable is hoisted and when it is initialized.  

- Applies to variables declared with `let` and `const`.  
- Accessing the variable before initialization throws a `ReferenceError`.  

---

## 🔹 Key Points
- `var` → hoisted and initialized as `undefined`.  
- `let` and `const` → hoisted but left **uninitialized**, which puts them in the TDZ.  
- TDZ exists from the start of the enclosing scope until the declaration line is executed.  
- This prevents accidental use of variables before initialization.  

---

## 🔹 Real-World Use Case
- Enforces safer coding practices by making errors visible instead of silently assigning `undefined`.  
- Reduces bugs in large backend codebases where variable order matters.  
- Example: In Node.js Express apps, using `const` for configs ensures they aren’t accessed before setup.  

---

## 🔹 Interview Traps
- ❌ Saying "`let` and `const` are not hoisted" → WRONG. They **are hoisted**, but left uninitialized.  
- ❌ Mixing up TDZ errors with scope errors (TDZ is within the same scope, not outside it).  
- ❌ Forgetting that function parameters can also trigger TDZ issues when using defaults.  

---

## 🔹 Code Examples
```js
console.log(a); // undefined
var a = 5;

console.log(b); // ReferenceError (TDZ)
let b = 10;

console.log(c); // ReferenceError (TDZ)
const c = 15;

// Function parameter TDZ
function demo(x = y, y = 2) {
  console.log(x, y);
}
demo(); // ReferenceError: Cannot access 'y' before initialization

```
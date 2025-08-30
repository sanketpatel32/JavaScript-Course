# Execution Context & Hoisting

## 🔹 Concept
- **Execution Context** is the environment in which JavaScript code is evaluated and executed.  
  - **Global Execution Context (GEC):** created once when the JS program starts.  
  - **Function Execution Context (FEC):** created every time a function is invoked.  

- **Hoisting** is JavaScript's behavior of moving variable and function declarations to the top of their scope before execution.  

---

## 🔹 Key Points
- `var` → hoisted and initialized as `undefined`.  
- `let` and `const` → hoisted but **not initialized** (they live in the **Temporal Dead Zone**).  
- Function declarations → fully hoisted (can be called before definition).  
- Function expressions → follow variable rules (`var` → undefined, `let/const` → TDZ).  

---

## 🔹 Real-World Use Case
- Explains why variables sometimes show as `undefined` instead of throwing errors.  
- Using `let`/`const` prevents silent bugs → preferred in modern Node.js & Express apps.  
- Example: In config files, declaring with `const` ensures values aren’t accessed before setup.  

---

## 🔹 Interview Traps
- ❌ Saying "`let`/`const` are not hoisted" → WRONG. They **are hoisted**, but uninitialized.  
- ❌ Forgetting difference between **function declaration** vs **function expression** hoisting.  
- ❌ Misunderstanding global scope: `var` attaches to `window` in browsers, but not to `global` in Node.js.  

---

## 🔹 Code Examples
```js
console.log(a); // undefined (var is hoisted)
var a = 10;

console.log(b); // ReferenceError (TDZ)
let b = 20;

hoisted(); // ✅ Works
function hoisted() {
  console.log("I am hoisted!");
}

notHoisted(); // ❌ TypeError: notHoisted is not a function
var notHoisted = function() {
  console.log("I am NOT hoisted!");
};

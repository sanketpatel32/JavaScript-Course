# Functions in JavaScript

## 🔹 Concept
In JavaScript, **functions are first-class citizens** — they can be stored in variables, passed as arguments, and returned from other functions.  
This enables **functional programming patterns** like higher-order functions, callbacks, and currying.  

---

## 🔹 Key Points
### First-Class Functions
- Functions can be:
  - Assigned to variables.
  - Passed as arguments.
  - Returned from other functions.

### Higher-Order Functions
- A function that either:
  - Takes another function as an argument, OR
  - Returns another function.
- Examples: `map`, `filter`, `reduce`.

### Callback Functions
- Functions passed to other functions to be executed later.
- Core to async operations.

### Arrow Functions
- Concise syntax introduced in ES6.
- Do **not** have their own `this`; instead, they use **lexical this** (from outer scope).
- Cannot be used as constructors.

---

## 🔹 Interview Traps
- ❌ Forgetting that arrow functions don’t bind `this` (useful in callbacks).  
- ❌ Mixing up higher-order vs first-class → all functions are first-class, but not all are higher-order.  
- ❌ Trying to use arrow functions as constructors → causes errors.  
- ❌ Forgetting that `arguments` object isn’t available in arrow functions (use rest `...args`).  

---

## 🔹 Code Examples
```js
// First-class functions
const greet = function(name) {
  return "Hello " + name;
};
console.log(greet("Alice")); // Hello Alice

// Higher-order function
function operate(a, b, fn) {
  return fn(a, b);
}
console.log(operate(5, 3, (x, y) => x + y)); // 8

// Callback
setTimeout(() => console.log("Done!"), 1000);

// Arrow vs regular function (this behavior)
const obj = {
  name: "Alice",
  regular: function() {
    console.log("regular:", this.name);
  },
  arrow: () => {
    console.log("arrow:", this.name); // undefined in this context
  }
};
obj.regular(); // "regular: Alice"
obj.arrow();   // "arrow: undefined"
```

```js
// Returning functions (closure + higher-order)
function multiplier(x) {
  return function(y) {
    return x * y;
  };
}
const double = multiplier(2);
console.log(double(5)); // 10

```

```js
// Arrow function limitations
const BadConstructor = () => {};
// new BadConstructor(); // ❌ TypeError

```

```js

```

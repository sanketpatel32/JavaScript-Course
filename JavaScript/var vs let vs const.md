# var vs let vs const

## 🔹 Concept
JavaScript provides three ways to declare variables: `var`, `let`, and `const`.  
They differ in **scope**, **hoisting behavior**, **re-declaration rules**, and **mutability**.

---

## 🔹 Key Points
- **var**
  - Function-scoped (or globally scoped if not inside a function).
  - Hoisted and initialized as `undefined`.
  - Can be re-declared and re-assigned.
  - Attaches to `window` in browsers (global pollution risk).
  
- **let**
  - Block-scoped.
  - Hoisted but uninitialized → lives in the Temporal Dead Zone.
  - Cannot be re-declared in the same scope, but can be re-assigned.
  - Safer than `var` for most cases.

- **const**
  - Block-scoped.
  - Hoisted but uninitialized → lives in the Temporal Dead Zone.
  - Must be initialized at declaration.
  - Cannot be re-assigned.
  - For objects/arrays, contents can be mutated, but the reference cannot change.

---

## 🔹 Real-World Use Case
- Use `const` by default for variables that should not be reassigned (e.g., configs, imports, dependencies).
- Use `let` for variables that will be reassigned (e.g., loop counters, state tracking).
- Avoid `var` in modern code — but still important to understand for legacy projects and interviews.

---

## 🔹 Interview Traps
- ❌ Thinking `const` makes an object **immutable** → only the binding is immutable, the object’s contents can change.  
- ❌ Forgetting that `let` and `const` are hoisted but in the TDZ.  
- ❌ Assuming `var` is block-scoped → it ignores blocks (only respects functions).  
- ❌ Re-declaring a `let` in the same scope → causes a SyntaxError.  

---

## 🔹 Code Examples
```js
// var → function scoped
if (true) {
  var x = 10;
}
console.log(x); // 10 (still accessible outside block)

// let → block scoped
if (true) {
  let y = 20;
}
console.log(y); // ReferenceError

// const → must be initialized
const z = 30;
z = 40; // TypeError: Assignment to constant variable

// const object mutation
const obj = { name: "Alice" };
obj.name = "Bob"; // ✅ allowed
obj = {}; // ❌ TypeError: reassignment not allowed

# OOP Pillars in JavaScript

## 🔹 Concept
Object-Oriented Programming (OOP) is a paradigm based on objects and classes.  
JavaScript supports OOP principles through **prototypes** and modern `class` syntax.  

The four pillars are: **Encapsulation, Abstraction, Inheritance, Polymorphism**.  

---

## 🔹 Key Points
### 1. Encapsulation
- Bundling data (properties) and methods that operate on that data inside objects.
- In JS, private fields can be created with `#` or closures.
```js
class BankAccount {
  #balance = 0; // private
  deposit(amount) { this.#balance += amount; }
  getBalance() { return this.#balance; }
}
```
### 2. Abstraction
- Hiding implementation details, exposing only what’s necessary.
- In JS, done via methods, interfaces (via TypeScript), or hiding internals with closures.
```js
class Car {
  start() { console.log("Engine started"); } // abstracted detail
}
```
### 3. Inheritance
- Child classes can extend parent classes.
- Promotes code reuse.
```js
class Animal {
  speak() { console.log("Some sound"); }
}
class Dog extends Animal {
  speak() { console.log("Woof!"); }
}

```
### 4. Polymorphism
- Same method name behaves differently depending on context.
- In JS: achieved via method overriding.
```js
class Shape {
  area() { return 0; }
}
class Circle extends Shape {
  constructor(r) { super(); this.r = r; }
  area() { return Math.PI * this.r * this.r; }
}
```

## 🔹 Real-World Use Case

- **Encapsulation** → Secure user data in APIs (hide passwords, tokens).
- **Abstraction** → Frameworks/libraries expose easy APIs but hide internals.
- **Inheritance** → Express middleware extends `EventEmitter`.
- **Polymorphism** → `toString()` behaves differently on arrays, objects, etc.

---
## 🔹 Interview Traps

- ❌ Saying JS is "class-based OOP" → WRONG. JS is **prototype-based** (classes are syntactic sugar).    
- ❌ Forgetting that private fields (`#`) are ES2020+ (not supported in very old runtimes).
- ❌ Mixing up **method overloading** (not natively supported in JS) with **overriding**


```js
// Encapsulation with closure
function Counter() {
  let count = 0; // private
  this.inc = () => ++count;
  this.get = () => count;
}
const c = new Counter();
console.log(c.inc()); // 1
console.log(c.get()); // 1

// Abstraction
class DB {
  connect() { console.log("Connecting..."); } // hides complex details
}
new DB().connect();

// Inheritance + Polymorphism
class Bird {
  speak() { console.log("Chirp"); }
}
class Parrot extends Bird {
  speak() { console.log("I can talk!"); }
}
new Bird().speak();   // Chirp
new Parrot().speak(); // I can talk!

```
# Prototypes & Prototype Chain

## 🔹 Concept
- In JavaScript, every object has an internal link to another object called its **prototype**.  
- The prototype itself can have its own prototype, forming a **prototype chain**.  
- Property lookup travels up the chain until found (or ends at `null`).  

---

## 🔹 Key Points
- Functions have a special property: `.prototype` → used when creating objects via `new`.  
- Objects created with `new` inherit from the constructor’s prototype.  
- The chain ends at `Object.prototype` (its prototype is `null`).  
- Prototype inheritance is how JS implements OOP under the hood.  
- `__proto__` (deprecated) → points to the prototype of an object. Use `Object.getPrototypeOf(obj)` instead.  

---

## 🔹 Interview Traps
- ❌ Thinking “class inheritance” in JS works like Java/C++ — it’s still prototype-based.  
- ❌ Confusing `.prototype` (function property) with `__proto__` (object property).  
- ❌ Forgetting built-ins also use prototype chains (e.g., arrays inherit from `Array.prototype`).  
- ❌ Accidentally modifying `Object.prototype` → affects all objects (dangerous).  

---

## 🔹 Code Examples
```js
// Prototype example
function Person(name) {
  this.name = name;
}
Person.prototype.greet = function() {
  console.log("Hello, I'm " + this.name);
};

const alice = new Person("Alice");
alice.greet(); // Hello, I'm Alice

console.log(Object.getPrototypeOf(alice) === Person.prototype); // true
```

```js
// Prototype chain
console.log(alice.toString()); 
// Found on Object.prototype → "[object Object]"

console.log(Object.getPrototypeOf(Person.prototype) === Object.prototype); // true

```


```js
// Using classes (syntactic sugar for prototypes)
class Animal {
  speak() { console.log("Generic sound"); }
}
class Dog extends Animal {
  speak() { console.log("Woof!"); }
}

const d = new Dog();
d.speak(); // Woof!

console.log(Object.getPrototypeOf(Dog.prototype) === Animal.prototype); // true

```


```js
// Dangerous: modifying Object.prototype
Object.prototype.sayHi = function() {
  console.log("Hi from Object");
};

const obj = {};
obj.sayHi(); // works, but now all objects have this → not recommended

```

```js

```

```js

```
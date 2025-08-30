# Classes in JavaScript

## 🔹 Concept
- JavaScript classes are **syntactic sugar** over its prototype-based inheritance system.  
- Introduced in ES6 for cleaner, more familiar OOP syntax.  
- Support features like constructors, inheritance, static methods, and super calls.  

---

## 🔹 Key Points
### Constructor
- Special method for initializing new objects.  
- Only one allowed per class.  
- Runs automatically when `new` is called.

### Static Methods
- Belong to the class itself, not instances.  
- Called via `ClassName.method()`.  
- Often used for utilities, factories, helpers.

### Super
- Used in subclasses to call parent class constructors or methods.  
- Must call `super()` before using `this` in a derived class.

### Class Fields
- Public fields: defined directly in class.  
- Private fields: use `#` prefix (ES2020+).  

---

## 🔹 Interview Traps
- ❌ Forgetting to call `super()` in child constructors before accessing `this`.  
- ❌ Thinking classes are a new paradigm — they’re still prototype-based internally.  
- ❌ Mixing up instance vs static methods.  
- ❌ Assuming private fields (`#`) can be accessed like normal properties.  

---

## 🔹 Code Examples
```js
// Basic class with constructor
class Person {
  constructor(name, age) {
    this.name = name;
    this.age = age;
  }
  greet() {
    console.log(`Hi, I'm ${this.name}, ${this.age} years old.`);
  }
}

const p = new Person("Alice", 25);
p.greet(); // Hi, I'm Alice, 25 years old.
```

```js
// Inheritance with super
class Animal {
  constructor(name) {
    this.name = name;
  }
  speak() {
    console.log(`${this.name} makes a sound.`);
  }
}

class Dog extends Animal {
  constructor(name, breed) {
    super(name); // call parent constructor
    this.breed = breed;
  }
  speak() {
    super.speak(); // call parent method
    console.log(`${this.name} barks!`);
  }
}

const d = new Dog("Buddy", "Labrador");
d.speak();
// Buddy makes a sound.
// Buddy barks!

```


```js
// Static methods
class MathUtils {
  static add(a, b) {
    return a + b;
  }
}
console.log(MathUtils.add(2, 3)); // 5

```


```js
// Private fields
class Account {
  #balance = 0;
  deposit(amount) {
    this.#balance += amount;
  }
  getBalance() {
    return this.#balance;
  }
}

const acc = new Account();
acc.deposit(100);
console.log(acc.getBalance()); // 100
// console.log(acc.#balance); ❌ SyntaxError

```

```js

```

```js

```
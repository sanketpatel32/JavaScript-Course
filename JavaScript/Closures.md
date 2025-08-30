# Closures

## 🔹 Concept
A **closure** is created when an inner function remembers and can access variables from its outer function’s scope, even after the outer function has finished execution.  

Closures exist because of JavaScript’s **lexical scoping** (scope is determined by where functions are declared, not where they are called).  

---

## 🔹 Key Points
- Inner functions “close over” variables from outer scope.  
- Every time you return a function from another, a new closure is created.  
- Common in callbacks, event handlers, and async code.  
- Helps with **data privacy** (like private variables).  

---

## 🔹 Interview Traps
- ❌ Thinking closures copy the value — they don’t; they keep a reference to the variable.  
- ❌ Forgetting each function call creates a new closure (state isn’t shared unless explicitly referenced).  
- ❌ Confusing closures with block scope — closures are about functions + scope chain.  

---

## 🔹 Code Examples
```js
// Basic closure
function outer() {
  let count = 0;
  return function inner() {
    count++;
    return count;
  };
}

const counter1 = outer();
console.log(counter1()); // 1
console.log(counter1()); // 2

const counter2 = outer();
console.log(counter2()); // 1 (different closure)```
```

```js
// Private variables with closure
function bankAccount() {
  let balance = 100;
  return {
    deposit(amount) {
      balance += amount;
      return balance;
    },
    withdraw(amount) {
      balance -= amount;
      return balance;
    },
    getBalance() {
      return balance;
    }
  };
}

const account = bankAccount();
console.log(account.deposit(50));   // 150
console.log(account.withdraw(30));  // 120
console.log(account.getBalance());  // 120

```

```js
// Private variables with closure
function bankAccount() {
  let balance = 100;
  return {
    deposit(amount) {
      balance += amount;
      return balance;
    },
    withdraw(amount) {
      balance -= amount;
      return balance;
    },
    getBalance() {
      return balance;
    }
  };
}

const account = bankAccount();
console.log(account.deposit(50));   // 150
console.log(account.withdraw(30));  // 120
console.log(account.getBalance());  // 120

```


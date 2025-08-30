# Call, Apply, and Bind

## 🔹 Concept
JavaScript provides three methods to explicitly set the value of `this` when calling a function:  
- **call** → calls the function immediately with `this` and arguments passed individually.  
- **apply** → calls the function immediately with `this` and arguments passed as an array.  
- **bind** → returns a **new function** with `this` permanently set; does not call immediately.  

---

## 🔹 Key Points
- All three are used to control the execution context (`this`) of a function.  
- **call vs apply** → same effect, but apply takes an array of arguments.  
- **bind** → useful for event handlers, delayed execution, currying.  
- Functions are “first-class citizens” in JS, so you can borrow methods between objects using these.  

---

## 🔹 Interview Traps
- ❌ Thinking `bind` calls the function — it doesn’t, it just returns a new one.  
- ❌ Forgetting that arrow functions ignore `this` binding (they capture lexical `this`).  
- ❌ Misusing apply with arrays when spread `...` is cleaner in modern JS.  

---

## 🔹 Code Examples
```js
const person = {
  name: "Alice",
  greet(greeting, punctuation) {
    console.log(`${greeting}, ${this.name}${punctuation}`);
  }
};

const person2 = { name: "Bob" };

// call → args individually
person.greet.call(person2, "Hello", "!"); // Hello, Bob!

// apply → args as array
person.greet.apply(person2, ["Hi", "!!"]); // Hi, Bob!!

// bind → returns new function
const boundFn = person.greet.bind(person2, "Hey");
boundFn("?"); // Hey, Bob?
```

```js
// Polyfill for call
Function.prototype.myCall = function(context, ...args) {
  context = context || globalThis;
  const fnSymbol = Symbol();
  context[fnSymbol] = this;
  const result = context[fnSymbol](...args);
  delete context[fnSymbol];
  return result;
};

// Polyfill for apply
Function.prototype.myApply = function(context, args) {
  context = context || globalThis;
  const fnSymbol = Symbol();
  context[fnSymbol] = this;
  const result = context[fnSymbol](...(args || []));
  delete context[fnSymbol];
  return result;
};

// Polyfill for bind
Function.prototype.myBind = function(context, ...args1) {
  const fn = this;
  return function(...args2) {
    return fn.apply(context, [...args1, ...args2]);
  };
};

```
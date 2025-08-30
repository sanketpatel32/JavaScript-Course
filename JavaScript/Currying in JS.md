# Currying in JavaScript

## 🔹 Concept
Currying is a functional programming technique where a function with multiple arguments is transformed into a sequence of functions, each taking one argument.  
Example: instead of `sum(1, 2, 3)`, we can write `sum(1)(2)(3)`.

---

## 🔹 Key Points
- Currying converts a function of `n` arguments into `n` functions with one argument each.  
- Enables **function reusability** (partial application).  
- Implemented using closures.  
- Infinite currying allows chaining until a terminating condition (like an empty call).  

---

## 🔹 Interview Traps
- ❌ Confusing **currying** with **partial application** (currying always transforms into unary functions, partial just pre-fills arguments).  
- ❌ Forgetting to add a termination condition in infinite currying.  
- ❌ Thinking currying is only theoretical — in practice it appears in React, Redux, Lodash, etc.  

---

## 🔹 Code Examples
```js
// 1) Basic currying
function sum(a) {
  return function(b) {
    return function(c) {
      return a + b + c;
    };
  };
}
console.log(sum(1)(2)(3)); // 6
```

```js

// 2) Generic currying function
function curry(fn) {
  return function curried(...args) {
    if (args.length >= fn.length) {
      return fn.apply(this, args);
    }
    return function(...next) {
      return curried.apply(this, args.concat(next));
    };
  };
}

function add(a, b, c) {
  return a + b + c;
}
const curriedAdd = curry(add);
console.log(curriedAdd(1)(2)(3)); // 6
console.log(curriedAdd(1, 2)(3)); // 6
```

```js

// 3) Infinite currying
function infiniteSum(a) {
  return function(b) {
    if (b !== undefined) return infiniteSum(a + b);
    return a;
  };
}
console.log(infiniteSum(1)(2)(3)(4)()); // 10
```

```js
// 4) Partial application (related)
function multiply(a) {
  return function(b) {
    return a * b;
  };
}
const double = multiply(2);
console.log(double(5)); // 10

```


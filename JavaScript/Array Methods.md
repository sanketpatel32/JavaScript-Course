# Array Methods (map, filter, reduce, forEach, find)

## 🔹 Concept
JavaScript arrays come with powerful built-in methods for transforming, searching, and iterating.  
These methods use **callbacks** and are crucial for functional programming patterns.

---

## 🔹 Key Points
### 1. forEach
- Executes a callback for each element in the array.
- Returns **undefined** (cannot chain).
- Used for side effects (e.g., logging, mutating external state).

### 2. map
- Transforms each element using a callback.
- Returns a **new array** with the transformed values.
- Does not mutate original array.

### 3. filter
- Returns a new array containing only elements where the callback returns true.
- Used for conditional selection.

### 4. reduce
- Executes a reducer function on each element, accumulating a single return value.
- Signature: `(accumulator, currentValue, index, array)`
- Powerful for sums, averages, flattening, etc.

### 5. find
- Returns the **first element** that matches the condition.
- Returns `undefined` if no match.

---

## 🔹 Interview Traps
- ❌ Confusing `forEach` (no return) with `map` (returns new array).  
- ❌ Forgetting to pass an initial value to `reduce` → can cause bugs on empty arrays.  
- ❌ Thinking `filter` mutates → it doesn’t.  
- ❌ Using `map` when you only need `forEach` (wastes memory).  

---

## 🔹 Code Examples
```js
const nums = [1, 2, 3, 4, 5];

// forEach
nums.forEach((n, i) => console.log(i, n));

// map
const doubled = nums.map(n => n * 2);
console.log(doubled); // [2, 4, 6, 8, 10]

// filter
const evens = nums.filter(n => n % 2 === 0);
console.log(evens); // [2, 4]

// reduce (sum)
const sum = nums.reduce((acc, n) => acc + n, 0);
console.log(sum); // 15

// reduce (flatten array)
const nested = [[1, 2], [3, 4], [5]];
const flat = nested.reduce((acc, arr) => acc.concat(arr), []);
console.log(flat); // [1,2,3,4,5]

// find
const firstEven = nums.find(n => n % 2 === 0);
console.log(firstEven); // 2
```

```js
// Polyfill for map
Array.prototype.myMap = function(callback) {
  const result = [];
  for (let i = 0; i < this.length; i++) {
    result.push(callback(this[i], i, this));
  }
  return result;
};

// Polyfill for reduce
Array.prototype.myReduce = function(callback, initialValue) {
  let acc = initialValue;
  let startIndex = 0;

  if (acc === undefined) {
    acc = this[0];
    startIndex = 1;
  }

  for (let i = startIndex; i < this.length; i++) {
    acc = callback(acc, this[i], i, this);
  }
  return acc;
};


```


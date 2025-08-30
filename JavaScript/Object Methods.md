# Object Methods (keys, values, entries)

## 🔹 Concept
JavaScript objects have built-in methods for working with their properties.  
These methods return arrays, making them easy to combine with array functions like `map`, `filter`, and `reduce`.

---

## 🔹 Key Points
### Object.keys(obj)
- Returns an array of all enumerable property **names (keys)**.
- Order is the same as a `for...in` loop (except `for...in` also includes prototype keys).

### Object.values(obj)
- Returns an array of all enumerable property **values**.

### Object.entries(obj)
- Returns an array of `[key, value]` pairs.
- Useful for iterating and transforming objects into arrays.

### Object.fromEntries(iterable)
- Opposite of `Object.entries()`.
- Converts an array of `[key, value]` pairs into an object.

---

## 🔹 Interview Traps
- ❌ Forgetting that `Object.keys`/`values` only return **enumerable own properties** (not inherited).  
- ❌ Mixing up `Object.entries` vs `Object.fromEntries`.  
- ❌ Assuming order of keys is always guaranteed — in practice:  
  - Integer keys → sorted ascending.  
  - String keys → insertion order.  
  - Symbol keys → special handling.  

---

## 🔹 Code Examples
```js
const user = { id: 1, name: "Alice", age: 25 };

// Object.keys
console.log(Object.keys(user)); 
// ["id", "name", "age"]

// Object.values
console.log(Object.values(user)); 
// [1, "Alice", 25]

// Object.entries
console.log(Object.entries(user)); 
// [["id", 1], ["name", "Alice"], ["age", 25]]

// Object.fromEntries
const arr = [["id", 2], ["name", "Bob"]];
console.log(Object.fromEntries(arr)); 
// { id: 2, name: "Bob" }

// Example: transforming object
const upperCased = Object.fromEntries(
  Object.entries(user).map(([k, v]) => [k, String(v).toUpperCase()])
);
console.log(upperCased); 
// { id: "1", name: "ALICE", age: "25" }
```

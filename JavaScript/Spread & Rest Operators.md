# Spread & Rest Operators (...)

## 🔹 Concept
The `...` syntax in JavaScript has two meanings depending on context:  

- **Spread Operator** → expands an array or object into individual elements.  
- **Rest Operator** → collects multiple elements into an array or object.  

---

## 🔹 Key Points
### Spread Operator
- Used in **function calls**, **array literals**, and **object literals**.  
- Expands iterable values (like arrays, strings) into individual items.  
- Useful for copying, merging, and passing arguments.  

### Rest Operator
- Used in **function parameters** or **destructuring**.  
- Collects remaining arguments/properties into a single array or object.  

---

## 🔹 Interview Traps
- ❌ Mixing up spread vs rest → same syntax, but opposite meaning depending on context.  
- ❌ Forgetting spread only works on **iterables** (e.g., arrays, strings, sets, not plain objects without conversion).  
- ❌ Forgetting that shallow copies with spread still share references for nested objects.  

---

## 🔹 Code Examples
```js
// Spread with arrays
const nums = [1, 2, 3];
console.log(...nums); // 1 2 3

const nums2 = [0, ...nums, 4];
console.log(nums2); // [0, 1, 2, 3, 4]

// Spread with objects
const user = { name: "Alice", age: 25 };
const clone = { ...user, city: "NY" };
console.log(clone); // { name: 'Alice', age: 25, city: 'NY' }

// Rest in function params
function sum(...args) {
  return args.reduce((a, b) => a + b, 0);
}
console.log(sum(1, 2, 3, 4)); // 10

// Rest in destructuring
const [first, ...rest] = [10, 20, 30, 40];
console.log(first); // 10
console.log(rest);  // [20, 30, 40]

const { name, ...others } = { name: "Bob", age: 30, city: "Paris" };
console.log(name);   // "Bob"
console.log(others); // { age: 30, city: "Paris" }

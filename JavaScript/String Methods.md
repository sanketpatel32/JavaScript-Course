# String Methods (replace, replaceAll, split, slice, etc.)

## 🔹 Concept
Strings in JavaScript are immutable, but the language provides many methods to manipulate and transform them.  
Most return a **new string** without changing the original.

---

## 🔹 Key Points
### replace
- Replaces the first match of a substring or regex.
- Case-sensitive unless using regex flags.

### replaceAll
- Replaces **all occurrences** of a substring or regex.
- Introduced in ES2021.

### toUpperCase / toLowerCase
- Converts all characters to upper/lowercase.

### split
- Splits a string into an array using a delimiter.

### slice
- Extracts part of a string.
- Supports negative indexes (counts from end).

### substring
- Similar to slice but does **not** allow negative indexes.

### substr (deprecated)
- Extracts part of a string given start and length.
- Deprecated, avoid in new code.

### trim / trimStart / trimEnd
- Removes whitespace from both sides (or one side).

---

## 🔹 Interview Traps
- ❌ Thinking `replace` replaces all — it only replaces the **first** unless regex with `/g`.  
- ❌ Forgetting strings are **immutable** — all methods return new strings.  
- ❌ Mixing `slice` vs `substring` (slice allows negatives, substring doesn’t).  
- ❌ Using `substr` in new code (deprecated).  

---

## 🔹 Code Examples
```js
const str = "hello world hello";

// replace
console.log(str.replace("hello", "hi")); 
// "hi world hello"

// replaceAll
console.log(str.replaceAll("hello", "hi")); 
// "hi world hi"

// regex global
console.log(str.replace(/hello/g, "hi")); 
// "hi world hi"

// toUpperCase / toLowerCase
console.log("Test".toUpperCase()); // "TEST"
console.log("Test".toLowerCase()); // "test"

// split
console.log("a,b,c".split(",")); 
// ["a", "b", "c"]

// slice
console.log("abcdef".slice(1, 4)); // "bcd"
console.log("abcdef".slice(-3));  // "def"

// substring
console.log("abcdef".substring(1, 4)); // "bcd"
console.log("abcdef".substring(-3));   // "abcdef" (ignores negatives)

// trim
console.log("   spaced   ".trim()); // "spaced"

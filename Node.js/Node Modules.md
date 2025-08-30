# Node.js Modules (CommonJS vs ES Modules)

## 🔹 Concept
Node.js organizes code into **modules**, each with its own scope.  
Two main systems exist:
- **CommonJS (CJS)** → legacy, synchronous, uses `require`/`module.exports`.  
- **ECMAScript Modules (ESM)** → modern standard, asynchronous, uses `import`/`export`.  

---

## 🔹 Key Points
### CommonJS (default in Node <= v12)
- Uses `require()` to import, `module.exports` or `exports` to export.  
- Synchronous loading.  
- Each file is wrapped in a function by Node (isolated scope).  
- Good for server-side only apps.  

### ES Modules (introduced in Node v12+)
- Uses `import` / `export`.  
- Asynchronous loading (good for browsers).  
- Must use `.mjs` extension or set `"type": "module"` in `package.json`.  
- Supports `import.meta.url`.  

### Interoperability
- Can’t freely mix `require` and `import` unless using dynamic `import()`.  
- Migration path: gradually convert modules.  

---

## 🔹 Real-World Use Case
- Legacy codebases → CommonJS.  
- Modern apps / full-stack (Node + browser) → ESM.  
- Libraries often provide dual builds (CJS + ESM) for compatibility.  

---

## 🔹 Interview Traps
- ❌ Forgetting CommonJS is synchronous, ESM is async.  
- ❌ Mixing `require` and `import` in the same file (causes errors).  
- ❌ Forgetting `"type": "module"` in `package.json` when using ESM.  
- ❌ Assuming `__dirname` works in ESM — it doesn’t; must use `import.meta.url`.  

---

## 🔹 Code Examples
```js
// CommonJS
// math.js
function add(a, b) { return a + b; }
module.exports = { add };

// app.js
const { add } = require("./math");
console.log(add(2, 3)); // 5
```

```js
// ES Modules
// math.mjs
export function add(a, b) { return a + b; }

// app.mjs
import { add } from "./math.mjs";
console.log(add(2, 3)); // 5
```

```js
// Dynamic import in CommonJS
(async () => {
  const { add } = await import("./math.mjs");
  console.log(add(2, 3));
})();
```

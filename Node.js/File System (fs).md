# Process & OS Modules in Node.js

## 🔹 Concept
Node.js provides built-in modules:
- **process** → gives information and control over the current Node.js process.  
- **os** → provides system-related utility methods and properties.  

---

## 🔹 Process Module
### Key Features
- `process.argv` → array of command-line arguments.  
- `process.env` → access environment variables.  
- `process.pid` → process ID.  
- `process.cwd()` → current working directory.  
- `process.exit([code])` → exit process.  
- `process.memoryUsage()` → memory stats.  
- Events:
  - `process.on("exit", cb)` → called before exiting.  
  - `process.on("uncaughtException", cb)` → handle uncaught errors.  

---

## 🔹 OS Module
### Key Features
- `os.arch()` → CPU architecture (`x64`, `arm`).  
- `os.platform()` → OS platform (`linux`, `darwin`, `win32`).  
- `os.cpus()` → CPU core info.  
- `os.totalmem()` / `os.freemem()` → memory stats.  
- `os.hostname()` → host machine name.  
- `os.networkInterfaces()` → network details.  
- `os.uptime()` → system uptime in seconds.  

---

## 🔹 Real-World Use Case
- `process.env` → configuration (API keys, DB URLs).  
- CLI tools use `process.argv`.  
- Monitoring memory/CPU usage.  
- Load balancing based on number of cores (`os.cpus().length`).  

---

## 🔹 Interview Traps
- ❌ Forgetting `process.env` values are always strings.  
- ❌ Misusing `process.exit()` (exits immediately, skipping pending I/O).  
- ❌ Confusing system-level memory (`os.totalmem`) with process-level memory (`process.memoryUsage`).  

---

## 🔹 Code Examples
```js
// process
console.log("Args:", process.argv);
console.log("Env:", process.env.NODE_ENV);
console.log("PID:", process.pid);
console.log("CWD:", process.cwd());
console.log("Memory:", process.memoryUsage());

// os
const os = require("os");
console.log("Platform:", os.platform());
console.log("Arch:", os.arch());
console.log("CPUs:", os.cpus().length);
console.log("Total Mem:", os.totalmem());
console.log("Free Mem:", os.freemem());
console.log("Network:", os.networkInterfaces());
```

```js
// Promise-based API
const fsPromises = require("fs/promises");

async function demo() {
  await fsPromises.writeFile("test2.txt", "Using promises!");
  const data = await fsPromises.readFile("test2.txt", "utf8");
  console.log(data);
}
demo();

```

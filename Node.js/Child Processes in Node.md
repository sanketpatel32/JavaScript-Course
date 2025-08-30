# Child Processes in Node.js

## 🔹 Concept
- Node.js is **single-threaded**, but we can use the **child_process** module to spawn new processes.  
- This allows running tasks **in parallel** or executing **external commands**.  
- Useful for CPU-intensive tasks, system commands, or scaling workloads.

---

## 🔹 Key Points
Node provides 4 main methods:  
1. **exec** → runs a command in a shell, buffers output (not for large data).  
2. **execFile** → runs a file directly, faster and safer than exec.  
3. **spawn** → launches a new process with a given command, streams output (good for large data).  
4. **fork** → special case of spawn, used for spawning **new Node.js processes** with IPC (inter-process communication).

---

## 🔹 Real-World Use Cases
- Running shell commands from Node (`exec("ls -la")`).  
- Processing large files using separate worker processes.  
- Building a task runner or automation script.  
- Creating worker-based architectures (using `fork`) for parallel jobs.  

---

## 🔹 Interview Traps
- ❌ Using **exec** for large outputs → buffer overflow risk. Use **spawn** instead.  
- ❌ Forgetting that child processes are separate from parent (memory not shared).  
- ❌ Confusing **fork** with OS fork — in Node it just spawns a new Node process.  
- ❌ Not handling errors (`stderr`, `exit` events).  

---

## 🔹 Code Examples
```js
const { exec, spawn, fork } = require("child_process");

// 1) exec → run a command, buffer output
exec("node -v", (err, stdout, stderr) => {
  if (err) return console.error("Error:", err);
  if (stderr) return console.error("Stderr:", stderr);
  console.log("Node version:", stdout.trim());
});
```

```js
// 2) spawn → better for large output, streams data
const ls = spawn("ls", ["-lh", "/usr"]);

ls.stdout.on("data", (data) => {
  console.log(`stdout: ${data}`);
});
ls.stderr.on("data", (data) => {
  console.error(`stderr: ${data}`);
});
ls.on("close", (code) => {
  console.log(`child process exited with code ${code}`);
});

```

```js
// 3) fork → run another Node.js file
const child = fork("child.js");

child.on("message", (msg) => {
  console.log("Message from child:", msg);
});

child.send({ hello: "world" });

// child.js
process.on("message", (msg) => {
  console.log("Message from parent:", msg);
  process.send({ received: true });
});

```

```js

```
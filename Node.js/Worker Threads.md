# Worker Threads in Node.js

## 🔹 Concept
- The **Worker Threads module** allows running JavaScript in multiple threads within a single Node.js process.  
- Unlike Cluster (which spawns multiple processes), Worker Threads share memory and run in parallel.  
- Useful for **CPU-intensive tasks** (e.g., image processing, machine learning, encryption).  

---

## 🔹 Key Points
- Introduced in Node.js v10.5, stable in v12+.  
- Each worker has its own event loop, JS engine instance, and message channel.  
- Can share memory using `SharedArrayBuffer` and `Atomics`.  
- Communication between main thread and workers via `postMessage` / `on("message")`.  

---

## 🔹 Cluster vs Worker Threads
| Feature            | Cluster (Processes) | Worker Threads |
|--------------------|----------------------|----------------|
| Memory             | Separate heap        | Shared memory possible |
| Communication      | IPC (slower)         | Message passing + SharedArrayBuffer |
| Use Case           | Scaling HTTP servers | Heavy CPU-bound tasks |
| Crash Isolation    | High (separate proc) | Low (same process) |

---

## 🔹 Real-World Use Case
- Parsing large JSON files.  
- Running encryption/decryption.  
- Image/video processing.  
- Computationally expensive algorithms (e.g., AI models).  

---

## 🔹 Interview Traps
- ❌ Thinking Worker Threads scale HTTP servers → that’s Cluster’s job.  
- ❌ Forgetting workers must be explicitly managed (spawn, terminate).  
- ❌ Misusing SharedArrayBuffer without synchronization (data races).  
- ❌ Assuming Worker Threads replace async I/O → they’re only for CPU-heavy work.  

---

## 🔹 Code Examples
```js
// main.js
const { Worker, isMainThread, parentPort, workerData } = require("worker_threads");

if (isMainThread) {
  console.log("Main thread running:", process.pid);

  // Spawn a worker
  const worker = new Worker(__filename, { workerData: 5 });

  worker.on("message", (msg) => console.log("From worker:", msg));
  worker.on("error", (err) => console.error("Worker error:", err));
  worker.on("exit", (code) => console.log("Worker exited with code", code));
} else {
  console.log("Worker thread running:", process.pid);
  const result = workerData * 2;
  parentPort.postMessage(result);
}
```

```js
// Example: parallel processing
const { Worker } = require("worker_threads");

function runTask(data) {
  return new Promise((resolve, reject) => {
    const worker = new Worker("./task.js", { workerData: data });
    worker.on("message", resolve);
    worker.on("error", reject);
    worker.on("exit", code => {
      if (code !== 0) reject(new Error(`Worker stopped with code ${code}`));
    });
  });
}

async function run() {
  const results = await Promise.all([runTask(10), runTask(20), runTask(30)]);
  console.log("Results:", results);
}
run();
```


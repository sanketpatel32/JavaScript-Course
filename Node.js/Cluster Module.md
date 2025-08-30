# Cluster Module in Node.js

## 🔹 Concept
Node.js runs JavaScript in a **single thread**, so by default it cannot use multiple CPU cores.  
The **Cluster module** allows Node.js to create multiple worker processes that share the same server port, enabling multi-core scaling.  

---

## 🔹 Key Points
- Each worker is a separate Node.js process with its own event loop.  
- Workers share the same server port (via the master process).  
- Useful for CPU-bound tasks (e.g., heavy computation, JSON parsing).  
- If one worker crashes, others continue handling requests.  

### API
- `cluster.isMaster` → checks if current process is master.  
- `cluster.fork()` → creates a new worker.  
- `cluster.on("exit", callback)` → handles worker crashes.  
- Workers communicate with the master via IPC (inter-process communication).  

---

## 🔹 Real-World Use Case
- Scaling an Express server to handle thousands of concurrent requests across CPU cores.  
- Load balancing heavy tasks (e.g., API gateways, computation-intensive microservices).  

---

## 🔹 Interview Traps
- ❌ Thinking workers share memory → they don’t; each has its own memory heap.  
- ❌ Forgetting workers are processes (not threads).  
- ❌ Assuming clustering is always needed — often better to use a **reverse proxy** (like Nginx) in production.  
- ❌ Not handling worker crashes gracefully → must restart them.  

---

## 🔹 Code Examples
```js
const cluster = require("cluster");
const http = require("http");
const os = require("os");

if (cluster.isMaster) {
  const numCPUs = os.cpus().length;
  console.log(`Master ${process.pid} is running`);

  // Fork workers
  for (let i = 0; i < numCPUs; i++) {
    cluster.fork();
  }

  cluster.on("exit", (worker, code, signal) => {
    console.log(`Worker ${worker.process.pid} died, restarting...`);
    cluster.fork();
  });
} else {
  // Workers share the TCP connection
  http.createServer((req, res) => {
    res.writeHead(200);
    res.end(`Hello from worker ${process.pid}\n`);
  }).listen(3000);

  console.log(`Worker ${process.pid} started`);
}

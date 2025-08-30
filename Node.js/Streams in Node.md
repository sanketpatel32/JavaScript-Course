# Streams in Node.js

## 🔹 Concept
A **Stream** is a sequence of data that is read or written in chunks, rather than all at once.  
This allows Node.js to handle **large files and continuous data flows** without loading everything into memory.  

---

## 🔹 Types of Streams
1. **Readable** → data can be read (e.g., `fs.createReadStream`).  
2. **Writable** → data can be written (e.g., `fs.createWriteStream`).  
3. **Duplex** → both readable and writable (e.g., TCP socket).  
4. **Transform** → duplex stream that modifies data as it passes (e.g., `zlib.createGzip`).  

---

## 🔹 Key Points
- Streams are **event-based** (`data`, `end`, `error`, `finish`).  
- Handle **backpressure** → when the data producer is faster than the consumer.  
- Work with **pipes** → connect streams together (`readable.pipe(writable)`).  
- Default mode is **binary Buffer** data, but can also work in **object mode** or with encodings.  

---

## 🔹 Real-World Use Case
- Reading/writing large files efficiently.  
- Streaming audio/video data.  
- Real-time log processing.  
- Network sockets (chat apps, APIs).  
- File compression (`.pipe(zlib.createGzip())`).  

---

## 🔹 Interview Traps
- ❌ Confusing Buffers vs Streams → Buffers hold fixed binary data, Streams process data **piece by piece**.  
- ❌ Forgetting about backpressure handling.  
- ❌ Thinking Streams are only for files → they’re also used in HTTP requests/responses, sockets, and compression.  
- ❌ Forgetting that streams are async and event-driven.  

---

## 🔹 Code Examples
```js
const fs = require("fs");

// Readable stream
const readStream = fs.createReadStream("input.txt", { encoding: "utf8" });
readStream.on("data", chunk => {
  console.log("Received chunk:", chunk.length);
});
readStream.on("end", () => {
  console.log("Finished reading file");
});

// Writable stream
const writeStream = fs.createWriteStream("output.txt");
writeStream.write("Hello World\n");
writeStream.end("Done");

// Pipe (copy file)
fs.createReadStream("input.txt").pipe(fs.createWriteStream("copy.txt"));
```

```js
// Duplex example: TCP echo server
const net = require("net");
const server = net.createServer(socket => {
  socket.on("data", data => socket.write("Echo: " + data));
});
server.listen(3000, () => console.log("Server on port 3000"));

```

```js
// Transform stream: compress a file
const zlib = require("zlib");
fs.createReadStream("input.txt")
  .pipe(zlib.createGzip())
  .pipe(fs.createWriteStream("input.txt.gz"));

```
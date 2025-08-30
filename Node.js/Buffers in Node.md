# Buffers in Node.js

## 🔹 Concept
A **Buffer** in Node.js is a temporary storage area for **binary data** (raw bytes).  
Unlike regular JavaScript strings (which are UTF-16), Buffers allow Node.js to handle files, TCP streams, and other binary protocols efficiently.  

---

## 🔹 Key Points
- Buffers are part of the Node.js `Buffer` class (not a global in browsers).  
- Used mainly for handling raw binary data in **streams, networking, file I/O**.  
- Fixed size — allocated once and cannot grow.  
- Data stored as **hexadecimal**, **UTF-8**, or other encodings.  

### Common Methods
- `Buffer.alloc(size)` → Creates zero-filled buffer.  
- `Buffer.from(array/string)` → Creates buffer from array or string.  
- `buf.toString([encoding])` → Converts buffer to string (`utf8`, `hex`, `base64`).  
- `buf[index]` → Access raw byte.  

---

## 🔹 Real-World Use Case
- Reading/writing files (FS module).  
- Handling TCP/UDP packets in networking.  
- Streaming video/audio data.  
- Converting between encodings (e.g., `base64` for tokens).  

---

## 🔹 Interview Traps
- ❌ Thinking Buffers are expandable like arrays — they’re **fixed length**.  
- ❌ Forgetting Buffers are **raw memory**, so improper handling can expose security issues.  
- ❌ Confusing Buffers with Streams → Buffers are **data containers**, Streams are **data flows**.  
- ❌ Misusing encodings (e.g., mixing `utf8` vs `base64`).  

---

## 🔹 Code Examples
```js
// Create buffer
const buf1 = Buffer.alloc(5);
console.log(buf1); // <Buffer 00 00 00 00 00>

const buf2 = Buffer.from("Hello");
console.log(buf2); // <Buffer 48 65 6c 6c 6f>
console.log(buf2.toString()); // "Hello"

// Write into buffer
buf1.write("Hi");
console.log(buf1.toString()); // "Hi"

// Access raw bytes
console.log(buf2[0]); // 72 (ASCII code for 'H')

// Encoding conversions
const base64 = buf2.toString("base64");
console.log(base64); // "SGVsbG8="
const buf3 = Buffer.from(base64, "base64");
console.log(buf3.toString()); // "Hello"
```

```js
// Reading a file into buffer
const fs = require("fs");
fs.readFile("test.txt", (err, data) => {
  if (err) throw err;
  console.log(data);           // <Buffer ...>
  console.log(data.toString()); // actual text
});

```

```js

```


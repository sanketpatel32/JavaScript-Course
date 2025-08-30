# File Uploads in Express.js

## 🔹 Concept
- Express does not handle file uploads by default.  
- The **multer** middleware is the most common solution.  
- It processes `multipart/form-data` requests (used for file uploads in forms).  
- Uploaded files can be stored **on disk** or in **memory** for further processing.

---

## 🔹 Key Points
- **Multer** provides different storage engines:
  - `DiskStorage` → saves files to disk with custom filenames.  
  - `MemoryStorage` → keeps files in memory as Buffer objects.  
- Files are available in `req.file` (single) or `req.files` (multiple).  
- Always validate file type and size for security.  
- For cloud storage (S3, GCP, Cloudinary), you can upload directly after multer parses the file.  

---

## 🔹 Real-World Use Cases
- Profile picture uploads in web apps.  
- Document upload systems.  
- Image uploads for e-commerce products.  
- Uploading large files to cloud storage.  

---

## 🔹 Interview Traps
- ❌ Forgetting to set `enctype="multipart/form-data"` in HTML form.  
- ❌ Not validating file type (leads to malicious uploads).  
- ❌ Allowing huge files without size limits (DoS risk).  
- ❌ Mixing body parsers (`express.json()`) with multer incorrectly.  

---

## 🔹 Code Examples
```js
// Install: npm i multer
const express = require("express");
const multer = require("multer");
const path = require("path");

const app = express();

// Configure storage
const storage = multer.diskStorage({
  destination: (req, file, cb) => cb(null, "uploads/"),
  filename: (req, file, cb) =>
    cb(null, Date.now() + path.extname(file.originalname)),
});

const upload = multer({
  storage,
  limits: { fileSize: 2 * 1024 * 1024 }, // 2 MB
  fileFilter: (req, file, cb) => {
    const allowed = /jpg|jpeg|png|gif/;
    const ext = path.extname(file.originalname).toLowerCase();
    if (allowed.test(ext)) cb(null, true);
    else cb(new Error("Only images allowed"));
  },
});

// Single file upload
app.post("/upload", upload.single("avatar"), (req, res) => {
  res.json({ file: req.file });
});

// Multiple file uploads
app.post("/uploads", upload.array("photos", 5), (req, res) => {
  res.json({ files: req.files });
});

// Error handling middleware
app.use((err, req, res, next) => {
  res.status(400).json({ error: err.message });
});

app.listen(3000, () => console.log("Server running on port 3000"));
```

```html
<!-- Example form -->
<form action="/upload" method="POST" enctype="multipart/form-data">
  <input type="file" name="avatar" />
  <button type="submit">Upload</button>
</form>

```
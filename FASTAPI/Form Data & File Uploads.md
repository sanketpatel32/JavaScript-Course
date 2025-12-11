# 📤 Form Data & File Uploads in FastAPI (UploadFile, Form)

  

FastAPI provides first-class support for **form data** and **file uploads**.  

This is essential for handling login forms, file sharing, profile picture uploads, etc.

  

---

  

## 🟨 Handling Form Data

Use `Form(...)` to receive form-encoded data (`application/x-www-form-urlencoded`).

  

```python

from fastapi import FastAPI, Form

  

app = FastAPI()

  

@app.post("/login/")

def login(username: str = Form(...), password: str = Form(...)):

    return {"username": username}

```

  

➡️ Example request (form-data):

```

username=alice&password=secret

```

  

- `Form(...)` makes fields required.  

- If a default is given, it becomes optional.  

  

---

  

## 🟩 Single File Upload

Use `UploadFile` for handling files efficiently.

  

```python

from fastapi import FastAPI, File, UploadFile

  

app = FastAPI()

  

@app.post("/uploadfile/")

async def upload_file(file: UploadFile = File(...)):

    return {

        "filename": file.filename,

        "content_type": file.content_type

    }

```

  

➡️ Example: upload `resume.pdf`  

Response:

```json

{"filename": "resume.pdf", "content_type": "application/pdf"}

```

  

- `UploadFile` uses **SpooledTemporaryFile** → efficient for large files.  

- Has attributes: `.filename`, `.content_type`, `.file`.  

  

---

  

## 🟦 Multiple File Uploads

```python

@app.post("/uploadfiles/")

async def upload_files(files: list[UploadFile] = File(...)):

    return [file.filename for file in files]

```

  

➡️ Accepts multiple files at once.  

  

---

  

## 🟪 Reading File Content

```python

@app.post("/processfile/")

async def process_file(file: UploadFile = File(...)):

    content = await file.read()

    return {"filename": file.filename, "size": len(content)}

```

  

- `await file.read()` → read all bytes.  

- Use `file.file` for low-level file operations.  

  

---

  

## 🟫 Combining Form Data & File Uploads

You can send both in a single request.

  

```python

@app.post("/upload/")

async def upload_with_form(

    description: str = Form(...),

    file: UploadFile = File(...)

):

    return {"description": description, "filename": file.filename}

```

  

➡️ Request (multipart/form-data):  

- `description`: "Profile Picture"  

- `file`: `photo.png`  

  

Response:

```json

{"description": "Profile Picture", "filename": "photo.png"}

```

  

---

  

## 🟧 Best Practices

- Use `UploadFile` instead of `bytes` for **large files**.  

- Store files using `shutil` or cloud storage (S3, GCS).  

- Always validate file type (`content_type`).  

- Limit file size for security.  

  

---

  

## 🎯 Summary

- Use `Form(...)` for form fields.  

- Use `UploadFile` for efficient file uploads.  

- Multiple file uploads supported with `list[UploadFile]`.  

- Combine form + file for richer APIs.
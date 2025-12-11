# 📥 Request Body Parsing in FastAPI (JSON, Form Data)

  

FastAPI makes handling **request bodies** easy with **Pydantic models** and built-in support for form and file uploads.

  

---

  

## 🟨 JSON Request Body

Most common: client sends JSON → FastAPI parses into a Pydantic model.

  

**Example:**

```python

from fastapi import FastAPI

from pydantic import BaseModel

  

app = FastAPI()

  

class Item(BaseModel):

    name: str

    price: float

    is_offer: bool | None = None

  

@app.post("/items/")

def create_item(item: Item):

    return {"name": item.name, "price": item.price, "offer": item.is_offer}

```

  

➡️ Request:

```json

POST /items/

{

  "name": "Laptop",

  "price": 1200.50,

  "is_offer": true

}

```

  

➡️ Response:

```json

{"name": "Laptop", "price": 1200.5, "offer": true}

```

  

---

  

## 🟩 Form Data

For HTML forms (`application/x-www-form-urlencoded`), use **Form**.

  

```python

from fastapi import Form

  

@app.post("/login/")

def login(username: str = Form(...), password: str = Form(...)):

    return {"username": username}

```

  

➡️ Form fields are parsed automatically.  

➡️ Useful for login forms, OAuth2 flows.  

  

---

  

## 🟦 File Uploads (with Form Data)

Use **UploadFile** for efficient file handling.

  

```python

from fastapi import File, UploadFile

  

@app.post("/upload/")

def upload_file(file: UploadFile = File(...)):

    return {"filename": file.filename, "content_type": file.content_type}

```

  

➡️ Supports large files without loading into memory at once.  

  

---

  

## 🟪 Mixed Body (Form + JSON)

FastAPI supports combining body, query, and form parameters.

  

```python

@app.post("/profile/")

def update_profile(

    user_id: int,

    name: str = Form(...),

    age: int = Form(...)

):

    return {"user_id": user_id, "name": name, "age": age}

```

  

➡️ Request: `POST /profile/?user_id=1` with form-data: `{name: "Alice", age: 25}`  

  

---

  

## 🎯 Summary

- **JSON** → define `Pydantic` model, FastAPI parses/validates automatically.  

- **Form Data** → use `Form(...)`.  

- **Files** → use `UploadFile = File(...)`.  

- **Mix & Match** → combine query params, JSON, and form fields as needed.
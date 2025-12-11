# 🛠️ Path Parameters with Validation in FastAPI

  

FastAPI automatically **validates path parameters** using type hints.  

You can also add extra validation rules with `Path()`.

  

---

  

## 🟨 Basic Path Parameter Validation

```python

from fastapi import FastAPI

  

app = FastAPI()

  

@app.get("/items/{item_id}")

def read_item(item_id: int):

    return {"item_id": item_id}

```

  

- `item_id` is validated as an **integer**.  

- If you pass `abc`, FastAPI returns **422 Unprocessable Entity**.  

  

➡️ `GET /items/10` → ✅  

➡️ `GET /items/abc` → ❌ error  

  

---

  

## 🟩 Using `Path` for Extra Validation

`Path()` allows constraints such as **min, max, regex**.

  

```python

from fastapi import Path

  

@app.get("/items/{item_id}")

def read_item(item_id: int = Path(..., gt=0, lt=100)):

    return {"item_id": item_id}

```

  

➡️ `gt=0` → must be greater than 0  

➡️ `lt=100` → must be less than 100  

  

✅ `/items/10`  

❌ `/items/-1` → error  

❌ `/items/200` → error  

  

---

  

## 🟦 Adding Metadata to Path Params

```python

@app.get("/users/{user_id}")

def get_user(

    user_id: int = Path(..., title="User ID", description="The ID of the user", ge=1)

):

    return {"user_id": user_id}

```

  

➡️ Docs show title, description, and constraints.  

  

---

  

## 🟪 Path with Regex

```python

@app.get("/files/{file_path:path}")

def read_file(file_path: str = Path(..., regex=r"^[a-zA-Z0-9_/.-]+$")):

    return {"file_path": file_path}

```

  

- `:path` → allows slashes inside the parameter.  

- Regex ensures only valid characters.  

  

---

  

## 🟫 Combining Path & Query Validation

```python

from fastapi import Query

  

@app.get("/search/{category}")

def search_items(

    category: str = Path(..., min_length=3, max_length=20),

    q: str | None = Query(None, min_length=2, max_length=50)

):

    return {"category": category, "query": q}

```

  

➡️ Path param `category` must be 3–20 chars.  

➡️ Query param `q` is optional but validated.  

  

---

  

## 🎯 Summary

- Path params validated with type hints.  

- Use `Path()` for extra rules (gt, lt, regex, length).  

- Metadata improves **docs visibility**.  

- Combine with `Query` for stricter validation.
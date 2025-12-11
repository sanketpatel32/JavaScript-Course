# 🔗 Path Parameters & Query Parameters in FastAPI

  

FastAPI makes it easy to handle both **path parameters** (part of the URL)  

and **query parameters** (after the `?` in the URL).

  

---

  

## 🟨 Path Parameters

Path parameters are defined inside the route URL using `{}`.  

They are automatically validated and converted to the correct type.

  

**Example:**

```python

from fastapi import FastAPI

  

app = FastAPI()

  

@app.get("/items/{item_id}")

def read_item(item_id: int):

    return {"item_id": item_id}

```

  

➡️ `http://127.0.0.1:8000/items/10`  

Response:

```json

{"item_id": 10}

```

  

- `item_id` is automatically parsed as **int**.  

- If you pass a string → FastAPI raises a **422 Unprocessable Entity** error.  

  

---

  

## 🟩 Query Parameters

Query parameters are key-value pairs after `?` in the URL.  

They are defined as function parameters without being part of the path.

  

**Example:**

```python

@app.get("/items/")

def read_items(skip: int = 0, limit: int = 10):

    return {"skip": skip, "limit": limit}

```

  

➡️ `http://127.0.0.1:8000/items/?skip=5&limit=20`  

Response:

```json

{"skip": 5, "limit": 20}

```

  

- Query parameters are **optional** if given default values.  

- You can combine multiple query params.  

  

---

  

## 🟦 Combining Path + Query Parameters

You can mix both in a single endpoint.

  

**Example:**

```python

@app.get("/users/{user_id}/items")

def get_user_items(user_id: int, q: str | None = None):

    return {"user_id": user_id, "query": q}

```

  

➡️ `http://127.0.0.1:8000/users/42/items?q=laptop`  

Response:

```json

{"user_id": 42, "query": "laptop"}

```

  

---

  

## 🟪 Validation with Types

FastAPI validates both **path** and **query params** using type hints.

  

```python

@app.get("/search/")

def search_items(keyword: str, max_results: int = 5):

    return {"keyword": keyword, "max_results": max_results}

```

  

➡️ `http://127.0.0.1:8000/search/?keyword=phone&max_results=3`  

Response:

```json

{"keyword": "phone", "max_results": 3}

```

  

- `keyword` is required (no default).  

- `max_results` is optional (default = 5).  

  

---

  

## 🎯 Summary

- **Path params** → part of URL (`/items/{id}`), required.  

- **Query params** → after `?` (`?skip=10&limit=5`), often optional.  

- Type hints ensure **auto-validation**.  

- Combine them for flexible APIs.
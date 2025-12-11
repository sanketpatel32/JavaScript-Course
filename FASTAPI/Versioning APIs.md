# 🔢 Versioning APIs in FastAPI (v1, v2 Structure)

  

As projects grow, APIs evolve.  

**Versioning** helps you support multiple versions of an API simultaneously without breaking existing clients.

  

---

  

## 🟨 Why Version APIs?

- Backward compatibility → old clients still work.  

- Incremental updates → release new features without breaking old ones.  

- Controlled migration → gradually move clients to new APIs.  

  

---

  

## 🟩 Common Versioning Strategies

1. **Path Versioning (most common)**  

   `/api/v1/users` → `/api/v2/users`  

2. **Header Versioning**  

   Clients send version in header (`X-API-Version: 2`).  

3. **Query Param Versioning**  

   `/users?version=2`  

  

👉 Path versioning is the most widely used and **FastAPI-friendly**.  

  

---

  

## 🟦 Project Structure for Versioning

  

```

app/

├── main.py

├── api/

│   ├── v1/

│   │   ├── users.py

│   │   └── items.py

│   └── v2/

│       └── users.py

```

  

---

  

## 🟪 Example: Versioned Routers

  

**api/v1/users.py**

```python

from fastapi import APIRouter

  

router = APIRouter()

  

@router.get("/users")

def get_users_v1():

    return [{"id": 1, "name": "Alice"}]

```

  

**api/v2/users.py**

```python

from fastapi import APIRouter

  

router = APIRouter()

  

@router.get("/users")

def get_users_v2():

    return [{"id": 1, "name": "Alice", "email": "alice@mail.com"}]

```

  

---

  

## 🟫 main.py (Including Versioned Routers)

```python

from fastapi import FastAPI

from app.api.v1 import users as users_v1

from app.api.v2 import users as users_v2

  

app = FastAPI(title="Versioned API")

  

# Version 1

app.include_router(users_v1.router, prefix="/api/v1", tags=["v1-users"])

  

# Version 2

app.include_router(users_v2.router, prefix="/api/v2", tags=["v2-users"])

```

  

➡️ Endpoints:  

- `GET /api/v1/users`  

- `GET /api/v2/users`  

  

Docs will show both sets of routes under different tags.  

  

---

  

## 🟧 Header-Based Versioning (Alternative)

```python

from fastapi import FastAPI, Header, HTTPException

  

app = FastAPI()

  

@app.get("/users")

def get_users(x_api_version: int = Header(1)):

    if x_api_version == 1:

        return [{"id": 1, "name": "Alice"}]

    elif x_api_version == 2:

        return [{"id": 1, "name": "Alice", "email": "alice@mail.com"}]

    else:

        raise HTTPException(status_code=400, detail="Invalid API version")

```

  

➡️ Clients specify version with:  

`curl -H "X-API-Version: 2" http://127.0.0.1:8000/users`  

  

---

  

## 🟪 Best Practices

- Prefer **path versioning** for simplicity & docs support.  

- Keep **old versions stable** (no breaking changes).  

- Deprecate old versions gradually (add warnings before removal).  

- Group routers by version folders for clarity.  

  

---

  

## 🎯 Summary

- Use `/api/v1/` and `/api/v2/` structure for clean versioning.  

- Each version lives in its own router/module.  

- Alternative = **header-based versioning**.  

- Maintain backward compatibility until clients migrate.
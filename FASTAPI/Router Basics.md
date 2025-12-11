# 🔀 Router Basics in FastAPI (`APIRouter`, Modular Routes)

  

In large apps, keeping all routes in `main.py` becomes unmanageable.  

FastAPI provides **APIRouter** for **modular, organized routing**.

  

---

  

## 🟨 Why Use Routers?

- Keeps routes grouped by feature (users, items, auth).  

- Easier to scale and maintain.  

- Supports versioning (`/api/v1`, `/api/v2`).  

- Allows reusability across projects.  

  

---

  

## 🟩 Basic Router Example

**users.py**

```python

from fastapi import APIRouter

  

router = APIRouter()

  

@router.get("/users/")

def get_users():

    return [{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}]

```

  

**main.py**

```python

from fastapi import FastAPI

from app.api.v1 import users

  

app = FastAPI()

  

# include router

app.include_router(users.router)

```

  

➡️ Endpoint: `GET /users/`  

  

---

  

## 🟦 Router with Prefix & Tags

You can add a prefix to all routes in a router.

  

**items.py**

```python

from fastapi import APIRouter

  

router = APIRouter(prefix="/items", tags=["Items"])

  

@router.get("/")

def get_items():

    return [{"id": 1, "name": "Laptop"}, {"id": 2, "name": "Phone"}]

```

  

**main.py**

```python

from fastapi import FastAPI

from app.api.v1 import items

  

app = FastAPI()

app.include_router(items.router)

```

  

➡️ Endpoint: `GET /items/`  

➡️ Docs grouped under **Items**  

  

---

  

## 🟪 Router with Dependencies

You can enforce dependencies at the router level.

  

```python

from fastapi import APIRouter, Depends

  

def get_token_header(x_token: str):

    if x_token != "secret":

        raise HTTPException(status_code=400, detail="Invalid X-Token")

  

router = APIRouter(

    prefix="/secure",

    tags=["Secure"],

    dependencies=[Depends(get_token_header)],

)

  

@router.get("/data")

def read_secure_data():

    return {"message": "Secure data access granted"}

```

  

➡️ All routes in this router require `X-Token` header.  

  

---

  

## 🟫 Organizing by Version

```

app/

├── api/

│   ├── v1/

│   │   ├── users.py

│   │   └── items.py

│   └── v2/

│       └── users.py

```

  

**main.py**

```python

from fastapi import FastAPI

from app.api.v1 import users as users_v1

from app.api.v2 import users as users_v2

  

app = FastAPI()

app.include_router(users_v1.router, prefix="/api/v1")

app.include_router(users_v2.router, prefix="/api/v2")

```

  

➡️ Access APIs at `/api/v1/users` and `/api/v2/users`  

  

---

  

## 🎯 Summary

- Use `APIRouter` for modular, maintainable routing.  

- Add **prefixes** for clean URLs.  

- Use **tags** for better docs.  

- Apply **dependencies** at router level.  

- Organize routes by **versioning** for long-term projects.
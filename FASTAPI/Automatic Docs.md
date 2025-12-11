# 📑 Automatic Docs in FastAPI (Swagger UI & ReDoc)

  

One of FastAPI’s superpowers = **automatic API documentation**.  

Docs are generated from your routes, type hints, and Pydantic models using **OpenAPI standard**.

  

---

  

## 🟨 Swagger UI

- Default interactive documentation at `/docs`  

- Lets you test endpoints directly from the browser  

  

➡️ Example:  

`http://127.0.0.1:8000/docs`  

  

You’ll see all endpoints, parameters, and request/response models.  

  

---

  

## 🟩 ReDoc

- Alternative API docs at `/redoc`  

- Cleaner for reading large APIs  

- Not interactive (read-only)  

  

➡️ Example:  

`http://127.0.0.1:8000/redoc`  

  

---

  

## 🟦 Example: Endpoint + Docs

```python

from fastapi import FastAPI

from pydantic import BaseModel

  

app = FastAPI(title="Shop API", version="1.0.0")

  

class Item(BaseModel):

    name: str

    price: float

    is_offer: bool | None = None

  

@app.post("/items/", response_model=Item)

def create_item(item: Item):

    return item

```

  

- Automatically appears in **Swagger UI** and **ReDoc**.  

- Models show validation rules and example payloads.  

  

---

  

## 🟪 Customizing Docs

You can configure title, description, version, tags.

  

```python

app = FastAPI(

    title="E-Commerce API",

    description="API for managing products and orders",

    version="2.0.0",

    docs_url="/swagger",

    redoc_url="/documentation"

)

```

  

➡️ Swagger UI → `/swagger`  

➡️ ReDoc → `/documentation`  

  

---

  

## 🟫 Adding Tags to Endpoints

Group endpoints using `tags`.

  

```python

@app.get("/users/", tags=["Users"])

def get_users():

    return [{"id": 1, "name": "Alice"}]

  

@app.get("/items/", tags=["Items"])

def get_items():

    return [{"id": 1, "name": "Laptop"}]

```

  

➡️ Docs will display endpoints grouped under **Users** and **Items**.  

  

---

  

## 🟧 Adding Examples

Pydantic models allow examples for better docs.

  

```python

class Item(BaseModel):

    name: str

    price: float

  

    class Config:

        schema_extra = {

            "example": {"name": "Laptop", "price": 1200.50}

        }

```

  

➡️ Docs show example request bodies automatically.  

  

---

  

## 🎯 Summary

- `/docs` → Swagger UI (interactive)  

- `/redoc` → ReDoc (read-only)  

- Customize with **title, description, version, tags**  

- Add **examples** via Pydantic for better UX
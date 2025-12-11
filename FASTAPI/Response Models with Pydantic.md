# 📤 Response Models with Pydantic in FastAPI

  

FastAPI uses **Pydantic models** not just for request validation,  

but also for **response models** to ensure consistent, type-safe outputs.

  

---

  

## 🟨 Basic Response Model

Use `response_model` in route decorators to define the output schema.

  

```python

from fastapi import FastAPI

from pydantic import BaseModel

  

app = FastAPI()

  

class Item(BaseModel):

    name: str

    price: float

    is_offer: bool | None = None

  

@app.get("/items/{item_id}", response_model=Item)

def get_item(item_id: int):

    return {"name": "Laptop", "price": 1200.50, "is_offer": True}

```

  

➡️ Response is validated and serialized into the `Item` model.  

➡️ Even if extra fields are returned → FastAPI filters them out.  

  

---

  

## 🟩 Response Model Filtering

If your function returns extra fields, FastAPI enforces the schema.

  

```python

@app.get("/items/{item_id}", response_model=Item)

def get_item(item_id: int):

    return {"name": "Laptop", "price": 1200.50, "is_offer": True, "extra": "ignored"}

```

  

➡️ Actual response:

```json

{"name": "Laptop", "price": 1200.5, "is_offer": true}

```

  

---

  

## 🟦 List of Response Models

You can return lists of objects.

  

```python

@app.get("/items/", response_model=list[Item])

def get_items():

    return [

        {"name": "Laptop", "price": 1200.50, "is_offer": True},

        {"name": "Phone", "price": 800.00, "is_offer": False}

    ]

```

  

➡️ Response:

```json

[

  {"name": "Laptop", "price": 1200.5, "is_offer": true},

  {"name": "Phone", "price": 800.0, "is_offer": false}

]

```

  

---

  

## 🟪 Response Model with Aliases & Config

You can rename fields or control serialization.

  

```python

class Item(BaseModel):

    name: str

    price: float

  

    class Config:

        orm_mode = True  # for returning ORM objects

        schema_extra = {

            "example": {"name": "Laptop", "price": 1200.50}

        }

```

  

- `orm_mode = True` → allows returning ORM models directly (e.g., SQLAlchemy).  

- `schema_extra` → adds examples in OpenAPI docs.  

  

---

  

## 🟫 Partial Responses with `response_model_exclude`

Control what fields to include/exclude.

  

```python

@app.get("/items/{item_id}", response_model=Item, response_model_exclude={"price"})

def get_item(item_id: int):

    return {"name": "Laptop", "price": 1200.50}

```

  

➡️ Response:

```json

{"name": "Laptop"}

```

  

---

  

## 🎯 Summary

- Use `response_model` for consistent API outputs.  

- FastAPI filters out unwanted fields.  

- Supports lists, nested models, aliases, and ORM objects.  

- You can exclude/include fields dynamically.
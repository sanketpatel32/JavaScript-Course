# ✅ Pydantic Models for Validation in FastAPI

  

FastAPI uses **Pydantic** models for **data validation** and **serialization**.  

They ensure incoming requests and outgoing responses are **type-safe** and **well-structured**.

  

---

  

## 🟨 Defining a Basic Pydantic Model

```python

from pydantic import BaseModel

  

class Item(BaseModel):

    name: str

    price: float

    is_offer: bool | None = None

```

  

- Inherits from `BaseModel`.  

- Fields use Python **type hints** (`str`, `float`, `bool`).  

- Optional fields → use `Optional` or `| None`.  

  

---

  

## 🟩 Using Model in Request Body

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

    return item

```

  

➡️ Request:

```json

{

  "name": "Laptop",

  "price": 1200.5

}

```

  

➡️ Response:

```json

{"name": "Laptop", "price": 1200.5, "is_offer": null}

```

  

---

  

## 🟦 Validation with Constraints

Use `Field()` for **extra validation**.

  

```python

from pydantic import BaseModel, Field

  

class User(BaseModel):

    name: str = Field(..., min_length=3, max_length=50)

    age: int = Field(..., gt=0, lt=120)

```

  

- `min_length`, `max_length` → string constraints.  

- `gt`, `lt` → numeric constraints.  

  

➡️ Invalid data → **422 error** automatically.  

  

---

  

## 🟪 Nested Models

You can embed models inside models.

  

```python

class Address(BaseModel):

    city: str

    zip: str

  

class User(BaseModel):

    name: str

    address: Address

```

  

➡️ Request:

```json

{

  "name": "Alice",

  "address": {"city": "NYC", "zip": "10001"}

}

```

  

---

  

## 🟫 Lists & Dicts in Models

```python

class Order(BaseModel):

    items: list[str]

    quantities: dict[str, int]

```

  

➡️ Request:

```json

{

  "items": ["apple", "banana"],

  "quantities": {"apple": 2, "banana": 5}

}

```

  

---

  

## 🟧 Custom Validators

Use `@validator` for custom validation logic.

  

```python

from pydantic import validator

  

class User(BaseModel):

    username: str

  

    @validator("username")

    def no_spaces(cls, v):

        if " " in v:

            raise ValueError("Username must not contain spaces")

        return v

```

  

➡️ Invalid request → 422 error.  

  

---

  

## 🟨 Model Config (Serialization)

Control how models behave.

  

```python

class User(BaseModel):

    id: int

    name: str

  

    class Config:

        orm_mode = True  # Allow returning ORM objects directly

        schema_extra = {

            "example": {"id": 1, "name": "Alice"}

        }

```

  

- `orm_mode` → supports SQLAlchemy objects.  

- `schema_extra` → adds examples in docs.  

  

---

  

## 🎯 Summary

- Define request/response schemas with **BaseModel**.  

- Use `Field()` for validation constraints.  

- Support for **nested models, lists, dicts**.  

- Custom validation with `@validator`.  

- Use `Config` for ORM + OpenAPI examples.
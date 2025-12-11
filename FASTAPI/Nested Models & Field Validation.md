# 🏗️ Nested Models & Field Validation in FastAPI (Pydantic)

  

FastAPI with **Pydantic** supports **nested models** and powerful **field validation**.  

This helps build clean, structured request/response schemas.

  

---

  

## 🟨 Nested Models Example

You can embed Pydantic models inside other models.

  

```python

from pydantic import BaseModel

  

class Address(BaseModel):

    city: str

    zip: str

  

class User(BaseModel):

    id: int

    name: str

    address: Address

```

  

➡️ Request:

```json

{

  "id": 1,

  "name": "Alice",

  "address": {"city": "New York", "zip": "10001"}

}

```

  

➡️ Response:

```json

{"id": 1, "name": "Alice", "address": {"city": "New York", "zip": "10001"}}

```

  

---

  

## 🟩 List of Nested Models

```python

class Order(BaseModel):

    id: int

    items: list[Address]

```

  

➡️ Request:

```json

{

  "id": 1,

  "items": [

    {"city": "NYC", "zip": "10001"},

    {"city": "LA", "zip": "90001"}

  ]

}

```

  

---

  

## 🟦 Field Validation with `Field()`

Use `Field()` for extra constraints.

  

```python

from pydantic import BaseModel, Field

  

class Product(BaseModel):

    name: str = Field(..., min_length=3, max_length=50)

    price: float = Field(..., gt=0, description="Price must be positive")

    in_stock: bool = True

```

  

➡️ Constraints:  

- `min_length`, `max_length` for strings.  

- `gt` (greater than), `lt` (less than) for numbers.  

- `description` → visible in docs.  

  

---

  

## 🟪 Field with Aliases

You can use different field names in the request vs. code.

  

```python

class User(BaseModel):

    full_name: str = Field(..., alias="fullName")

```

  

➡️ Request:

```json

{"fullName": "Alice Wonderland"}

```

  

➡️ Internally → `user.full_name`  

  

---

  

## 🟫 Combining Nested Models + Validation

```python

class Item(BaseModel):

    name: str = Field(..., min_length=2)

    price: float = Field(..., gt=0)

  

class Order(BaseModel):

    id: int

    items: list[Item]

```

  

➡️ Request:

```json

{

  "id": 101,

  "items": [

    {"name": "Laptop", "price": 1200.5},

    {"name": "P", "price": -10}  # ❌ Invalid

  ]

}

```

  

FastAPI returns **422 Unprocessable Entity** with validation errors.  

  

---

  

## 🎯 Summary

- Nested models → organize structured JSON.  

- Lists of nested models are supported.  

- `Field()` provides powerful validation (length, gt/lt, alias).  

- Invalid data → **422 error** automatically.
# ⚖️ Custom Validation & Error Messages in FastAPI (Pydantic)

  

FastAPI uses **Pydantic** for validation.  

Beyond built-in constraints, you can define **custom validators** and **custom error messages**.

  

---

  

## 🟨 Field-Level Validation with `Field()`

```python

from pydantic import BaseModel, Field

  

class User(BaseModel):

    username: str = Field(..., min_length=3, max_length=20, description="Username must be 3–20 chars")

    age: int = Field(..., gt=0, lt=120, description="Age must be between 1–119")

```

  

➡️ Invalid input → FastAPI auto-generates error messages.  

  

---

  

## 🟩 Custom Error Messages with `con*` Types

```python

from pydantic import BaseModel, constr, conint

  

class Product(BaseModel):

    name: constr(min_length=3, max_length=50)  # custom string validator

    quantity: conint(gt=0, lt=100)             # custom int validator

```

  

- `constr` → constrained string.  

- `conint` → constrained integer.  

- Many more: `confloat`, `conlist`, etc.  

  

---

  

## 🟦 Custom Validation with `@validator`

Use `@validator` to apply logic on individual fields.

  

```python

from pydantic import BaseModel, validator

  

class User(BaseModel):

    username: str

    email: str

  

    @validator("username")

    def username_no_spaces(cls, v):

        if " " in v:

            raise ValueError("Username must not contain spaces")

        return v

  

    @validator("email")

    def email_must_contain_at(cls, v):

        if "@" not in v:

            raise ValueError("Invalid email address")

        return v

```

  

➡️ Returns `422 Unprocessable Entity` with custom messages.  

  

---

  

## 🟪 Root Validator (Cross-Field Validation)

Validate **multiple fields together**.

  

```python

from pydantic import BaseModel, root_validator

  

class PasswordModel(BaseModel):

    password: str

    confirm_password: str

  

    @root_validator

    def passwords_match(cls, values):

        pw, confirm = values.get("password"), values.get("confirm_password")

        if pw != confirm:

            raise ValueError("Passwords do not match")

        return values

```

  

➡️ Ensures `password == confirm_password`.  

  

---

  

## 🟫 Custom Error Responses

FastAPI allows overriding default error handler.

  

```python

from fastapi import FastAPI, Request

from fastapi.responses import JSONResponse

from pydantic import BaseModel

  

app = FastAPI()

  

class Item(BaseModel):

    name: str

  

@app.exception_handler(ValueError)

async def value_error_handler(request: Request, exc: ValueError):

    return JSONResponse(status_code=400, content={"detail": str(exc)})

```

  

➡️ Raises `400 Bad Request` with custom JSON.  

  

---

  

## 🟧 Example Combined

```python

class RegisterUser(BaseModel):

    username: str = Field(..., min_length=3)

    email: str

    password: str

    confirm_password: str

  

    @validator("email")

    def validate_email(cls, v):

        if not v.endswith("@example.com"):

            raise ValueError("Only @example.com emails allowed")

        return v

  

    @root_validator

    def check_passwords(cls, values):

        if values.get("password") != values.get("confirm_password"):

            raise ValueError("Passwords must match")

        return values

```

  

➡️ Request with wrong email or mismatched password → **422 error with custom messages**.  

  

---

  

## 🎯 Summary

- Use `Field()` and constrained types for basic validation.  

- Use `@validator` for single-field custom logic.  

- Use `@root_validator` for cross-field validation.  

- Override exception handlers for custom error responses.
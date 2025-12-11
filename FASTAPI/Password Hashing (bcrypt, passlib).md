# 🔒 Password Hashing in FastAPI (bcrypt, passlib)

  

Storing plaintext passwords is **insecure**.  

FastAPI uses **Passlib** with `bcrypt` to hash and verify passwords safely.

  

---

  

## 🟨 Install Dependencies

```bash

pip install passlib[bcrypt]

```

  

---

  

## 🟩 Setup Password Context

```python

from passlib.context import CryptContext

  

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

```

  

- `schemes=["bcrypt"]` → use bcrypt for hashing.  

- `deprecated="auto"` → future-proofing (rotate hashes if needed).  

  

---

  

## 🟦 Hashing a Password

```python

def hash_password(password: str) -> str:

    return pwd_context.hash(password)

```

  

➡️ Example:

```python

hashed = hash_password("mysecret")

print(hashed)  

# $2b$12$k6y... (randomized each time)

```

  

- Hash is **different each time** (due to salt).  

- Still verifies correctly.  

  

---

  

## 🟪 Verifying a Password

```python

def verify_password(plain_password: str, hashed_password: str) -> bool:

    return pwd_context.verify(plain_password, hashed_password)

```

  

➡️ Example:

```python

verify_password("mysecret", hashed)  # ✅ True

verify_password("wrongpass", hashed) # ❌ False

```

  

---

  

## 🟫 Using in User Model (Example)

```python

from sqlalchemy import Column, Integer, String

from app.db.session import Base

  

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    email = Column(String, unique=True, index=True, nullable=False)

    hashed_password = Column(String, nullable=False)

```

  

---

  

## 🟧 Secure User Registration

```python

from fastapi import FastAPI, Depends

from sqlalchemy.orm import Session

from app.db.session import get_db

from app.models.user import User

from app.auth.hashing import hash_password

  

app = FastAPI()

  

@app.post("/register/")

def register(email: str, password: str, db: Session = Depends(get_db)):

    user = User(email=email, hashed_password=hash_password(password))

    db.add(user)

    db.commit()

    db.refresh(user)

    return {"email": user.email}

```

  

---

  

## 🟨 Secure Login

```python

from app.auth.hashing import verify_password

  

@app.post("/login/")

def login(email: str, password: str, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.email == email).first()

    if not user or not verify_password(password, user.hashed_password):

        return {"error": "Invalid credentials"}

    return {"message": "Login successful"}

```

  

---

  

## 🟦 Best Practices

- Always hash passwords before saving.  

- Use **bcrypt** (well-tested, strong).  

- Never log or return plaintext passwords.  

- Use environment variables for config (e.g., salt rounds if configurable).  

- Rotate password hashes if algorithm is updated.  

  

---

  

## 🎯 Summary

- Use `passlib[bcrypt]` for hashing & verifying.  

- `hash_password()` → store hashed version.  

- `verify_password()` → check login attempts.  

- Store only `hashed_password` in DB.  

- Never expose plaintext passwords.
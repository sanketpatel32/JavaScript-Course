# 🔑 OAuth2 & JWT Authentication in FastAPI

  

FastAPI provides built-in support for **OAuth2** with **JWT tokens** for secure authentication.  

This is the standard way to protect APIs in production.

  

---

  

## 🟨 Install Dependencies

```bash

pip install python-jose[cryptography] passlib[bcrypt] python-multipart

```

- `python-jose` → sign/verify JWTs.  

- `passlib[bcrypt]` → password hashing.  

- `python-multipart` → form parsing for login.  

  

---

  

## 🟩 Project Structure

```

app/

├── main.py

├── auth/

│   ├── jwt_handler.py      # encode/decode JWT

│   ├── oauth2.py           # OAuth2PasswordBearer setup

│   └── hashing.py          # password hashing

└── users/

    ├── models.py

    ├── schemas.py

    └── routes.py

```

  

---

  

## 🟦 Password Hashing (`hashing.py`)

```python

from passlib.context import CryptContext

  

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

  

def hash_password(password: str) -> str:

    return pwd_context.hash(password)

  

def verify_password(plain: str, hashed: str) -> bool:

    return pwd_context.verify(plain, hashed)

```

  

---

  

## 🟪 JWT Utility (`jwt_handler.py`)

```python

from datetime import datetime, timedelta

from jose import JWTError, jwt

  

SECRET_KEY = "supersecretkey"

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 30

  

def create_access_token(data: dict, expires_delta: timedelta | None = None):

    to_encode = data.copy()

    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))

    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

  

def verify_access_token(token: str):

    try:

        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        return payload

    except JWTError:

        return None

```

  

---

  

## 🟫 OAuth2 Dependency (`oauth2.py`)

```python

from fastapi.security import OAuth2PasswordBearer

  

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

```

  

- Clients must call `/auth/login` to get a token.  

- Then pass `Authorization: Bearer <token>` in requests.  

  

---

  

## 🟧 User Schema (`schemas.py`)

```python

from pydantic import BaseModel, EmailStr

  

class UserCreate(BaseModel):

    email: EmailStr

    password: str

  

class UserResponse(BaseModel):

    id: int

    email: EmailStr

  

    class Config:

        orm_mode = True

  

class Token(BaseModel):

    access_token: str

    token_type: str = "bearer"

```

  

---

  

## 🟨 Login & Token Route (`routes.py`)

```python

from fastapi import APIRouter, Depends, HTTPException, status

from fastapi.security import OAuth2PasswordRequestForm

from app.auth.hashing import verify_password

from app.auth.jwt_handler import create_access_token

from app.db.session import get_db

from app.models.user import User

from sqlalchemy.orm import Session

  

router = APIRouter(prefix="/auth", tags=["Auth"])

  

@router.post("/login")

def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):

    user = db.query(User).filter(User.email == form_data.username).first()

    if not user or not verify_password(form_data.password, user.password):

        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    token = create_access_token({"sub": user.email})

    return {"access_token": token, "token_type": "bearer"}

```

  

---

  

## 🟦 Protecting Routes

```python

from fastapi import Depends, HTTPException, status

from app.auth.oauth2 import oauth2_scheme

from app.auth.jwt_handler import verify_access_token

  

def get_current_user(token: str = Depends(oauth2_scheme)):

    payload = verify_access_token(token)

    if not payload:

        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")

    return payload

  

@app.get("/users/me")

def get_me(current_user=Depends(get_current_user)):

    return {"user": current_user}

```

  

➡️ Now `/users/me` requires a valid JWT.  

  

---

  

## 🟪 Token Expiry & Refresh

- `exp` claim ensures tokens expire automatically.  

- For refresh tokens → issue a long-lived token stored securely (DB/Redis).  

  

---

  

## 🟫 Best Practices

- Store `SECRET_KEY` in `.env`, not hardcoded.  

- Use short-lived access tokens + refresh tokens.  

- Hash passwords before storing (never plaintext).  

- Use HTTPS in production to protect tokens.  

- Revoke tokens when users log out/change password.  

  

---

  

## 🎯 Summary

- Use **OAuth2PasswordBearer** for authentication.  

- Generate JWTs with `python-jose`.  

- Secure passwords with `passlib`.  

- Protect routes with `Depends(get_current_user)`.  

- Always store secrets in `.env`.
# 📂 Recommended Folder Structure in FastAPI (Industrial Level)

  

For production-grade FastAPI apps, keeping code modular and organized is **critical**.  

This ensures **maintainability, scalability, and teamwork efficiency**.

  

---

  

## 🟨 Why Modular Structure?

- Keeps **routes, models, schemas, services, db logic** separate.  

- Makes testing & debugging easier.  

- Allows multiple developers to work on different layers.  

- Supports API versioning and microservices.

  

---

  

## 🟩 Recommended Folder Layout

  

```

project/

├── app/

│   ├── main.py              # Entrypoint (create FastAPI app here)

│   ├── api/                 # Routers (controllers)

│   │   ├── v1/              # API versioning

│   │   │   ├── users.py     # user routes

│   │   │   └── items.py     # item routes

│   ├── core/                # Core config & utilities

│   │   ├── config.py        # Pydantic settings, env configs

│   │   ├── security.py      # JWT, password hashing, RBAC

│   │   └── logging.py       # logging config

│   ├── models/              # Database models (SQLAlchemy)

│   │   └── user.py

│   ├── schemas/             # Pydantic schemas (request/response)

│   │   └── user.py

│   ├── services/            # Business logic layer

│   │   └── user_service.py

│   ├── db/                  # Database setup

│   │   ├── base.py          # Base = declarative_base()

│   │   ├── session.py       # DB session & engine

│   │   └── migrations/      # Alembic migrations

│   └── utils/               # Helper functions

│       └── password.py

├── tests/                   # Unit & integration tests

│   ├── test_users.py

│   └── test_items.py

├── .env                     # Environment variables

├── requirements.txt

└── README.md

```

  

---

  

## 🟦 Example: Router (api/v1/users.py)

```python

from fastapi import APIRouter, Depends

from app.schemas.user import UserCreate, UserResponse

from app.services.user_service import create_user

  

router = APIRouter(prefix="/users", tags=["Users"])

  

@router.post("/", response_model=UserResponse)

def register_user(user: UserCreate):

    return create_user(user)

```

  

---

  

## 🟪 Example: Schema (schemas/user.py)

```python

from pydantic import BaseModel, EmailStr

  

class UserCreate(BaseModel):

    name: str

    email: EmailStr

    password: str

  

class UserResponse(BaseModel):

    id: int

    name: str

    email: EmailStr

  

    class Config:

        orm_mode = True

```

  

---

  

## 🟫 Example: Model (models/user.py)

```python

from sqlalchemy import Column, Integer, String

from app.db.base import Base

  

class User(Base):

    __tablename__ = "users"

  

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    email = Column(String, unique=True, index=True, nullable=False)

    password = Column(String, nullable=False)

```

  

---

  

## 🟧 Example: Service (services/user_service.py)

```python

from app.models.user import User

from app.schemas.user import UserCreate

from app.db.session import SessionLocal

  

def create_user(user: UserCreate):

    db = SessionLocal()

    new_user = User(name=user.name, email=user.email, password=user.password)

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return new_user

```

  

---

  

## 🎯 Summary

- **Routers (api/)** → request/response layer (controllers).  

- **Schemas (schemas/)** → Pydantic models (validation).  

- **Models (models/)** → DB layer (SQLAlchemy).  

- **Services (services/)** → business logic.  

- **DB (db/)** → session & migrations.  

- **Core (core/)** → config, security, logging.
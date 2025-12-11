# 🗄️ SQLAlchemy with FastAPI

  

For production apps, FastAPI is often paired with **SQLAlchemy** for database access.  

SQLAlchemy provides ORM (Object Relational Mapping) + Core for writing SQL in Python.

  

---

  

## 🟨 Install Dependencies

```bash

pip install sqlalchemy psycopg2-binary alembic

```

- `sqlalchemy` → ORM and Core.  

- `psycopg2-binary` → PostgreSQL driver (use `aiosqlite` for SQLite).  

- `alembic` → DB migrations.  

  

---

  

## 🟩 Database Setup (`db/session.py`)

```python

from sqlalchemy import create_engine

from sqlalchemy.orm import sessionmaker, declarative_base

  

DATABASE_URL = "sqlite:///./test.db"  # or PostgreSQL/MySQL

  

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

```

  

- `engine` → manages DB connection.  

- `SessionLocal` → creates DB sessions.  

- `Base` → base class for ORM models.  

  

---

  

## 🟦 Define Models (`models/user.py`)

```python

from sqlalchemy import Column, Integer, String

from app.db.session import Base

  

class User(Base):

    __tablename__ = "users"

  

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    email = Column(String, unique=True, index=True, nullable=False)

    password = Column(String, nullable=False)

```

  

---

  

## 🟪 Create Tables

```python

from app.db.session import Base, engine

from app.models.user import User

  

Base.metadata.create_all(bind=engine)

```

  

➡️ Automatically creates DB tables.  

  

---

  

## 🟫 Dependency: Get DB Session

```python

from app.db.session import SessionLocal

  

def get_db():

    db = SessionLocal()

    try:

        yield db

    finally:

        db.close()

```

  

---

  

## 🟧 CRUD Operations with Dependency Injection

```python

from fastapi import Depends, FastAPI

from sqlalchemy.orm import Session

from app.db.session import get_db

from app.models.user import User

  

app = FastAPI()

  

@app.post("/users/")

def create_user(name: str, email: str, password: str, db: Session = Depends(get_db)):

    user = User(name=name, email=email, password=password)

    db.add(user)

    db.commit()

    db.refresh(user)

    return user

  

@app.get("/users/{user_id}")

def get_user(user_id: int, db: Session = Depends(get_db)):

    return db.query(User).filter(User.id == user_id).first()

```

  

---

  

## 🟨 Using Pydantic Schemas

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

  

➡️ Use `orm_mode = True` so Pydantic works with SQLAlchemy models.  

  

---

  

## 🟦 Alembic for Migrations

Initialize Alembic (in project root):

```bash

alembic init migrations

```

  

Configure `alembic.ini` with your DB URL.  

Update `env.py` to use your models’ `Base.metadata`.  

  

Run migrations:

```bash

alembic revision --autogenerate -m "create users table"

alembic upgrade head

```

  

---

  

## 🟪 Async SQLAlchemy (Optional)

With async support (`asyncpg`, `aiosqlite`):

  

```python

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession

from sqlalchemy.orm import sessionmaker

  

DATABASE_URL = "sqlite+aiosqlite:///./test.db"

  

engine = create_async_engine(DATABASE_URL, echo=True)

AsyncSessionLocal = sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)

```

  

---

  

## 🎯 Summary

- Define models with `Base = declarative_base()`.  

- Use `SessionLocal` with `Depends` for DB access.  

- CRUD operations handled via SQLAlchemy ORM.  

- Use **Alembic** for migrations.  

- Async SQLAlchemy supported for high-performance apps.
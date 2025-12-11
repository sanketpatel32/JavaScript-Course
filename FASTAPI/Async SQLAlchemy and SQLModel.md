# ⚡ Async SQLAlchemy & SQLModel in FastAPI

  

Modern FastAPI apps often use **async SQLAlchemy** or **SQLModel** (by Sebastián Ramírez, creator of FastAPI) for fully async database access.  

This improves scalability by avoiding blocking DB operations.

  

---

  

## 🟨 Install Dependencies

```bash

pip install sqlalchemy[asyncio] asyncpg psycopg2-binary sqlmodel

```

- `sqlalchemy[asyncio]` → async SQLAlchemy core & ORM.  

- `asyncpg` → async driver for PostgreSQL.  

- `sqlmodel` → Pydantic + SQLAlchemy hybrid for cleaner models.  

  

---

  

## 🟩 Async SQLAlchemy Engine & Session

```python

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession

from sqlalchemy.orm import sessionmaker, declarative_base

  

DATABASE_URL = "postgresql+asyncpg://user:password@localhost:5432/mydb"

  

engine = create_async_engine(DATABASE_URL, echo=True, future=True)

AsyncSessionLocal = sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)

Base = declarative_base()

  

# Dependency

async def get_db():

    async with AsyncSessionLocal() as session:

        yield session

```

  

---

  

## 🟦 Async ORM Model

```python

from sqlalchemy import Column, Integer, String

  

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, index=True)

    email = Column(String, unique=True, index=True, nullable=False)

```

  

---

  

## 🟪 Using AsyncSession in Routes

```python

from fastapi import FastAPI, Depends

from sqlalchemy.ext.asyncio import AsyncSession

from sqlalchemy.future import select

from app.db import get_db, User

  

app = FastAPI()

  

@app.post("/users/")

async def create_user(name: str, email: str, db: AsyncSession = Depends(get_db)):

    user = User(name=name, email=email)

    db.add(user)

    await db.commit()

    await db.refresh(user)

    return user

  

@app.get("/users/")

async def get_users(db: AsyncSession = Depends(get_db)):

    result = await db.execute(select(User))

    return result.scalars().all()

```

  

---

  

## 🟫 SQLModel Basics

SQLModel merges **Pydantic models** with **SQLAlchemy ORM**.

  

```python

from sqlmodel import SQLModel, Field

  

class User(SQLModel, table=True):

    id: int | None = Field(default=None, primary_key=True)

    name: str

    email: str

```

  

- `table=True` → marks model as SQL table.  

- Inherits from Pydantic → auto validation & serialization.  

  

---

  

## 🟧 Async SQLModel Engine & Session

```python

from sqlmodel import SQLModel

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession

from sqlalchemy.orm import sessionmaker

  

DATABASE_URL = "postgresql+asyncpg://user:password@localhost:5432/mydb"

engine = create_async_engine(DATABASE_URL, echo=True)

AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

  

async def init_db():

    async with engine.begin() as conn:

        await conn.run_sync(SQLModel.metadata.create_all)

```

  

---

  

## 🟨 Example CRUD with SQLModel

```python

from fastapi import Depends

from sqlmodel import select

  

@app.post("/users/")

async def create_user(user: User, db: AsyncSession = Depends(get_db)):

    db.add(user)

    await db.commit()

    await db.refresh(user)

    return user

  

@app.get("/users/")

async def read_users(db: AsyncSession = Depends(get_db)):

    result = await db.execute(select(User))

    return result.scalars().all()

```

  

---

  

## 🟦 Migration Support

SQLModel works with **Alembic** (same as SQLAlchemy).  

Update `env.py`:

```python

from sqlmodel import SQLModel

target_metadata = SQLModel.metadata

```

  

---

  

## 🟪 Best Practices

- Use **AsyncSession** always in async routes.  

- Use `SQLModel` for simpler CRUD apps, SQLAlchemy ORM for complex enterprise logic.  

- Keep session lifetime **short** (per-request).  

- Run migrations via Alembic with `SQLModel.metadata`.  

- Use connection pooling with async engines (`asyncpg`).  

  

---

  

## 🎯 Summary

- **Async SQLAlchemy** → async ORM, scalable DB queries.  

- **SQLModel** → combines SQLAlchemy + Pydantic → fewer boilerplates.  

- Use `AsyncSession` dependency injection in FastAPI.  

- Works with Alembic migrations.
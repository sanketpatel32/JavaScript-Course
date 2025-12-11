# 🏛️ Repository Pattern & Services Layer in FastAPI

  

In production apps, directly writing DB logic in routes leads to **spaghetti code**.  

The **Repository Pattern + Services Layer** organizes your project into **clean, testable layers**.

  

---

  

## 🟨 Why Use Repository Pattern?

- Separation of concerns → routes don’t know DB details.  

- Easier to swap databases (Postgres → MongoDB).  

- Unit testing without touching real DB.  

- Cleaner architecture for large projects.  

  

---

  

## 🟩 Project Structure

```

app/

├── api/

│   └── v1/

│       └── users.py       # Routes

├── models/

│   └── user.py            # SQLAlchemy ORM models

├── schemas/

│   └── user.py            # Pydantic models

├── repositories/

│   └── user_repo.py       # DB operations (CRUD)

├── services/

│   └── user_service.py    # Business logic

└── db/

    └── session.py         # DB session

```

  

---

  

## 🟦 Repository Layer (DB Access)

```python

# repositories/user_repo.py

from sqlalchemy.orm import Session

from app.models.user import User

from app.schemas.user import UserCreate

  

class UserRepository:

    def __init__(self, db: Session):

        self.db = db

  

    def get_by_id(self, user_id: int):

        return self.db.query(User).filter(User.id == user_id).first()

  

    def create(self, user: UserCreate):

        db_user = User(name=user.name, email=user.email, password=user.password)

        self.db.add(db_user)

        self.db.commit()

        self.db.refresh(db_user)

        return db_user

```

  

---

  

## 🟪 Service Layer (Business Logic)

```python

# services/user_service.py

from app.repositories.user_repo import UserRepository

from app.schemas.user import UserCreate

  

class UserService:

    def __init__(self, user_repo: UserRepository):

        self.user_repo = user_repo

  

    def register_user(self, user: UserCreate):

        # Example: add business rules before saving

        if "@example.com" not in user.email:

            raise ValueError("Only @example.com emails allowed")

        return self.user_repo.create(user)

```

  

---

  

## 🟫 Route Layer (API)

```python

# api/v1/users.py

from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.db.session import get_db

from app.repositories.user_repo import UserRepository

from app.services.user_service import UserService

from app.schemas.user import UserCreate, UserResponse

  

router = APIRouter()

  

@router.post("/users/", response_model=UserResponse)

def create_user(user: UserCreate, db: Session = Depends(get_db)):

    repo = UserRepository(db)

    service = UserService(repo)

    return service.register_user(user)

```

  

➡️ Route → Service → Repository → Database.  

  

---

  

## 🟧 Pydantic Schemas

```python

# schemas/user.py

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

  

## 🟨 Benefits of This Structure

- **Routes** → Only handle HTTP.  

- **Services** → Contain business logic.  

- **Repositories** → Contain DB logic.  

- **Schemas** → Define request/response validation.  

  

---

  

## 🟦 Example Flow

1. API request hits `/users/`.  

2. Route calls `UserService`.  

3. `UserService` applies business rules.  

4. Service calls `UserRepository`.  

5. Repository executes DB queries.  

6. Result returned → schema validated → response.  

  

---

  

## 🎯 Summary

- Repository = DB access layer.  

- Service = Business logic layer.  

- API routes stay thin, only orchestrating requests.  

- Improves testability, scalability, and maintainability.
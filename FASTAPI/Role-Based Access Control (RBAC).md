# 🛡️ Role-Based Access Control (RBAC) in FastAPI

  

Role-Based Access Control (RBAC) allows restricting access to APIs based on **user roles**.  

It builds on top of **JWT authentication** by adding role claims inside the token.

  

---

  

## 🟨 Use Cases

- Admin-only routes (user management, analytics).  

- Role-based dashboards (customer vs seller).  

- Fine-grained permissions (read-only, editor, super-admin).  

  

---

  

## 🟩 Adding Roles to User Model

```python

from sqlalchemy import Column, Integer, String

from app.db.session import Base

  

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    email = Column(String, unique=True, index=True, nullable=False)

    hashed_password = Column(String, nullable=False)

    role = Column(String, default="user")  # user, admin, etc.

```

  

---

  

## 🟦 Include Role in JWT

```python

from app.auth.jwt_handler import create_access_token

  

def login_user(user):

    token = create_access_token({"sub": user.email, "role": user.role})

    return {"access_token": token, "token_type": "bearer"}

```

  

➡️ JWT now contains `role`.  

  

---

  

## 🟪 Extract Role from Token

```python

from fastapi import Depends, HTTPException, status

from app.auth.oauth2 import oauth2_scheme

from app.auth.jwt_handler import verify_access_token

  

def get_current_user(token: str = Depends(oauth2_scheme)):

    payload = verify_access_token(token)

    if not payload:

        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")

    return payload

```

  

---

  

## 🟫 Role-Based Dependency

```python

def role_required(required_roles: list[str]):

    def wrapper(current_user=Depends(get_current_user)):

        if current_user.get("role") not in required_roles:

            raise HTTPException(

                status_code=status.HTTP_403_FORBIDDEN,

                detail="Not enough permissions"

            )

        return current_user

    return wrapper

```

  

---

  

## 🟧 Protecting Routes by Role

```python

from fastapi import APIRouter, Depends

  

router = APIRouter()

  

@router.get("/admin-dashboard")

def admin_dashboard(current_user=Depends(role_required(["admin"]))):

    return {"message": "Welcome Admin!"}

  

@router.get("/user-dashboard")

def user_dashboard(current_user=Depends(role_required(["user", "admin"]))):

    return {"message": f"Welcome {current_user['sub']}!"}

```

  

- Admin route only accessible to role = "admin".  

- User route accessible to both user & admin.  

  

---

  

## 🟨 Fine-Grained Permissions

Instead of only roles, you can add **permissions list** to JWT.  

  

```python

def create_access_token(data: dict):

    data.update({"permissions": ["read:items", "write:items"]})

    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)

```

  

➡️ `permissions_required(["write:items"])` → restricts to users with that permission.  

  

---

  

## 🟦 Best Practices

- Keep role definitions simple (`user`, `admin`, `super_admin`).  

- For complex apps, prefer **permissions-based access control (PBAC)**.  

- Never trust client input → always validate role from **JWT claims**.  

- Rotate tokens after role changes.  

- Use middleware or dependencies to avoid repeating role checks.  

  

---

  

## 🎯 Summary

- Store `role` in DB and add it to JWT claims.  

- Use `role_required()` dependency to protect routes.  

- Support multiple roles per route.  

- For fine-grained access → use **permissions claims**.  

- Enforce RBAC on **server-side only** (never rely on frontend checks).
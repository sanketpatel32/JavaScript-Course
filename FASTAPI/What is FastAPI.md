# ⚡ What is FastAPI (ASGI, Starlette, Pydantic)

  

FastAPI is a **modern, fast, Python web framework** for building APIs and backend services.  

It is designed for **performance, productivity, and type-safety**.

  

---

  

## 🚀 Key Features

- **High Performance**: Built on top of **ASGI** (Asynchronous Server Gateway Interface).  

- **Type-Safe & Auto-Docs**: Uses Python type hints + **Pydantic** for validation.  

- **Batteries Included**: Automatic generation of Swagger UI & ReDoc.  

- **Async-First**: Handles concurrency natively with `async/await`.  

- **Production Ready**: Used in microservices, ML model deployment, high-scale APIs.  

  

---

  

## 🟨 ASGI (Asynchronous Server Gateway Interface)

- Successor to **WSGI** (used in Flask/Django).  

- Supports **asynchronous request handling**, which means:  

  - Can handle **multiple requests concurrently**.  

  - Better performance for APIs with **I/O operations** (DB calls, external APIs).  

- Servers like **Uvicorn** and **Hypercorn** run FastAPI apps using ASGI.  

  

👉 Without ASGI: blocking requests slow everything down.  

👉 With ASGI: multiple requests are handled in parallel using `async/await`.  

  

---

  

## 🟩 Starlette (The Foundation)

- FastAPI is built on **Starlette**, a lightweight ASGI toolkit.  

- Provides:  

  - Routing  

  - Middleware  

  - Background tasks  

  - WebSockets  

  - CORS, Sessions, etc.  

  

You can think of **Starlette = the web layer**, and **FastAPI = Starlette + extra features** (validation, docs, typing).  

  

---

  

## 🟦 Pydantic (Data Validation & Settings)

- Pydantic is used for **parsing & validating data**.  

- You define **models** with type hints → Pydantic ensures incoming data matches.  

- Supports:  

  - JSON body validation  

  - Query/path parameter validation  

  - Nested models  

  - Custom validators  

  - `.env` settings via `BaseSettings`  

  

**Example:**

```python

from pydantic import BaseModel

  

class User(BaseModel):

    id: int

    name: str

    email: str

  

# Incoming JSON: {"id": 1, "name": "Alice", "email": "alice@mail.com"}

# FastAPI ensures id=int, name=str, email=str

```

  

---

  

## 🟪 Why FastAPI?

- **Performance**: Comparable to Node.js & Go APIs.  

- **Developer Productivity**: Type hints → auto validation → fewer bugs.  

- **Docs for Free**: OpenAPI/Swagger UI generated automatically.  

- **Async Support**: Ideal for microservices, data APIs, ML serving.  

- **Industry Adoption**: Used by Microsoft, Uber, Explosion AI, and more.  

  

---

  

## 🎯 Summary

- **ASGI** → async performance layer.  

- **Starlette** → provides routing, middleware, WebSockets.  

- **Pydantic** → validation, parsing, and settings.  

  

Together, they make **FastAPI** → a production-ready, high-performance Python framework.
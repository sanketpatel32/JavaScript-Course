# 🔄 Startup & Shutdown Events in FastAPI

  

In production apps, you often need to **initialize resources on startup**  

and **clean them up on shutdown** (e.g., DB connections, background workers).  

  

FastAPI provides event hooks for this purpose.

  

---

  

## 🟨 Registering Startup & Shutdown Events

Use `@app.on_event("startup")` and `@app.on_event("shutdown")` decorators.

  

```python

from fastapi import FastAPI

  

app = FastAPI()

  

@app.on_event("startup")

async def startup_event():

    print("🚀 Application started!")

    # Example: connect to DB, load ML model

  

@app.on_event("shutdown")

async def shutdown_event():

    print("🛑 Application shutting down...")

    # Example: close DB connection, stop background tasks

```

  

---

  

## 🟩 Example with Database Connection

```python

from fastapi import FastAPI

from sqlalchemy import create_engine

  

DATABASE_URL = "sqlite:///./test.db"

  

engine = None

app = FastAPI()

  

@app.on_event("startup")

def startup():

    global engine

    engine = create_engine(DATABASE_URL)

    print("Database connected.")

  

@app.on_event("shutdown")

def shutdown():

    engine.dispose()

    print("Database disconnected.")

```

  

---

  

## 🟦 Example with Dependency Injection

You can store resources in `app.state` for global use.

  

```python

@app.on_event("startup")

async def startup_event():

    app.state.cache = {"visits": 0}

  

@app.get("/")

def read_root():

    app.state.cache["visits"] += 1

    return {"visits": app.state.cache["visits"]}

```

  

---

  

## 🟪 Using Lifespan (Modern Alternative)

FastAPI also supports a `lifespan` context manager for startup/shutdown.

  

```python

from fastapi import FastAPI

from contextlib import asynccontextmanager

  

@asynccontextmanager

async def lifespan(app: FastAPI):

    print("🚀 Startup tasks here")

    yield

    print("🛑 Shutdown tasks here")

  

app = FastAPI(lifespan=lifespan)

```

  

- Runs **before the app starts** and **after it stops**.  

- Preferred in new apps.  

  

---

  

## 🟫 Best Practices

- Initialize only once (DB engines, caches).  

- Release connections/resources properly.  

- Use `lifespan` context manager for modern apps.  

- Use `app.state` to store shared objects (DB, cache, clients).  

  

---

  

## 🎯 Summary

- `@app.on_event("startup")` → setup tasks.  

- `@app.on_event("shutdown")` → cleanup tasks.  

- Use `app.state` for shared resources.  

- New apps → prefer `lifespan` context manager.
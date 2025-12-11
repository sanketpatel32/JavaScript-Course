# 👋 Hello World in FastAPI (app instance, uvicorn run)

  

FastAPI makes it super simple to get started.  

Let’s build the **Hello World** app and run it.

  

---

  

## 🟨 Step 1: Install Dependencies

```bash

pip install fastapi uvicorn

```

  

- **fastapi** → the web framework  

- **uvicorn** → ASGI server to run the app  

  

---

  

## 🟩 Step 2: Create `main.py`

```python

from fastapi import FastAPI

  

# Create an app instance

app = FastAPI()

  

# Define a route

@app.get("/")

def read_root():

    return {"message": "Hello, World!"}

```

  

---

  

## 🟦 Step 3: Run with Uvicorn

```bash

uvicorn main:app --reload

```

- `main` → filename (`main.py`)  

- `app` → FastAPI instance created above  

- `--reload` → auto-restart server on code changes  

  

---

  

## 🟪 Step 4: Test It

- Open your browser: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)  

  → You should see:  

  ```json

  {"message": "Hello, World!"}

  ```

  

- API docs are auto-generated:  

  - Swagger UI → [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)  

  - ReDoc → [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)  

  

---

  

## 🎯 Summary

1. Install `fastapi` + `uvicorn`.  

2. Create an `app = FastAPI()` instance.  

3. Define routes with decorators (`@app.get`, `@app.post`, etc.).  

4. Run with `uvicorn main:app --reload`.
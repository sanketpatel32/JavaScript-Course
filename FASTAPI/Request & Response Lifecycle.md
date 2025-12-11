# 🔄 Request & Response Lifecycle in FastAPI

  

Understanding the **request-response lifecycle** is key for debugging, performance tuning,  

and writing middleware in FastAPI.

  

---

  

## 🟨 Lifecycle Overview

1. **Client sends request** → (browser, frontend, API client).  

2. **ASGI Server (Uvicorn/Hypercorn)** receives request.  

3. **FastAPI Middleware** executes (before request).  

4. **Routing** → FastAPI matches the request path + method.  

5. **Dependency Injection** → resolves dependencies (`Depends`).  

6. **Validation** → Pydantic validates path, query, headers, body.  

7. **Endpoint Execution** → function logic runs.  

8. **Response Model Validation** → response filtered/validated by Pydantic.  

9. **Middleware (after request)** executes.  

10. **ASGI Server returns response** → to client.  

  

---

  

## 🟩 Detailed Flow

  

### 1️⃣ Request In

- Client sends `HTTP GET /items/1`.  

- Uvicorn parses it and sends to FastAPI app.  

  

### 2️⃣ Middleware (Pre-Processing)

- Example: logging request, authentication check, add headers.  

  

### 3️⃣ Routing

- FastAPI matches route `/items/{id}` with method `GET`.  

- Extracts `id` from path → sends to endpoint.  

  

### 4️⃣ Dependency Injection

- Runs `Depends()` functions (auth checks, DB sessions, etc.).  

  

### 5️⃣ Validation

- FastAPI uses **Pydantic** to validate input.  

- If invalid → returns **422 error** without hitting endpoint.  

  

### 6️⃣ Endpoint Execution

```python

@app.get("/items/{item_id}")

def get_item(item_id: int):

    return {"item_id": item_id, "name": "Laptop"}

```

  

### 7️⃣ Response Validation

- Response is validated against `response_model` if defined.  

- Extra fields removed, types enforced.  

  

### 8️⃣ Middleware (Post-Processing)

- Example: logging response time, wrapping response, custom headers.  

  

### 9️⃣ Response Out

- ASGI server sends back JSON/HTML/File to client.  

  

---

  

## 🟦 Example with Middleware + Validation

```python

from fastapi import FastAPI, Path

  

app = FastAPI()

  

@app.middleware("http")

async def log_requests(request, call_next):

    print(f"➡️ Request: {request.method} {request.url}")

    response = await call_next(request)

    print(f"⬅️ Response: {response.status_code}")

    return response

  

@app.get("/items/{item_id}", response_model=dict)

def get_item(item_id: int = Path(..., gt=0)):

    return {"item_id": item_id, "name": "Laptop", "extra": "ignored"}

```

  

➡️ Request: `/items/5`  

➡️ Response: `{"item_id": 5, "name": "Laptop"}` (extra field removed).  

  

---

  

## 🟫 Key Notes

- **Validation** happens automatically before your code runs.  

- **Dependencies** are executed every request.  

- **Middleware** runs around the request (before & after).  

- **Response filtering** ensures consistent API outputs.  

  

---

  

## 🎯 Summary

- Request enters → middleware → routing → dependencies → validation → endpoint → response model → middleware → client.  

- FastAPI ensures strict validation at both input & output.  

- Middleware + Dependency Injection = powerful lifecycle hooks.
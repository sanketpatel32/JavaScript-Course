# ⚙️ Middleware in FastAPI (Custom Logging, CORS, Error Handling)

  

Middleware in FastAPI are functions that run **before and after** each request.  

They’re useful for **logging, CORS, error handling, authentication, metrics**.

  

---

  

## 🟨 Defining Custom Middleware

```python

from fastapi import FastAPI, Request

  

app = FastAPI()

  

@app.middleware("http")

async def log_requests(request: Request, call_next):

    print(f"➡️ Incoming request: {request.method} {request.url}")

    response = await call_next(request)

    print(f"⬅️ Response status: {response.status_code}")

    return response

```

  

- Runs **before** and **after** the request.  

- Good for logging, metrics, timing.  

  

---

  

## 🟩 Adding CORS Middleware

Cross-Origin Resource Sharing (CORS) allows frontend apps (React, Angular, etc.) to call your API.

  

```python

from fastapi.middleware.cors import CORSMiddleware

  

origins = [

    "http://localhost:3000",

    "https://myfrontend.com",

]

  

app.add_middleware(

    CORSMiddleware,

    allow_origins=origins,

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],

)

```

  

- `allow_origins` → list of allowed domains.  

- `allow_methods=["*"]` → allow all HTTP methods.  

- `allow_headers=["*"]` → allow all headers.  

  

➡️ Without this, browsers will block cross-origin requests.  

  

---

  

## 🟦 Error Handling Middleware

You can catch and customize errors.

  

```python

from fastapi.responses import JSONResponse

from starlette.middleware.base import BaseHTTPMiddleware

  

class ErrorHandlerMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request, call_next):

        try:

            response = await call_next(request)

            return response

        except Exception as e:

            return JSONResponse(

                status_code=500,

                content={"detail": f"Internal server error: {str(e)}"},

            )

  

app.add_middleware(ErrorHandlerMiddleware)

```

  

➡️ Converts unhandled exceptions into JSON responses.  

  

---

  

## 🟪 Combining Multiple Middleware

Order matters → middleware runs in the **order you add them**.  

  

```python

app.add_middleware(CORSMiddleware, allow_origins=["*"])

app.middleware("http")(log_requests)

```

  

---

  

## 🟫 Best Practices

- Always enable **CORS** in APIs consumed by browsers.  

- Use middleware for **logging, metrics, tracing**.  

- Don’t put **business logic** in middleware → keep it in services.  

- Keep error handling middleware generic → don’t leak sensitive details.  

  

---

  

## 🎯 Summary

- `@app.middleware("http")` → custom middleware (logging, timing).  

- `CORSMiddleware` → required for frontend-backend communication.  

- `Error Handling Middleware` → catch and return consistent JSON errors.  

- Middleware runs **before & after** requests, order matters.
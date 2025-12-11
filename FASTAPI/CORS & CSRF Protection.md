# 🌐 CORS & CSRF Protection in FastAPI

  

When building APIs for the web, two major concerns are:  

- **CORS (Cross-Origin Resource Sharing)** → controls which domains can call your API.  

- **CSRF (Cross-Site Request Forgery)** → prevents malicious sites from tricking logged-in users into sending requests.  

  

---

  

## 🟨 CORS in FastAPI

FastAPI provides built-in **CORS middleware**.

  

```python

from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware

  

app = FastAPI()

  

origins = [

    "http://localhost:3000",

    "https://myfrontend.com"

]

  

app.add_middleware(

    CORSMiddleware,

    allow_origins=origins,        # domains allowed

    allow_credentials=True,       # allow cookies/authorization headers

    allow_methods=["*"],          # or restrict ["GET", "POST"]

    allow_headers=["*"],          # or restrict ["Content-Type"]

)

```

  

### 🔑 Key Options

- `allow_origins`: list of allowed origins. `"*"` allows all (not safe for prod).  

- `allow_credentials`: needed for cookies/auth headers.  

- `allow_methods`: HTTP methods allowed.  

- `allow_headers`: custom headers (e.g., `Authorization`).  

  

---

  

## 🟩 Example: Restricting CORS

```python

app.add_middleware(

    CORSMiddleware,

    allow_origins=["https://dashboard.myapp.com"],

    allow_credentials=True,

    allow_methods=["GET", "POST"],

    allow_headers=["Authorization", "Content-Type"],

)

```

  

---

  

## 🟦 CSRF Protection — Why Needed?

- CSRF happens when a malicious site tricks a logged-in user’s browser into sending requests (cookies auto-attached).  

- Example: A logged-in banking user visits a malicious site, which secretly sends a POST request to `/transfer`.  

- **JWT in headers** (Authorization: Bearer) is generally **not vulnerable to CSRF**, but cookies are.  

  

---

  

## 🟪 CSRF Tokens (Double Submit Cookie Pattern)

For cookie-based sessions:  

1. Server sets a `csrf_token` cookie.  

2. Client reads it (via JS) and includes it in request headers/body.  

3. Server compares cookie value with request header.

  

```python

from fastapi import Request, HTTPException, status

from fastapi.responses import JSONResponse

  

@app.middleware("http")

async def csrf_protect(request: Request, call_next):

    if request.method in ("POST", "PUT", "DELETE"):

        csrf_token_cookie = request.cookies.get("csrf_token")

        csrf_token_header = request.headers.get("X-CSRF-Token")

        if not csrf_token_cookie or csrf_token_cookie != csrf_token_header:

            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="CSRF validation failed")

    response = await call_next(request)

    return response

```

  

---

  

## 🟫 Generating CSRF Token

```python

import secrets

from fastapi import Response

  

@app.get("/get-csrf-token")

async def get_csrf_token(response: Response):

    token = secrets.token_hex(16)

    response.set_cookie("csrf_token", token, httponly=False, samesite="Strict")

    return {"csrf_token": token}

```

  

- `httponly=False` → so frontend JS can read and send it back in headers.  

- `samesite="Strict"` → prevents sending cookie on cross-site requests.  

  

---

  

## 🟧 CSRF vs JWT

- If using **JWT in headers** → CSRF is not a concern (no auto-attach).  

- If using **cookies for auth** → must implement CSRF protection.  

- Combine with **SameSite cookies** (`Lax` or `Strict`).  

  

---

  

## 🟨 Best Practices

- Use **CORS middleware** to restrict allowed origins.  

- Use **SameSite cookies** when storing sessions.  

- Generate **CSRF tokens** for cookie-based sessions.  

- JWT in `Authorization` header is safer against CSRF.  

- Never allow `"*"` origins with `allow_credentials=True`.  

- Use HTTPS so tokens/cookies are not stolen.  

  

---

  

## 🎯 Summary

- **CORS** → defines which frontends can call your API.  

- **CSRF** → prevents malicious sites from abusing cookies.  

- Use **CORS middleware** + **CSRF tokens** (if cookies used).  

- JWT in headers is preferable for CSRF-safe APIs.
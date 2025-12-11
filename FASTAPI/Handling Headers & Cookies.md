# 🍪 Handling Headers & Cookies in FastAPI

  

FastAPI makes it simple to extract **HTTP headers** and **cookies** from requests.  

They can be used for authentication, tracking, preferences, etc.

  

---

  

## 🟨 Accessing Headers

Use `Header()` dependency to read headers.

  

```python

from fastapi import FastAPI, Header

  

app = FastAPI()

  

@app.get("/headers/")

def read_headers(user_agent: str = Header(...)):

    return {"User-Agent": user_agent}

```

  

➡️ Request:

```

GET /headers/

User-Agent: Mozilla/5.0

```

  

➡️ Response:

```json

{"User-Agent": "Mozilla/5.0"}

```

  

- `Header(...)` makes it required.  

- Use `Header(None)` for optional headers.  

  

---

  

## 🟩 Case-Insensitive Headers

Headers are case-insensitive.  

FastAPI automatically normalizes them.

  

```python

@app.get("/token/")

def read_token(x_token: str = Header(...)):

    return {"X-Token": x_token}

```

  

➡️ Works for both `X-Token` and `x-token`.  

  

---

  

## 🟦 Accessing Multiple Headers

```python

@app.get("/multi-header/")

def multi_headers(x_token: list[str] = Header(None)):

    return {"X-Token values": x_token}

```

  

➡️ Multiple `X-Token` headers are combined into a list.  

  

---

  

## 🟪 Accessing Cookies

Use `Cookie()` to read cookies from the request.

  

```python

from fastapi import Cookie

  

@app.get("/cookies/")

def read_cookie(session_id: str = Cookie(None)):

    return {"session_id": session_id}

```

  

➡️ Request with cookie:

```

Cookie: session_id=abc123

```

  

➡️ Response:

```json

{"session_id": "abc123"}

```

  

---

  

## 🟫 Setting Cookies in Response

Use `Response.set_cookie()`.

  

```python

from fastapi import Response

  

@app.post("/set-cookie/")

def set_cookie(response: Response):

    response.set_cookie(key="session_id", value="xyz789", httponly=True)

    return {"message": "Cookie set!"}

```

  

➡️ Cookie attributes:  

- `httponly=True` → prevents JS access.  

- `secure=True` → send only over HTTPS.  

- `max_age`, `expires` → control lifetime.  

  

---

  

## 🟧 Deleting Cookies

```python

@app.post("/delete-cookie/")

def delete_cookie(response: Response):

    response.delete_cookie(key="session_id")

    return {"message": "Cookie deleted!"}

```

  

---

  

## 🟨 Example: Auth with Header & Cookie

```python

@app.get("/dashboard/")

def dashboard(x_token: str = Header(...), session_id: str = Cookie(None)):

    if x_token != "secret" or not session_id:

        return {"error": "Unauthorized"}

    return {"message": "Welcome back!"}

```

  

---

  

## 🎯 Summary

- Use `Header()` to extract headers.  

- Use `Cookie()` to extract cookies.  

- Use `set_cookie()` and `delete_cookie()` for managing cookies.  

- Headers are **case-insensitive** and support **multiple values**.
# 🔑 API Key Authentication in FastAPI

  

API Key Authentication is a simple way to secure APIs.  

Instead of JWT or OAuth2, clients send a **static API key** in headers, query, or cookies.

  

---

  

## 🟨 Use Cases

- Internal microservices authentication.  

- Service-to-service APIs.  

- Quick protection for non-user APIs (e.g., health check, cron jobs).  

  

---

  

## 🟩 FastAPI Security Utilities

FastAPI provides `APIKeyHeader`, `APIKeyQuery`, and `APIKeyCookie`.  

  

```python

from fastapi import FastAPI, Depends, HTTPException, Security, status

from fastapi.security.api_key import APIKeyHeader, APIKeyQuery, APIKeyCookie

  

app = FastAPI()

  

API_KEY = "supersecretapikey"

API_KEY_NAME = "access_token"

  

api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=False)

api_key_query = APIKeyQuery(name=API_KEY_NAME, auto_error=False)

api_key_cookie = APIKeyCookie(name=API_KEY_NAME, auto_error=False)

```

  

---

  

## 🟦 Dependency for API Key Validation

```python

async def get_api_key(

    api_key_header: str = Security(api_key_header),

    api_key_query: str = Security(api_key_query),

    api_key_cookie: str = Security(api_key_cookie),

):

    if api_key_header == API_KEY:

        return api_key_header

    elif api_key_query == API_KEY:

        return api_key_query

    elif api_key_cookie == API_KEY:

        return api_key_cookie

    else:

        raise HTTPException(

            status_code=status.HTTP_401_UNAUTHORIZED,

            detail="Invalid or missing API Key",

        )

```

  

---

  

## 🟪 Protecting Routes

```python

@app.get("/secure-data/")

async def secure_data(api_key: str = Depends(get_api_key)):

    return {"message": "Access granted", "api_key": api_key}

```

  

➡️ Requires clients to send a valid API key.  

  

---

  

## 🟫 Sending API Key (Examples)

### 1. Header

```

GET /secure-data/

access_token: supersecretapikey

```

  

### 2. Query Param

```

GET /secure-data/?access_token=supersecretapikey

```

  

### 3. Cookie

```

Cookie: access_token=supersecretapikey

```

  

---

  

## 🟧 Rotating & Managing API Keys

- Store API keys in **database or env vars**.  

- Rotate regularly for security.  

- Allow multiple keys (per client).  

- Use **hashed keys** in DB, never plaintext.  

  

---

  

## 🟨 Combining API Keys with Roles

You can assign roles/permissions to API keys.

  

```python

API_KEYS = {

    "key1": "admin",

    "key2": "readonly"

}

  

def get_role(api_key: str = Depends(get_api_key)):

    return API_KEYS.get(api_key, "guest")

```

  

➡️ Use role checks similar to RBAC.  

  

---

  

## 🎯 Summary

- API keys can be sent via **header, query, or cookie**.  

- Use `APIKeyHeader`, `APIKeyQuery`, `APIKeyCookie`.  

- Validate key with a dependency.  

- Store & rotate keys securely.  

- Combine API keys with roles for fine-grained control.
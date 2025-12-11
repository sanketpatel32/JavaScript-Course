# ⚙️ Using .env Files & Pydantic Settings in FastAPI

  

Managing configurations with **.env files** and **Pydantic Settings** is the industry standard.  

It allows you to separate secrets (DB URLs, API keys) from your codebase.

  

---

  

## 🟨 Step 1: Install python-dotenv

```bash

pip install python-dotenv

```

  

---

  

## 🟩 Step 2: Create a `.env` File

```

APP_NAME=FastAPI App

DEBUG=True

DATABASE_URL=postgresql://user:password@localhost:5432/mydb

SECRET_KEY=supersecretkey

```

  

⚠️ **Never commit `.env` files** → add it to `.gitignore`.  

  

---

  

## 🟦 Step 3: Create `core/config.py`

```python

from pydantic import BaseSettings

  

class Settings(BaseSettings):

    app_name: str = "FastAPI App"

    debug: bool = False

    database_url: str

    secret_key: str

  

    class Config:

        env_file = ".env"

  

settings = Settings()

```

  

- `BaseSettings` automatically loads values from `.env`.  

- `env_file` points to the `.env` file.  

  

---

  

## 🟪 Step 4: Use Settings in Your App

```python

from fastapi import FastAPI

from app.core.config import settings

  

app = FastAPI(title=settings.app_name)

  

@app.get("/config")

def get_config():

    return {

        "app_name": settings.app_name,

        "debug": settings.debug

    }

```

  

➡️ Response (from `.env` values):

```json

{"app_name": "FastAPI App", "debug": true}

```

  

---

  

## 🟫 Nested & Advanced Settings

You can organize configs by grouping them.

  

```python

from pydantic import BaseSettings

  

class DatabaseSettings(BaseSettings):

    url: str

    pool_size: int = 5

  

    class Config:

        env_prefix = "DB_"   # Looks for DB_URL, DB_POOL_SIZE

  

class Settings(BaseSettings):

    app_name: str

    database: DatabaseSettings = DatabaseSettings()

  

    class Config:

        env_file = ".env"

  

settings = Settings()

```

  

➡️ `.env` file:

```

APP_NAME=FastAPI App

DB_URL=postgresql://user:password@localhost:5432/mydb

DB_POOL_SIZE=10

```

  

---

  

## 🟧 Benefits of Pydantic Settings

- Centralized configuration.  

- Auto-validation of types.  

- Easy switching between **dev, staging, prod**.  

- Avoids hardcoding secrets in code.  

  

---

  

## 🎯 Summary

1. Store configs in `.env`.  

2. Use `BaseSettings` in `core/config.py`.  

3. Load `settings` globally and reuse.  

4. Use `env_prefix` for modular config groups.
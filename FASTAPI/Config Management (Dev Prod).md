# ⚙️ Config Management in FastAPI (Dev, Prod, Staging)

  

In production-ready apps, you need **different configurations** for environments:  

- Development (local testing)  

- Staging (pre-production)  

- Production (live system)  

  

FastAPI + Pydantic makes this easy.

  

---

  

## 🟨 Step 1: Create Multiple .env Files

```

.env.development

.env.staging

.env.production

```

  

Example `.env.development`:

```

APP_NAME=FastAPI Dev

DEBUG=True

DATABASE_URL=sqlite:///./dev.db

```

  

Example `.env.production`:

```

APP_NAME=FastAPI Prod

DEBUG=False

DATABASE_URL=postgresql://user:pass@prod-db:5432/mydb

```

  

---

  

## 🟩 Step 2: Settings Class with Environment Choice

```python

from pydantic import BaseSettings

import os

  

class Settings(BaseSettings):

    app_name: str = "FastAPI App"

    debug: bool = False

    database_url: str

  

    class Config:

        env_file = f".env.{os.getenv('ENV', 'development')}"

  

settings = Settings()

```

  

➡️ Run app with environment variable:

```bash

ENV=production uvicorn app.main:app --reload

```

  

This loads **`.env.production`** automatically.  

  

---

  

## 🟦 Step 3: Separate Config Classes (Optional)

For stricter control, define multiple config classes.

  

```python

class BaseConfig(BaseSettings):

    app_name: str = "FastAPI App"

    database_url: str

  

class DevConfig(BaseConfig):

    debug: bool = True

  

    class Config:

        env_file = ".env.development"

  

class ProdConfig(BaseConfig):

    debug: bool = False

  

    class Config:

        env_file = ".env.production"

```

  

Then select dynamically:

```python

def get_settings():

    env = os.getenv("ENV", "development")

    if env == "production":

        return ProdConfig()

    return DevConfig()

  

settings = get_settings()

```

  

---

  

## 🟪 Step 4: Using Settings in App

```python

from fastapi import FastAPI

from app.core.config import settings

  

app = FastAPI(title=settings.app_name)

  

@app.get("/config")

def read_config():

    return {"app_name": settings.app_name, "debug": settings.debug}

```

  

---

  

## 🟫 Best Practices

- Use **different .env files** per environment.  

- Never hardcode secrets → use env vars.  

- Keep prod/staging settings minimal (no debug, logging enabled).  

- Automate environment selection with **CI/CD pipelines**.  

  

---

  

## 🎯 Summary

- **Dev/Prod configs** handled with `.env.<environment>`.  

- Select config via `ENV` environment variable.  

- Optionally create multiple config classes for clarity.
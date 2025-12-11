# 🔄 Alembic Migrations with FastAPI

  

For production-grade FastAPI + SQLAlchemy apps, **Alembic** is the standard tool for database migrations.  

It keeps your database schema in sync with your models.

  

---

  

## 🟨 Install Alembic

```bash

pip install alembic

```

  

---

  

## 🟩 Initialize Alembic

Run in project root:

```bash

alembic init migrations

```

  

This creates a `migrations/` folder and `alembic.ini` config file.

  

---

  

## 🟦 Configure Alembic (`alembic.ini`)

Set your database URL:

```

sqlalchemy.url = postgresql://user:password@localhost:5432/mydb

```

  

👉 For dynamic config, load from `app/core/config.py` instead.  

  

---

  

## 🟪 Link Alembic with SQLAlchemy Models (`env.py`)

Edit `migrations/env.py` to import your models’ `Base`.

  

```python

from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool

from alembic import context

  

# Import Base from your app

from app.db.session import Base

from app.models import user  # import all models

  

# Alembic Config

config = context.config

if config.config_file_name is not None:

    fileConfig(config.config_file_name)

  

target_metadata = Base.metadata

  

def run_migrations_offline():

    context.configure(url=config.get_main_option("sqlalchemy.url"), target_metadata=target_metadata, literal_binds=True)

    with context.begin_transaction():

        context.run_migrations()

  

def run_migrations_online():

    connectable = engine_from_config(config.get_section(config.config_ini_section), prefix="sqlalchemy.", poolclass=pool.NullPool)

    with connectable.connect() as connection:

        context.configure(connection=connection, target_metadata=target_metadata)

        with context.begin_transaction():

            context.run_migrations()

  

if context.is_offline_mode():

    run_migrations_offline()

else:

    run_migrations_online()

```

  

---

  

## 🟫 Creating a Migration

After editing models (e.g., adding a new column):

  

```bash

alembic revision --autogenerate -m "add age column to users"

```

  

This creates a migration file in `migrations/versions/`.

  

---

  

## 🟧 Running Migrations

```bash

alembic upgrade head

```

- Applies latest migrations.  

  

Rollback to previous version:

```bash

alembic downgrade -1

```

  

---

  

## 🟨 Example Migration File

```python

# add age column to users

  

from alembic import op

import sqlalchemy as sa

  

# Revision identifiers

revision = "1234567890ab"

down_revision = "abcdef123456"

branch_labels = None

depends_on = None

  

def upgrade():

    op.add_column("users", sa.Column("age", sa.Integer(), nullable=True))

  

def downgrade():

    op.drop_column("users", "age")

```

  

---

  

## 🟦 Best Practices

- Always use **autogenerate** for schema changes, but review before applying.  

- Never manually edit DB schema in production.  

- Keep migration history under version control.  

- Use `alembic upgrade head` in **CI/CD pipelines** to auto-update DB.  

- Align Alembic `Base.metadata` with your `models/`.  

  

---

  

## 🎯 Summary

- `alembic init migrations` → create migration setup.  

- `alembic revision --autogenerate` → generate migration script.  

- `alembic upgrade head` → apply migrations.  

- Rollback with `alembic downgrade`.  

- Keep DB schema and models in sync via `env.py`.
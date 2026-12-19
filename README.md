# Full-stack interview notes

Study JavaScript, Node.js, Express, React, SQL and FastAPI. Each section below links directly to the notes on GitHub. For a local study vault, open this folder in [Obsidian](https://obsidian.md/) and follow the [interview checklist](Master%20Checklist.md). Use the [session tracker](Tracker.md) to record practice.

## Suggested route

1. Start with [closures](JavaScript/Closures.md), [promises](JavaScript/Promises.md) and the [Node event loop](Node.js/Node%20Event%20Loop.md).
2. Follow a request through [Express middleware](Express.js/Middleware%20in%20Express.md), then try the [SQL query exercises](SQL/SQL%20Query%20Patterns.md).
3. Study [React state](React/State%20in%20React.md) and [code splitting](React/Code%20Splitting%20%26%20Lazy%20Loading.md).
4. Run the Python example and compare its validation and error handling with Express.

## Run the FastAPI example

Use Python 3.12. Create a virtual environment and activate it in your shell. On Windows PowerShell, run the following commands from the repository root.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -q
python -m uvicorn study_app:app --host 127.0.0.1 --port 8000
```

On macOS or Linux, activate with `source .venv/bin/activate`. Open [the API docs](http://127.0.0.1:8000/docs), try lesson IDs 1, 0 and 42, and compare the response codes. The example uses an in-memory catalog and has no authentication. Keep it local. The tests also check the WebSocket echo route.

## Note index

The tests check the index and checklist for missing or empty notes. Code blocks in older notes are independent examples with their own setup requirements.

### JavaScript

- [Array Methods](JavaScript/Array%20Methods.md)
- [Async Await](JavaScript/Async%20Await.md)
- [Browser Storage](JavaScript/Browser%20Storage.md)
- [Call Apply Bind](JavaScript/Call%20Apply%20Bind.md)
- [Callback Functions & Callback Hell](JavaScript/Callback%20Functions%20%26%20Callback%20Hell.md)
- [Classes in JS](JavaScript/Classes%20in%20JS.md)
- [Closures](JavaScript/Closures.md)
- [Currying in JS](JavaScript/Currying%20in%20JS.md)
- [Event Loop (JS)](JavaScript/Event%20Loop%20%28JS%29.md)
- [Execution Context & Hoisting](JavaScript/Execution%20Context%20%26%20Hoisting.md)
- [Functions in JS](JavaScript/Functions%20in%20JS.md)
- [HTTP Status Codes Quick Ref](JavaScript/HTTP%20Status%20Codes%20Quick%20Ref.md)
- [HTTP Status Codes](JavaScript/HTTP%20Status%20Codes.md)
- [JavaScript Cheat Sheet](JavaScript/JavaScript%20Cheat%20Sheet.md)
- [JavaScript Errors](JavaScript/JavaScript%20Errors.md)
- [Object Methods](JavaScript/Object%20Methods.md)
- [OOP Pillars in JS](JavaScript/OOP%20Pillars%20in%20JS.md)
- [Promises](JavaScript/Promises.md)
- [Prototypes & Prototype Chain](JavaScript/Prototypes%20%26%20Prototype%20Chain.md)
- [Spread & Rest Operators](JavaScript/Spread%20%26%20Rest%20Operators.md)
- [String Methods](JavaScript/String%20Methods.md)
- [Temporal Dead Zone](JavaScript/Temporal%20Dead%20Zone.md)
- [var vs let vs const](JavaScript/var%20vs%20let%20vs%20const.md)

### Node.js

- [Buffers in Node](Node.js/Buffers%20in%20Node.md)
- [Child Processes in Node](Node.js/Child%20Processes%20in%20Node.md)
- [Cluster Module](Node.js/Cluster%20Module.md)
- [Error Handling in Node](Node.js/Error%20Handling%20in%20Node.md)
- [Events & EventEmitter](Node.js/Events%20%26%20EventEmitter.md)
- [File System (fs)](Node.js/File%20System%20%28fs%29.md)
- [Middleware in Node.js](Node.js/Middleware%20in%20Node.js.md)
- [Node Event Loop](Node.js/Node%20Event%20Loop.md)
- [Node Modules](Node.js/Node%20Modules.md)
- [Node.js Event Loop Diagram](Node.js/Node.js%20Event%20Loop%20Diagram.md)
- [Process & OS Module](Node.js/Process%20%26%20OS%20Module.md)
- [Streams in Node](Node.js/Streams%20in%20Node.md)
- [Worker Threads](Node.js/Worker%20Threads.md)

### Express.js

- [Async Error Handling in Express](Express.js/Async%20Error%20Handling%20in%20Express.md)
- [Error Handling Middleware](Express.js/Error%20Handling%20Middleware.md)
- [Express Best Practices](Express.js/Express%20Best%20Practices.md)
- [Express Middleware Template](Express.js/Express%20Middleware%20Template.md)
- [Express Performance](Express.js/Express%20Performance.md)
- [Express Router](Express.js/Express%20Router.md)
- [Express Security](Express.js/Express%20Security.md)
- [File Uploads in Express](Express.js/File%20Uploads%20in%20Express.md)
- [JWT Authentication in Express](Express.js/JWT%20Authentication%20in%20Express.md)
- [Middleware in Express](Express.js/Middleware%20in%20Express.md)
- [Request Response Lifecycle](Express.js/Request%20Response%20Lifecycle.md)
- [What is Express](Express.js/What%20is%20Express.md)

### React

- [Code Splitting & Lazy Loading](React/Code%20Splitting%20%26%20Lazy%20Loading.md)
- [Components in React](React/Components%20in%20React.md)
- [Conditional Rendering](React/Conditional%20Rendering.md)
- [Context API](React/Context%20API.md)
- [Custom Hooks](React/Custom%20Hooks.md)
- [Error Boundaries](React/Error%20Boundaries.md)
- [Event Handling in React](React/Event%20Handling%20in%20React.md)
- [Forms in React](React/Forms%20in%20React.md)
- [JSX](React/JSX.md)
- [Lifecycle Methods vs Hooks](React/Lifecycle%20Methods%20vs%20Hooks.md)
- [Lifting State Up](React/Lifting%20State%20Up.md)
- [Lists & Keys in React](React/Lists%20%26%20Keys%20in%20React.md)
- [Prop Drilling & Solutions](React/Prop%20Drilling%20%26%20Solutions.md)
- [React Best Practices](React/React%20Best%20Practices.md)
- [React Folder Structure](React/React%20Folder%20Structure.md)
- [React Hooks](React/React%20Hooks.md)
- [React Performance](React/React%20Performance.md)
- [React Router](React/React%20Router.md)
- [State in React](React/State%20in%20React.md)
- [State Management in React](React/State%20Management%20in%20React.md)
- [Testing React](React/Testing%20React.md)
- [What is React](React/What%20is%20React.md)

### SQL

- [ACID Properties](SQL/ACID%20Properties.md)
- [Aggregations in SQL](SQL/Aggregations%20in%20SQL.md)
- [CTEs in SQL](SQL/CTEs%20in%20SQL.md)
- [Isolation Levels in SQL](SQL/Isolation%20Levels%20in%20SQL.md)
- [Normalization in SQL](SQL/Normalization%20in%20SQL.md)
- [Pagination in SQL](SQL/Pagination%20in%20SQL.md)
- [Sharding in SQL](SQL/Sharding%20in%20SQL.md)
- [SQL Constraints](SQL/SQL%20Constraints.md)
- [SQL Indexes](SQL/SQL%20Indexes.md)
- [SQL Joins](SQL/SQL%20Joins.md)
- [SQL Query Optimization](SQL/SQL%20Query%20Optimization.md)
- [SQL Query Patterns](SQL/SQL%20Query%20Patterns.md)
- [Transactions in SQL](SQL/Transactions%20in%20SQL.md)
- [Upserts in SQL](SQL/Upserts%20in%20SQL.md)
- [Window Functions in SQL](SQL/Window%20Functions%20in%20SQL.md)

### FASTAPI

- [Alembic Migrations](FASTAPI/Alembic%20Migrations.md)
- [API Key Authentication](FASTAPI/API%20Key%20Authentication.md)
- [Async SQLAlchemy and SQLModel](FASTAPI/Async%20SQLAlchemy%20and%20SQLModel.md)
- [Async Tasks with Celery and RQ](FASTAPI/Async%20Tasks%20with%20Celery%20and%20RQ.md)
- [Automatic Docs](FASTAPI/Automatic%20Docs.md)
- [Background Tasks](FASTAPI/Background%20Tasks.md)
- [CI CD Integration (GitHub Actions)](FASTAPI/CI%20CD%20Integration%20%28GitHub%20Actions%29.md)
- [CI CD Pipeline for FastAPI](FASTAPI/CI%20CD%20Pipeline%20for%20FastAPI.md)
- [Cloud Deployment (AWS GCP Azure)](FASTAPI/Cloud%20Deployment%20%28AWS%20GCP%20Azure%29.md)
- [Config Management (Dev Prod)](FASTAPI/Config%20Management%20%28Dev%20Prod%29.md)
- [CORS & CSRF Protection](FASTAPI/CORS%20%26%20CSRF%20Protection.md)
- [Custom Exception Handlers](FASTAPI/Custom%20Exception%20Handlers.md)
- [Custom Response Classes](FASTAPI/Custom%20Response%20Classes.md)
- [Custom Validation & Error Messages](FASTAPI/Custom%20Validation%20%26%20Error%20Messages.md)
- [Dependency Injection in FastAPI](FASTAPI/Dependency%20Injection%20in%20FastAPI.md)
- [Designing Scalable APIs](FASTAPI/Designing%20Scalable%20APIs.md)
- [Dockerizing FastAPI Apps](FASTAPI/Dockerizing%20FastAPI%20Apps.md)
- [Error-First Development](FASTAPI/Error-First%20Development.md)
- [Event-Driven Architecture](FASTAPI/Event-Driven%20Architecture.md)
- [Form Data & File Uploads](FASTAPI/Form%20Data%20%26%20File%20Uploads.md)
- [Handling Headers & Cookies](FASTAPI/Handling%20Headers%20%26%20Cookies.md)
- [Hello World in FastAPI](FASTAPI/Hello%20World%20in%20FastAPI.md)
- [HTTPException Usage](FASTAPI/HTTPException%20Usage.md)
- [Integration Tests vs Unit Tests](FASTAPI/Integration%20Tests%20vs%20Unit%20Tests.md)
- [Logging Middleware](FASTAPI/Logging%20Middleware.md)
- [Maintainability Practices](FASTAPI/Maintainability%20Practices.md)
- [Middleware](FASTAPI/Middleware.md)
- [Mocking Database & Dependencies](FASTAPI/Mocking%20Database%20%26%20Dependencies.md)
- [MongoDB Integration (Motor)](FASTAPI/MongoDB%20Integration%20%28Motor%29.md)
- [Nested Models & Field Validation](FASTAPI/Nested%20Models%20%26%20Field%20Validation.md)
- [OAuth2 & JWT Authentication](FASTAPI/OAuth2%20%26%20JWT%20Authentication.md)
- [Password Hashing (bcrypt, passlib)](FASTAPI/Password%20Hashing%20%28bcrypt%2C%20passlib%29.md)
- [Path Parameters & Query Parameters](FASTAPI/Path%20Parameters%20%26%20Query%20Parameters.md)
- [Path Parameters with Validation](FASTAPI/Path%20Parameters%20with%20Validation.md)
- [Production Settings](FASTAPI/Production%20Settings.md)
- [Pydantic Models for Validation](FASTAPI/Pydantic%20Models%20for%20Validation.md)
- [pytest with FastAPI](FASTAPI/pytest%20with%20FastAPI.md)
- [Rate Limiting & Throttling](FASTAPI/Rate%20Limiting%20%26%20Throttling.md)
- [Recommended Folder Structure](FASTAPI/Recommended%20Folder%20Structure.md)
- [Repository Pattern & Services Layer](FASTAPI/Repository%20Pattern%20%26%20Services%20Layer.md)
- [Request & Response Lifecycle](FASTAPI/Request%20%26%20Response%20Lifecycle.md)
- [Request Body Parsing](FASTAPI/Request%20Body%20Parsing.md)
- [Response Models with Pydantic](FASTAPI/Response%20Models%20with%20Pydantic.md)
- [Reverse Proxy with Nginx](FASTAPI/Reverse%20Proxy%20with%20Nginx.md)
- [Role-Based Access Control (RBAC)](FASTAPI/Role-Based%20Access%20Control%20%28RBAC%29.md)
- [Router Basics](FASTAPI/Router%20Basics.md)
- [Security by Default](FASTAPI/Security%20by%20Default.md)
- [Sentry and External Monitoring Integration](FASTAPI/Sentry%20and%20External%20Monitoring%20Integration.md)
- [SQLAlchemy with FastAPI](FASTAPI/SQLAlchemy%20with%20FastAPI.md)
- [Startup & Shutdown Events](FASTAPI/Startup%20%26%20Shutdown%20Events.md)
- [Structured Logging (JSON logs for prod)](FASTAPI/Structured%20Logging%20%28JSON%20logs%20for%20prod%29.md)
- [TestClient from Starlette](FASTAPI/TestClient%20from%20Starlette.md)
- [Using .env Files & Pydantic Settings](FASTAPI/Using%20.env%20Files%20%26%20Pydantic%20Settings.md)
- [Uvicorn  (Gunicorn)](FASTAPI/Uvicorn%20%20%28Gunicorn%29.md)
- [Versioning APIs](FASTAPI/Versioning%20APIs.md)
- [WebSockets Support](FASTAPI/WebSockets%20Support.md)
- [What is FastAPI](FASTAPI/What%20is%20FastAPI.md)
- [When to Use Async vs Sync](FASTAPI/When%20to%20Use%20Async%20vs%20Sync.md)

# Express Best Practices

## 🔹 Concept
Design Express apps with **clarity, safety, and scalability**: clean structure, layered architecture, strict validation, centralized errors, secure defaults, and predictable logging.

---

## 🔹 Key Points
- **Layered architecture**: route → controller → service → data-access (DB). Keep each layer small and testable.
- **Validation everywhere**: validate inputs at the edge (schemas), sanitize outputs where needed.
- **Centralized error handling**: one error middleware; use custom error classes with `status` codes.
- **Configuration via env**: never hardcode secrets; validate env on boot.
- **Logging**: structured logs (JSON) with levels; correlate with request IDs.
- **Security**: Helmet, CORS, rate limit, body size limits, cookie flags; least privilege for DB/user.
- **Performance**: compression, caching, pagination, avoid global heavy middleware.
- **Async hygiene**: wrap async handlers; don’t mix callbacks and promises.
- **Testing**: unit (services), integration (routes with supertest), e2e (happy paths).
- **Observability**: health checks (`/healthz`), metrics (Prometheus), tracing (OpenTelemetry).
- **Deploy/run**: graceful shutdown, use a reverse proxy (Nginx), clustering/PM2 for multi-core.

---

## 🔹 Interview Traps
- ❌ Fat routes/controllers doing DB work directly (no service/DAO separation).
- ❌ No input validation → security and crash risk.
- ❌ Returning stack traces in production.
- ❌ Ignoring graceful shutdown (connections leak on SIGTERM).
- ❌ Single giant `app.js` file; impossible to scale or test.

---

## 🔹 Code Examples

```bash
# Folder structure (example)
src/
  app.ts
  server.ts
  config/
    env.ts
  routes/
    index.ts
    user.routes.ts
  controllers/
    user.controller.ts
  services/
    user.service.ts
  daos/
    user.dao.ts
  middlewares/
    error.middleware.ts
    asyncHandler.ts
    validate.ts
    auth.ts
  utils/
    logger.ts
    httpErrors.ts
  tests/
```

# Express Best Practices — Theory Only

## 🔹 Philosophy
- **Unopinionated core** → you must bring structure, standards, and guardrails.
- **Small, composable units** → slim routes, thin controllers, reusable services.
- **Fail fast, fail safe** → validate inputs at the edge; centralize error handling; never leak internals.

---

## 🔹 Architecture & Project Structure
- **Layered architecture**: Route → Controller → Service → Data Access (DAO/Repository).
- **Separation of concerns**: no DB queries in routes; no HTTP in services; keep pure business logic testable.
- **Feature modularization**: group by domain (users/, orders/, auth/) rather than by technical type only.
- **Config management**: 12‑factor style; env vars validated on boot (required keys, correct types).

---

## 🔹 API Design & HTTP Semantics
- **Resource‑oriented URLs**: `/users`, `/users/:id/orders`.
- **Correct methods**: GET (safe), POST (create), PUT (replace), PATCH (partial update), DELETE (remove).
- **Idempotency**: GET/PUT/DELETE should be idempotent; design PATCH carefully.
- **Status codes**: 2xx success (200/201/204), 4xx client errors (400/401/403/404/409), 5xx server.
- **Consistency**: standard response envelope (e.g., `{ data, error }`), predictable error schema.
- **Versioning**: `/v1/…` or header‑based; deprecation policy; backward compatibility guidelines.
- **OpenAPI/Swagger**: spec‑first or code‑first, but keep docs in sync; use for client generation & testing.

---

## 🔹 Middleware Strategy
- **Order matters**: parsers → auth → authorization → business middleware → routes → 404 → error handler.
- **Scope carefully**: attach heavy middleware only to relevant routers (avoid global bloat).
- **Edge validation**: JSON/body size limits; schema validation (e.g., zod/joi) at route boundaries.
- **Error middleware**: single centralized handler that maps internal errors → stable API errors.

---

## 🔹 Validation & Data Integrity
- **Schema validation**: req.params, req.query, req.body; reject early with helpful messages.
- **Type discipline**: runtime validation + (optionally) TypeScript types for compile‑time safety.
- **Normalization**: trim/normalize user input; strict enums for roles/states; canonical date/number formats.

---

## 🔹 Security Posture
- **Headers**: Helmet for HSTS, X‑Content‑Type‑Options, frameguard, etc.
- **CORS**: whitelist origins; avoid `*` with credentials; least privilege on methods/headers.
- **Auth**: JWT or sessions; short‑lived tokens; refresh flow; rotate secrets; revoke on compromise.
- **Cookies**: `HttpOnly`, `Secure`, `SameSite` appropriately; HTTPS mandatory in prod.
- **Input sanitization**: guard against XSS/SQLi/NoSQLi; never trust client data.
- **Rate limiting & IP throttling**: per route class (e.g., stricter on `/login`).
- **Secrets**: never in repo; env or secret manager; audit dependencies regularly.

---

## 🔹 Performance & Scalability
- **Response size**: compression where appropriate; avoid over‑fetch; define sparse fieldsets (`?fields=`).
- **Query efficiency**: paginate all list endpoints; use indexes; avoid N+1 DB patterns; consider caching.
- **Caching strategy**:
  - **HTTP caching**: `ETag`/`Last-Modified`, `Cache-Control` for public data.
  - **App caching**: Redis for hot reads; cache invalidation rules tied to writes.
- **Work off the request**: push heavy/slow jobs to background queues (e.g., BullMQ/worker).
- **Event loop health**: avoid blocking CPU in request path; use cluster/PM2; measure with APM/profilers.
- **Backpressure & streaming**: prefer streams for large payloads; don’t buffer entire files in memory.

---

## 🔹 Observability & Ops
- **Structured logging**: JSON logs with correlation/request IDs; log levels; redact secrets/PII.
- **Metrics**: latency, throughput, error rates, p95/p99; custom business KPIs.
- **Tracing**: distributed tracing (OpenTelemetry) across services & DBs.
- **Health & readiness**: `/healthz` (liveness) and `/readyz` (dependencies) for orchestrators.
- **Graceful shutdown**: handle SIGTERM; stop accepting new connections; drain inflight; close resources.

---

## 🔹 Reliability & Error Strategy
- **Error taxonomy**: 4xx (client) vs 5xx (server); custom error classes with `status` and `code`.
- **Don’t leak internals**: generic messages in prod; detailed logs internally.
- **Retries & timeouts**: set sane timeouts on all outbound calls; idempotent retriable operations only.
- **Circuit breakers & bulkheads**: prevent cascading failures; degrade gracefully (fallbacks).

---

## 🔹 Testing Strategy
- **Unit tests**: pure functions/services with no I/O.
- **Integration tests**: HTTP routes with in‑memory or test DB; seed fixtures; supertest style.
- **Contract tests**: ensure API matches OpenAPI; prevent breaking changes.
- **E2E smoke**: critical paths only; run in CI on every merge.
- **Test data**: deterministic seeds; isolated schemas or containers per test run.

---

## 🔹 Data Layer Patterns
- **Repository/DAO**: abstract the ORM/query builder (Swap DBs without touching services).
- **Transactions**: wrap multi‑step writes; consider outbox/inbox patterns for eventual consistency.
- **Migrations**: versioned, repeatable; auto‑run on boot (with safeguards) or in CI/CD step.

---

## 🔹 Deployment & Runtime
- **Reverse proxy**: Nginx/Envoy for TLS termination, gzip, request limiting.
- **Clustering**: use all CPU cores; sticky sessions if WebSockets.
- **Config per env**: dev/stage/prod parity; feature flags for risky changes.
- **Zero‑downtime deploys**: rolling updates/blue‑green; compatibility between versions during rollout.

---

## 🔹 Common Interview Talking Points
- Why layered architecture beats fat controllers.
- How you handle validation, errors, and logging consistently.
- Caching vs pagination trade‑offs; when to cache and how to invalidate.
- Choosing JWT (stateless) vs server sessions (stateful) and cookie security.
- Designing idempotent POST/PUT/PATCH; handling retries and timeouts.
- Observability stack choices and what you actually alert on.
- Blue‑green vs rolling deploys; graceful shutdown details.

---

## 🔹 Quick Checklists

### Route Readiness
- [ ] Validates `params/query/body`
- [ ] Idempotency clear
- [ ] Pagination/default limits
- [ ] Proper status codes & error schema
- [ ] Logging (correlation ID)

### Security
- [ ] Helmet/CORS configured
- [ ] Body limits
- [ ] AuthZ checks in place
- [ ] Input sanitized
- [ ] Secrets externalized

### Performance
- [ ] Compression enabled
- [ ] Avoids N+1 / indexes present
- [ ] Caching policy defined
- [ ] No blocking CPU on request path
- [ ] Streaming for large payloads

### Ops
- [ ] Health/readiness endpoints
- [ ] Graceful shutdown
- [ ] Metrics & traces emitted
- [ ] Alert thresholds defined
- [ ] CI tests (unit/integration/contract)

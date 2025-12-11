# 🛡️ FastAPI Rate Limiting & Throttling — Industrial Deep Dive

  

Rate limiting and throttling protect your APIs from abuse, accidental overload, and DoS attacks.  

This document covers **multiple strategies** (in-memory, Redis-based, token bucket, sliding window), **library options**, and **production best practices** with code examples compatible with FastAPI (async-friendly).

  

---

  

## 🎯 Goals of Rate Limiting

- Protect service availability and performance.  

- Enforce fair usage (per-user, per-IP, per-API key).  

- Prevent brute-force/auth abuse.  

- Provide graceful responses (HTTP 429) and informative headers.

  

---

  

## ⚠️ Design Considerations (Before Choosing an Algorithm)

- **Single instance vs distributed**: in-memory works only for single-process apps. For multi-instance, use Redis or another centralized store.  

- **Granularity**: per-IP, per-user (auth), per-API key, per-route.  

- **Accuracy vs performance**: sliding window gives accurate limits, fixed window is simple & fast.  

- **Burstiness**: token bucket allows bursts up to capacity.  

- **Latency**: tight rate-limit checks on the request path must be low-latency (use Redis or local cache).

  

---

  

## ✅ Common Algorithms & When to Use Them

- **Fixed Window** — simple, good for coarse limits (e.g., 1000 reqs/hour). May have boundary spikes.  

- **Sliding Window Log** — accurate, stores timestamps; higher memory and CPU.  

- **Sliding Window Counter** — approximation using multiple small fixed windows; good tradeoff.  

- **Token Bucket** — allows bursts; good for rate + burst control.  

- **Leaky Bucket** — smooths bursts into a constant outflow. Similar goals to token bucket.

  

---

  

## 🧪 1) In-Memory (Single-Instance) — Quick Example (NOT for prod)

Use for local dev or single-process containers. Loses state on restart; not suitable for scaled deployments.

```python

# simple_rate_limit.py (in-memory)

import time

from fastapi import FastAPI, Request, HTTPException, status

from collections import defaultdict, deque

  

app = FastAPI()

REQUESTS = defaultdict(deque)  # ip -> deque[timestamps]

MAX_REQ = 10

WINDOW = 60  # seconds

  

@app.middleware("http")

async def simple_rate_limit(request: Request, call_next):

    client = request.client.host

    now = time.time()

    q = REQUESTS[client]

    while q and q[0] <= now - WINDOW:

        q.popleft()

    if len(q) >= MAX_REQ:

        raise HTTPException(status_code=status.HTTP_429_TOO_MANY_REQUESTS, detail="Too many requests")

    q.append(now)

    return await call_next(request)

```

**Pros**: trivial to implement. **Cons**: not distributed, memory growth possible.

  

---

  

## 🧰 2) Redis Fixed Window (Distributed)

Store counts per key (`<prefix>:<window_start>`) with TTL.

  

```python

# redis_fixed_window.py (async example)

import aioredis

import time

from fastapi import FastAPI, Request, HTTPException, status

from starlette.responses import JSONResponse

  

app = FastAPI()

redis = aioredis.from_url("redis://localhost", encoding="utf8", decode_responses=True)

LIMIT = 100

WINDOW = 60  # seconds

  

async def fixed_window_key(key: str):

    window_start = int(time.time() // WINDOW) * WINDOW

    return f"rate:{key}:{window_start}"

  

@app.middleware("http")

async def redis_fixed_window_middleware(request: Request, call_next):

    client = request.client.host

    key = await fixed_window_key(client)

    count = await redis.incr(key)

    if count == 1:

        await redis.expire(key, WINDOW)

    if int(count) > LIMIT:

        return JSONResponse(status_code=429, content={"detail":"Too Many Requests"})

    return await call_next(request)

```

**Pros**: distributed and simple. **Cons**: boundary spikes at window edges.

  

---

  

## 🧮 3) Redis Sliding Window Counter (Approximation)

Use two buckets (current and previous window) to smooth edges.

  

```text

# sliding_counter.py (conceptual)

# increment current window; compute weighted sum of current + previous window counts

# Implementation is similar to fixed window but reads both keys and combines them.

```

**Pros**: smoother than fixed window with low storage. **Cons**: more operations per request.

  

---

  

## 🧩 4) Token Bucket (Redis + Lua) — Accurate & Burst-Friendly

Use Redis and a Lua script for atomic operations (tokens refill over time).

  

**Lua script idea** (pseudo):

- KEYS[1] = key

- ARGV[1] = capacity

- ARGV[2] = refill_rate  -- tokens per second

- ARGV[3] = now (epoch)

- ARGV[4] = tokens_needed (usually 1)

- stored: last_refill, tokens

  

Python usage (aioredis eval):

```python

# token_bucket.py (sketch)

TOKEN_BUCKET_LUA = "/* lua script stored here; use redis.eval to execute atomically */"

# use aioredis.eval to execute atomically

```

**Pros**: accurate and supports bursts. **Cons**: more complex; requires Lua and Redis support.

  

---

  

## 🧪 5) Sliding Log (Exact but Heavy)

Store every request timestamp (e.g., Redis list) and trim old entries. To check rate, count list length.

**Pros**: exact. **Cons**: high memory & IO for large traffic.

  

---

  

## 🧰 6) Libraries & Tools

- **slowapi** (uses `limits` library) — simple decorator-based rate limiting for Starlette/FastAPI, supports Redis backend.  

- **fastapi-limiter** — thin wrapper using Redis and Lua token bucket scripts.  

- **aio-limiter** — asyncio in-process limiter (not distributed).  

- **envoy/nginx** — upstream rate limiting at proxy level (good first line of defense).

  

**Example: slowapi** (quick sketch)

```python

from slowapi import Limiter, _rate_limit_exceeded_handler

from slowapi.util import get_remote_address

from fastapi import FastAPI, Request

  

app = FastAPI()

limiter = Limiter(key_func=get_remote_address)

app.state.limiter = limiter

app.add_exception_handler(429, _rate_limit_exceeded_handler)

  

@app.get("/limited")

@limiter.limit("5/minute")

async def limited(request: Request):

    return {"ok": True}

```

  

---

  

## 🔒 7) Redis Lua Token Bucket Example (Detailed Sketch)

Atomicity matters — use Redis Lua to ensure fetch/update in one command. Example logic:

1. Fetch state {tokens, last_refill}. If missing, set to capacity.  

2. Refill tokens based on elapsed time: tokens = min(capacity, tokens + (now - last_refill) * refill_rate)  

3. If tokens >= 1: decrement and allow; else deny.  

4. Store updated {tokens, last_refill} with TTL.

  

**Python (aioredis eval) call pattern**:

```python

result = await redis.eval(TOKEN_BUCKET_LUA, keys=[key], args=[capacity, refill_rate, now, 1])

# result -> {allowed: 1/0, tokens_left: X}

```

  

---

  

## 🧭 8) Headers & Client Feedback

Return standard headers to help clients adapt:

- `X-RateLimit-Limit`: total allowed in window  

- `X-RateLimit-Remaining`: remaining tokens  

- `X-RateLimit-Reset`: seconds until limit resets

  

Example response on 429:

```http

HTTP/1.1 429 Too Many Requests

Retry-After: 60

Content-Type: application/json

  

{"detail": "Too Many Requests"}

```

  

---

  

## 🧰 9) Protection Layers (Defense in Depth)

- **Edge / CDN** (Cloudflare, Fastly) rate limit at edge.  

- **API Gateway / Reverse Proxy** (NGINX, Envoy) for coarse limits + blocking.  

- **Application Layer** for per-user fine-grained limits (Redis token bucket).  

- **Database / Downstream** protectors for heavy operations.

  

---

  

## 🧪 10) Metrics, Monitoring & Alerts

- Emit metrics for rate-limit rejections (Prometheus counters).  

- Expose dashboards for 429 spikes (possible abuse or bug).  

- Alert on sudden increases in 429 rates.

  

---

  

## 🛠️ 11) Example: fastapi-limiter Integration (Practical)

`fastapi-limiter` implements token bucket via Redis and a middleware/decorator.

  

```python

from fastapi import FastAPI, Depends

from fastapi_limiter import FastAPILimiter

from fastapi_limiter.depends import RateLimiter

import aioredis

  

app = FastAPI()

  

@app.on_event("startup")

async def startup():

    redis = await aioredis.from_url("redis://localhost", encoding="utf8", decode_responses=True)

    await FastAPILimiter.init(redis)

  

@app.get("/limited")

async def limited(dep=Depends(RateLimiter(times=5, seconds=60))):

    return {"ok": True}

```

  

**Pros**: minimal code, production-ready. **Cons**: external dependency, less customization than custom Lua.

  

---

  

## ✅ Best Practices (Production Checklist)

- Prefer **Redis-based** limiters for multi-instance apps.  

- Use **token bucket** for burst control.  

- Put coarse limits at **edge/proxy** and fine limits in the app.  

- Return `Retry-After` & rate-limit headers.  

- Keep scripts atomic (Lua) to avoid race conditions.  

- Test limits under load (locust/jmeter) to find corner cases.  

- Log rejections with context (IP, user, route).  

- Allow whitelisting for health checks/internal services.  

- Design limits per-route: login endpoints stricter than public reads.

  

---

  

## 🧾 References & Further Reading

- Token bucket algorithm (classic).  

- Redis Lua scripts for atomic rate limiting.  

- Nginx `limit_req` and `limit_conn` modules.  

- Cloudflare/Envoy rate limiting docs.  

  

---

  

## 🎯 Summary

- Rate limiting is a layered defense: CDN/proxy + Redis token bucket in-app gives robust protection.  

- For complexity: use `fastapi-limiter` or `slowapi` to avoid reimplementing tricky atomic logic.  

- Always monitor & expose headers so clients behave gracefully.
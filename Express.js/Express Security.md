# Express Security

## 🔹 Concept
Security in Express means reducing attack surface and handling input safely. Focus on headers, CORS, rate limiting, input validation/sanitization, auth, and safe defaults.

---

## 🔹 Key Points
- **Security Headers (Helmet)**: sets sensible HTTP headers (HSTS, X‑Content‑Type‑Options, X‑Frame‑Options, etc.).
- **CORS**: explicitly allow origins, methods, and credentials only when needed.
- **Rate Limiting**: throttle requests to protect from brute force / scraping.
- **Input Validation & Sanitization**: validate schema, strip/escape dangerous input (prevent injection/XSS).
- **Auth**: use JWT or sessions; store secrets in env; rotate and expire tokens.
- **HTTPS**: always in production; secure cookies (`HttpOnly`, `Secure`, `SameSite`).
- **CSRF**: protect state‑changing routes if you use cookies for auth.
- **No Secrets in Code**: use environment variables, vaults, or secret managers.
- **Logging**: log auth failures, unexpected errors; avoid logging sensitive data.
- **Dependency Hygiene**: pin versions, audit (`npm audit`), avoid untrusted packages.

---

## 🔹 Interview Traps
- ❌ Allowing `origin: *` with `credentials: true` in CORS (disallowed, also unsafe).
- ❌ Returning stack traces to clients (leaks internals) — customize error handler by environment.
- ❌ Trusting `req.body` without validation — leads to injections/DoS via large payloads.
- ❌ Storing JWTs in localStorage in browser apps (XSS risk) — prefer `HttpOnly` cookies when possible.
- ❌ Forgetting to limit JSON body size (`express.json({ limit: '...' })`).

---

## 🔹 Code Examples
```js
// Install: npm i helmet cors express-rate-limit express-validator xss-clean hpp compression

const express = require("express");
const helmet = require("helmet");
const cors = require("cors");
const rateLimit = require("express-rate-limit");
const { body, validationResult } = require("express-validator");
const xssClean = require("xss-clean");
const hpp = require("hpp");
const compression = require("compression");

const app = express();

// Trust proxy if behind load balancer (for secure cookies, IPs, etc.)
app.set("trust proxy", 1);

// Parse body with limits
app.use(express.json({ limit: "200kb" }));

// 1) Security headers
app.use(helmet());

// 2) CORS (tight config: allow only your frontend)
app.use(
  cors({
    origin: ["https://app.example.com"],
    methods: ["GET", "POST", "PUT", "DELETE", "PATCH"],
    credentials: true,
  })
);

// 3) Rate limiting (per IP)
const apiLimiter = rateLimit({
  windowMs: 15 * 60 * 1000,
  max: 100, // tune per route (e.g., login lower)
  standardHeaders: true,
  legacyHeaders: false,
});
app.use("/api/", apiLimiter);

// 4) XSS protection (sanitize user input)
app.use(xssClean());

// 5) HTTP Parameter Pollution protection
app.use(hpp());

// 6) Compression (perf + slight obfuscation of sizes)
app.use(compression());

// 7) Example: validated route
app.post(
  "/api/users",
  [
    body("email").isEmail().withMessage("Invalid email"),
    body("name").trim().isLength({ min: 2 }),
    body("age").optional().isInt({ min: 0, max: 130 }),
  ],
  (req, res, next) => {
    const errors = validationResult(req);
    if (!errors.isEmpty()) return res.status(400).json({ errors: errors.array() });
    res.status(201).json({ ok: true });
  }
);

// 8) Centralized error handler (hide stack in prod)
app.use((err, req, res, next) => {
  console.error(err); // replace with proper logger
  const status = err.status || 500;
  const message = process.env.NODE_ENV === "production" ? "Internal Server Error" : err.message;
  res.status(status).json({ error: message });
});

app.listen(3000, () => console.log("Secure server on :3000"));

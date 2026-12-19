# HTTP status codes at a glance

| Outcome | Code | Example |
|---|---|---|
| Success with body | 200 | Read one lesson |
| Created | 201 | New resource with a location |
| Accepted | 202 | Work may still be pending |
| Success without body | 204 | Delete completed |
| Malformed request | 400 | Invalid request syntax |
| Authentication needed | 401 | Missing or invalid credentials |
| Forbidden | 403 | Caller lacks permission |
| Missing resource | 404 | Unknown lesson |
| Conflict | 409 | Duplicate unique key |
| Unsupported media type | 415 | Text sent to a JSON-only endpoint |
| Validation failed | 422 | FastAPI rejected a nonpositive ID |
| Too many requests | 429 | Client exceeded a rate limit |
| Unexpected server error | 500 | Unhandled exception |
| Temporarily unavailable | 503 | Dependency unavailable during maintenance |

[Full notes](HTTP%20Status%20Codes.md) · [Example API](../study_app.py)

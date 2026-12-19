# Logging Middleware

## Time the request path

`measure_request` records `perf_counter()` before and after `await call_next(request)`. Its `Server-Timing` value reports elapsed milliseconds until the response is available to the middleware.

That measurement can exclude streaming the body, network transfer and background work. Log the route template and status to compare similar requests. Avoid raw authorization headers, bodies and query strings.

## Try it

Run `python -m pytest -q -k timing`. Why is checking the header format more robust than asserting an exact duration?

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

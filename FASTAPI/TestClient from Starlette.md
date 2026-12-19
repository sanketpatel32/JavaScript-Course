# TestClient from Starlette

## Exercise the app without a listening port

`fastapi.testclient.TestClient` lets a synchronous test call the ASGI application in-process. Use `with TestClient(app) as client` when the test needs startup and shutdown handling.

The example uses `client.get("/titles")` and checks text and media type. For JSON, check the status before reading the body so a routing failure is easy to diagnose.

## Try it

Run `python -m pytest -q -k plain_text`. Compare `response.text` with the JSON response from lesson detail.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

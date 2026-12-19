# Custom Response Classes

## Choose a representation the client can read

`GET /titles` declares `PlainTextResponse`. Clients see a text media type and receive the title without JSON string quotes. `GET /lessons/1` returns a structured `Lesson` instead.

Declare the class on the route so the OpenAPI declaration describes the response. A response constructed directly bypasses the normal conversion of returned values. Supply only fields intended for the caller.

## Try it

Add a second lesson to a local test override. Check the newline between titles and the response media type.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

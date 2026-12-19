# Integration Tests vs Unit Tests

## Choose the boundary deliberately

A unit test can call `read_lesson(1, catalog)` with a small in-memory mapping. This checks selection logic without parsing a path or applying response validation.

`TestClient` exercises routing, validation, dependency injection, middleware and serialization together. These tests still use an in-memory catalog. They cannot prove a database migration or network proxy works.

## Try it

Call the function directly with zero, then request `/lessons/0` through the client. Identify which layer enforces the positive ID rule.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

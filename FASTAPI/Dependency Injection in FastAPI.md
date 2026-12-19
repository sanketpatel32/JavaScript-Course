# Dependency Injection in FastAPI

## Provide a catalog per request

`Catalog` uses `Annotated` with `Depends(get_lessons)`. FastAPI resolves that dependency and passes the mapping into the handler. Both the title list and lesson detail can share the provider without constructing a client inside each route.

In tests, use the original callable as the key in `app.dependency_overrides`. When a provider acquires a resource such as a database session, use a dependency with `yield` and release the resource in `finally`.

## Try it

Run `python -m pytest -q -k override_catalog`. Change the fake mapping to include a second lesson and assert its title.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

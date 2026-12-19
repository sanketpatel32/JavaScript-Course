# Uvicorn and Gunicorn

## How an ASGI server loads an app

From the project root, `python -m uvicorn study_app:app --host 127.0.0.1 --port 8000` imports the module `study_app` and serves its `app` object. Reload is for development.

Uvicorn can manage workers directly. When using a process manager such as Gunicorn on a supported system, choose an ASGI-compatible worker. Each process has its own memory and connection pools.

## Try it

Explain why a counter stored in a Python global can disagree between two requests handled by different workers.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

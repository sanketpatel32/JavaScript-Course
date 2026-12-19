# CI CD Pipeline for FastAPI

## What should move from testing to release?

Build once from a named commit, record the artifact digest and promote that same artifact between environments. Rebuilding during promotion can change dependencies even if source files stay identical.

Run a small readiness check before directing traffic to the new version. Keep the last known working image available. A database migration can make an otherwise simple rollback unsafe. Prefer additive changes until old readers have stopped.

## Try it

Write a rollback plan for renaming a database column while old and new workers coexist.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

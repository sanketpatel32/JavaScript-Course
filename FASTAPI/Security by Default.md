# Security by Default

## Separate identity, permission and output

The local example has no accounts. Before storing private lessons, resolve the current user through a dependency and scope each query to the caller’s permitted catalog. A valid lesson ID alone proves no right to read it.

Keep public response fields explicit. Test that one user cannot read or edit another user’s record, and that denied writes do not enqueue work. Use isolated fixtures with synthetic users.

## Try it

Design an access table for a public lesson, a private draft and a missing record. Include anonymous, owner and unrelated signed-in callers.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

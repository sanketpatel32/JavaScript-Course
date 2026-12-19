# When to Use Async vs Sync

## Choose by the work being done

An async WebSocket handler awaits `receive_text()` so other tasks can run while it waits. A synchronous database client can instead be called from a regular `def` route that FastAPI runs in a worker thread.

A blocking helper called directly inside `async def` still blocks the event loop. Use an asynchronous client or move the blocking call off the loop. CPU-heavy jobs need their own resource budget.

## Try it

Classify an HTTP call with an async client, a legacy blocking file read and a long video transcode. Choose an execution model for each.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

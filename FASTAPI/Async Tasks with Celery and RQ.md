# Async Tasks with Celery and RQ

## When work must survive an API restart

Suppose a lesson export takes a minute. Save an export ID and a pending status, enqueue the ID, and return a status URL. A separate worker claims the job, builds the file and marks it ready. Both Celery and RQ let a Python worker process jobs outside the request.

What happens if the worker writes the file and then loses its connection? Give the output a stable name derived from the export ID. A retry should return the same artifact. If a database commit and enqueue must agree, store a pending job in the same transaction and have a dispatcher retry delivery.

## Try it

Draw the states for a failed export. Decide when to stop retrying and what the status endpoint returns.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

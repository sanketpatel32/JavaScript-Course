# Background Tasks

## Post-response work

The example accepts a view with `POST /lessons/1/views`. FastAPI collects the callable and its arguments in `BackgroundTasks`. Passing `record_view` schedules it. Passing `record_view(lesson_id)` would run the function while constructing the response.

The process might stop after it responds. A missing diagnostic line is tolerable here. Use durable storage and a worker for a receipt or import that must survive a restart.

## Try it

Run `python -m pytest -q -k valid_views`. Why does the missing lesson produce no recorded view?

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

# Structured Logging (JSON logs for prod)

## Make events queryable

Use one object per event with stable field names and units. An example is `{"event":"lesson.read","route":"/lessons/{lesson_id}","status":200,"duration_ms":3.7}`. Keep durations and statuses numeric.

Use a JSON encoder so quotes and newlines in values cannot corrupt the log format. Prefer a bounded route template for aggregation and a separate request ID for tracing a single call.

## Try it

Write one 404 and one 200 event. Decide which fields to group by when measuring failures per route.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

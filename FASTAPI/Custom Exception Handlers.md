# Custom Exception Handlers

## One public response for a domain error

`read_lesson` raises `MissingLesson` when a valid ID has no record. The registered handler turns that exception into HTTP 404 with a stable `lesson_missing` code. The catalog can signal absence without knowing the response format.

Keep malformed IDs separate. The positive-integer constraint rejects zero before lookup. Avoid returning database messages or tracebacks to the client.

## Try it

Compare `GET /lessons/0` with `GET /lessons/42`. Explain why only the second calls the handler.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

# HTTPException Usage

## Rejecting an invalid operation

The `view` route raises `HTTPException(status_code=404, detail="Unknown lesson")` before it schedules work. Raising interrupts normal control flow. Returning an exception object would send it through the ordinary response path.

Use a route-level HTTP exception when the decision belongs to the HTTP layer. A shared domain failure can instead be mapped centrally, as `MissingLesson` is in the example.

## Try it

Post a view for a missing ID and assert both the response code and the absence of a callback.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

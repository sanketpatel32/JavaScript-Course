# Error-First Development

## Define the failing requests first

For lesson lookup, write three expectations before implementing the handler. A valid existing ID returns 200, an unknown positive ID returns 404, and zero fails validation with 422.

Now decide what a failed storage connection means. It does not prove that the lesson is missing. Keep the internal error for operators and use a separate, safe service-failure response.

## Try it

Run `python -m pytest -q -k "missing or validation"`. Sketch a fourth test that makes the dependency unavailable.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

# pytest with FastAPI

## Write a focused regression test

Start with one observable contract. `test_validation_precedes_lookup` requests `/lessons/0` and checks for 422. The shared fixture creates the test client and closes it after each test.

Use `python -m pytest -q -k validation` to run just that case. Run the complete suite before committing so dependency overrides or global state cannot silently affect a later test.

## Try it

Add a parameterized test for zero, a negative number and a non-integer ID. Each should fail path validation.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

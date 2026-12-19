# Mocking Database & Dependencies

## Replace one provider and restore it

The example test uses `monkeypatch.setitem(study.app.dependency_overrides, study.get_lessons, lambda: {})`. This changes the catalog for one test while preserving routing and validation. Pytest restores the prior mapping afterward.

For an async resource with cleanup, mirror its lifetime in the test provider. A fake can isolate error handling but cannot verify real query constraints or transaction boundaries.

## Try it

Run the override test alone and then the whole suite. The normal catalog must still return lesson 1.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

# Maintainability Practices

## Separate changes that have different reasons

A route translates HTTP input, a service decides what is allowed, and a repository loads data. The small catalog needs only a dependency and handlers. Add a service when a rule must be shared, such as whether an instructor may publish a lesson.

A useful boundary lets the storage implementation change without rewriting every API test. Avoid creating an interface for each function before a second implementation or testing need appears.

## Try it

Move one policy decision into a pure function and write two tests that do not import the web framework.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

# CI CD Integration (GitHub Actions)

## A repeatable pull request check

Run the same command on a clean checkout that you use locally. The [course workflow](../.github/workflows/course.yml) installs the example dependencies, checks the note index and runs the API tests. A failed command fails the job.

Read-only repository access is sufficient. These examples need no deployment keys. Keep publishing in a separate job gated on successful checks and the intended release branch.

## Try it

Temporarily change an expected status in a local test, run it and restore it. Find the assertion and actual status in the failure message.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

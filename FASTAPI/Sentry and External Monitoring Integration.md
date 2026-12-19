# Sentry and External Monitoring Integration

## What belongs in an error report?

A useful exception report contains the release, environment, route template and a correlation ID. These fields let an operator compare a new deployment with the previous one and locate related internal logs.

Use an allowlist for context. Remove credentials, cookies and personal data before export. Handle expected validation failures separately so ordinary user mistakes do not overwhelm incident alerts.

## Try it

Draft a sanitized report for a catalog timeout. Identify the fields that would tie it to a release without identifying the reader.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

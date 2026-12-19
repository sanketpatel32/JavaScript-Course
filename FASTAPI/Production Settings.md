# Production Settings

## Configuration at startup

Keep the application importable without connecting to production services. Validate required settings before accepting traffic. A missing database URL should produce a clear startup failure without exposing its value.

Separate local reload settings from deployment settings. Size connection pools across all workers and replicas. Four replicas with two workers and five connections each can reserve forty connections before overflow.

## Try it

Compute a pool budget when the server permits sixty connections and twelve are reserved for other clients.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

# Cloud Deployment (AWS GCP Azure)

## Moving a local app to a managed service

A containerized ASGI service can run on AWS App Runner, Google Cloud Run or Azure Container Apps. For each target, identify the required listen port, the identity used to reach storage, and where logs go. Bind the container process to its configured interface and port.

Two replicas have separate memory. The example catalog is deliberately disposable. Persist shared changes in an external store and give the service identity only the permissions it needs.

## Try it

Sketch two replicas behind a router. Trace one write to the first replica and a later read on the second.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

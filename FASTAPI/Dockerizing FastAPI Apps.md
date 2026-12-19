# Dockerizing FastAPI Apps

## Packaging the lesson server

Build from the repository root so the dependency file and module are in the build context. Install requirements before copying the module, allowing source edits to reuse the dependency layer. Copy only the files needed at runtime.

A minimal container command is `python -m uvicorn study_app:app --host 0.0.0.0 --port 8000`. Run under an unprivileged user and publish the port only on loopback during local practice. Supply configuration at runtime.

## Try it

Explain why a container listening only on its own loopback interface cannot normally receive traffic forwarded to its network interface.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

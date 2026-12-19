# Reverse Proxy with Nginx

## What the proxy forwards

A reverse proxy accepts client traffic and forwards a request to the ASGI service. If the application is published under `/learn`, decide which layer removes that prefix and configure the application root path consistently.

Trust forwarded scheme and client information only from a known proxy. A mismatched scheme can produce incorrect redirects. WebSocket connections also require forwarding the upgrade request.

## Try it

Trace `/learn/docs` and its OpenAPI request. List the path seen by the proxy and the path the app should receive.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

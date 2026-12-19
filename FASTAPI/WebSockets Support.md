# WebSockets Support

## A two-way connection

The example accepts `/echo`, receives one text frame at a time and sends the same text back. Disconnects end the loop. The `websocket_connect` test sends two messages through one connection.

An echo example is local practice. For a shared room, check membership, bound message sizes and handle slow readers. Multiple workers need a way to distribute messages to connections held by other workers.

## Try it

Run `python -m pytest -q -k socket` and add an assertion for an empty text message.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

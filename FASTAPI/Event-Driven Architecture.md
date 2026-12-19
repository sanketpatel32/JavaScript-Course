# Event-Driven Architecture

## A lesson-view event

An event describes something that happened. A sample `lesson.viewed` record carries an event ID, lesson ID, timestamp and schema version. A counter and a recommendation job can consume it independently.

A worker can process an event and stop before acknowledging it. Store a processed event ID and apply the counter update in one transaction so a duplicate delivery has no additional effect.

## Try it

Send the same event twice on paper. Then send a distinct event for the same lesson. The final count should be two.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

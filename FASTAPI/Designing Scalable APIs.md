# Designing Scalable APIs

## Bound the cost of a read

Imagine `/titles` now returns a million entries. Replace the full scan with a bounded page ordered by a stable key. For a unique numeric ID, request rows after the last ID, order by ID and fetch one extra row to determine whether a next page exists.

Support that order with an index. Set server-side page limits and measure query time, serialized size and tail latency. A cache must include the tenant, filters and cursor in its key.

## Try it

Walk through two pages of IDs 1, 3, 5 and 7 with a page size of two. Delete ID 1 between requests and compare offset and cursor results.

[Course index](../README.md) · [Example API](../study_app.py) · [Tests](../test_study.py)

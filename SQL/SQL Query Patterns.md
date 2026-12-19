# SQL query patterns

Assume a PostgreSQL table `notes(id, author_id, title)` with a unique primary key on `id` and an `authors(id, name)` table.

## Include authors with no notes

```sql
SELECT a.id, a.name, COUNT(n.id) AS total
FROM authors AS a
LEFT JOIN notes AS n ON n.author_id = a.id
GROUP BY a.id, a.name;
```

Counting the nullable note ID avoids counting the unmatched join row as a note.

## Continue after a cursor

```sql
SELECT id, title FROM notes
WHERE author_id = $1 AND id > $2
ORDER BY id LIMIT 20;
```

Use the last returned ID for the next page. An index on `(author_id, id)` supports the filter and order.

## Update only a matching author's note

```sql
INSERT INTO notes (id, author_id, title) VALUES ($1, $2, $3)
ON CONFLICT (id) DO UPDATE SET title = EXCLUDED.title
WHERE notes.author_id = EXCLUDED.author_id
RETURNING id;
```

Derive the author ID from the authenticated session. A conflicting row owned by another author returns no ID and remains unchanged.

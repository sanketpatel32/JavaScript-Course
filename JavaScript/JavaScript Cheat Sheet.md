# JavaScript quick reference

| Task | Expression | Watch for |
|---|---|---|
| Default a missing value | `count ?? 10` | Preserves zero and false |
| Read an optional field | `user?.profile?.name` | Missing parents produce undefined |
| Transform each item | `items.map(item => item.id)` | Returns a new array |
| Keep some items | `items.filter(item => item.active)` | Objects are still shared |
| Combine values | `items.reduce((n, item) => n + item.qty, 0)` | Supply the initial value for an empty list |
| Run independent reads | `await Promise.all(ids.map(load))` | A rejection does not cancel other reads |

Try comparing `0 || 10` and `0 ?? 10`. Which expression preserves an intentionally empty inventory?

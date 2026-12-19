# Code splitting and lazy loading

A large report that opens only when the user asks for it can live in a separate bundle. Declare the lazy import at module scope so rendering the parent does not create a new component identity.

```jsx
import { lazy, Suspense, useState } from "react";

const Report = lazy(() => import("./Report.jsx"));

export default function Dashboard() {
  const [open, setOpen] = useState(false);
  return (
    <>
      <button onClick={() => setOpen(true)}>Show report</button>
      {open && (
        <Suspense fallback={<p role="status">Loading report…</p>}>
          <Report />
        </Suspense>
      )}
    </>
  );
}
```

Provide a default export in `Report.jsx`. The fallback covers the pending import. If the import rejects, an enclosing [error boundary](Error%20Boundaries.md) can display a recovery action.

## Try it

Build a production bundle, open the network panel with caching disabled and load the dashboard. Check whether the report chunk loads before or after clicking the button. Bundlers may preload modules, so measure the requests before claiming a speedup.

[Course index](../README.md)

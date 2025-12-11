# React Performance

## Definition
- React is efficient by default, but poorly structured components can cause **unnecessary re-renders** and performance bottlenecks.
- Performance optimization in React means ensuring components only re-render when necessary and expensive calculations are minimized.

---

## Common Optimization Techniques

### 1. React.memo
- Higher-order component that **memoizes functional components**.
- Prevents re-render if props haven’t changed.
- Works best for **pure components**.

### 2. useMemo
- Memoizes the **result of an expensive calculation**.
- Runs only when dependencies change.
- Prevents recalculating on every render.

### 3. useCallback
- Memoizes a **function reference**.
- Prevents re-creation of functions across renders.
- Useful when passing callbacks to memoized child components.

### 4. Code Splitting & Lazy Loading
- Use `React.lazy` + `Suspense` to load components **on demand**.
- Improves **initial load time**.

### 5. Other Best Practices
- Keep state local where possible (avoid lifting too much).
- Avoid anonymous functions inside JSX if they cause child re-renders.
- Virtualize long lists (`react-window`, `react-virtualized`).
- In React 18, **automatic batching** reduces re-renders by grouping updates.

---

## Key Interview Points
- **React.memo** → skips re-render if props don’t change.  
- **useMemo vs useCallback**:  
  - `useMemo` → memoizes a **value**.  
  - `useCallback` → memoizes a **function**.  
- Memoization adds overhead — use it only for **expensive operations or deeply nested trees**.  
- Profiling (React DevTools Profiler) is the first step before optimization.  

---

## Code Examples

```jsx
// React.memo Example
const Child = React.memo(function Child({ value }) {
  console.log("Child rendered");
  return <p>{value}</p>;
});

// useMemo Example
function ExpensiveComponent({ num }) {
  const result = React.useMemo(() => {
    console.log("Running expensive calculation...");
    return num * 2;
  }, [num]);

  return <p>Result: {result}</p>;
}

// useCallback with React.memo
function Parent() {
  const [count, setCount] = React.useState(0);

  const increment = React.useCallback(() => setCount(c => c + 1), []);

  return (
    <div>
      <ChildButton onClick={increment} />
      <p>Count: {count}</p>
    </div>
  );
}

const ChildButton = React.memo(({ onClick }) => {
  console.log("ChildButton rendered");
  return <button onClick={onClick}>Increment</button>;
});

// Code Splitting Example
const LazyComponent = React.lazy(() => import("./LazyComponent"));

function App() {
  return (
    <React.Suspense fallback={<p>Loading...</p>}>
      <LazyComponent />
    </React.Suspense>
  );
}

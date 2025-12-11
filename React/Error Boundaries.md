# Error Boundaries

## Definition
- **Error Boundaries** are special React components that catch JavaScript errors in their child component tree.
- They prevent the entire app from crashing by **gracefully handling errors** and displaying a fallback UI.

---

## Why They Exist
- In React, runtime errors inside a component (like during rendering, lifecycle methods, or constructors) would otherwise **unmount the entire component tree**.
- Error Boundaries isolate those errors to specific parts of the UI.

---

## How to Create an Error Boundary
- Only **class components** can be Error Boundaries.
- Implement one or both of these lifecycle methods:
  - `static getDerivedStateFromError(error)` → update state to show fallback UI.
  - `componentDidCatch(error, info)` → log the error (e.g., to an error tracking service).

---

## What Error Boundaries Catch
✅ Rendering errors  
✅ Errors in lifecycle methods  
✅ Errors in constructors of child components  

❌ They do NOT catch:  
- Errors in event handlers (use try/catch instead)  
- Asynchronous code (e.g., `setTimeout`, Promises)  
- Server-side rendering errors  

---

## Key Interview Points
- Only **class components** can be error boundaries (functional components cannot, unless wrapped with a library like `react-error-boundary`).
- Best practice: place them around **critical sections** (like a widget or sidebar), not the entire app.
- Useful for **logging errors** (to services like Sentry).

---

## Code Examples

```jsx
// Error Boundary Class Component
class ErrorBoundary extends React.Component {
  constructor(props) {
    super(props);
    this.state = { hasError: false };
  }

  static getDerivedStateFromError(error) {
    // Update state to display fallback UI
    return { hasError: true };
  }

  componentDidCatch(error, info) {
    // Log error details (e.g., to Sentry)
    console.error("Error caught by boundary:", error, info);
  }

  render() {
    if (this.state.hasError) {
      return <h2>Something went wrong.</h2>;
    }
    return this.props.children;
  }
}

// Usage
function BuggyComponent() {
  throw new Error("Crashed!");
  return <p>This will never render</p>;
}

function App() {
  return (
    <ErrorBoundary>
      <BuggyComponent />
    </ErrorBoundary>
  );
}

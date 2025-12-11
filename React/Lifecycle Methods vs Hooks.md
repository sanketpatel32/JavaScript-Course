# Lifecycle Methods vs Hooks

## Definition
- In React, components have **lifecycle phases**: Mounting, Updating, and Unmounting.
- **Class components** handle lifecycle with special methods.
- **Functional components** handle lifecycle with the `useEffect` hook.

---

## Lifecycle in Class Components
- **Mounting** (when component is created & added to DOM):
  - `constructor()`
  - `componentDidMount()`
- **Updating** (when props or state change):
  - `componentDidUpdate(prevProps, prevState)`
- **Unmounting** (when component is removed from DOM):
  - `componentWillUnmount()`

---

## Lifecycle in Functional Components
- `useEffect` replaces lifecycle methods:
  - **Mounting** → `useEffect(() => { ... }, [])`
  - **Updating** → `useEffect(() => { ... }, [dependencies])`
  - **Unmounting** → cleanup function inside `useEffect`

---

## componentDidMount vs useEffect
- `componentDidMount` → Runs once after initial render (setup, API calls).
- `useEffect` with empty dependency array (`[]`) → Same as `componentDidMount`.
- Cleanup function inside `useEffect` → Same as `componentWillUnmount`.

---

## Key Interview Points
- Hooks unify lifecycle handling into one API (`useEffect`) instead of many methods.
- `useEffect` runs **after rendering**, never before.
- Multiple `useEffect` hooks can exist in one component (better separation of concerns).
- Cleanup function in `useEffect` is critical for avoiding **memory leaks** (e.g., remove event listeners, cancel timers).

---

## Code Examples

```jsx
// Class Component Lifecycle
class ExampleClass extends React.Component {
  componentDidMount() {
    console.log("Mounted");
  }

  componentDidUpdate(prevProps, prevState) {
    console.log("Updated");
  }

  componentWillUnmount() {
    console.log("Unmounted");
  }

  render() {
    return <p>Hello from Class Component</p>;
  }
}

// Functional Component with useEffect
function ExampleFunctional() {
  React.useEffect(() => {
    console.log("Mounted");

    return () => {
      console.log("Unmounted");
    };
  }, []);

  return <p>Hello from Functional Component</p>;
}

// Updating with dependencies
function Counter() {
  const [count, setCount] = React.useState(0);

  React.useEffect(() => {
    console.log("Count updated:", count);
  }, [count]);

  return (
    <button onClick={() => setCount(count + 1)}>
      Count: {count}
    </button>
  );
}

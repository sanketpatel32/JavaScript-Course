# State in React

## Definition
- **State** represents data that can change over time and affects how a component renders.
- Unlike props (which are read-only), state is **mutable** and managed within the component.
- When state changes, React **re-renders** the component.

---

## State in Functional Components
- Managed with the **`useState` hook**.
- `useState` returns an array: `[currentValue, setValueFunction]`.
- State updates are **asynchronous** and may be batched.

---

## State in Class Components
- Managed with `this.state` object.
- Updated using `this.setState()`.
- `setState` merges the update with existing state (unlike `useState`, which replaces).

---

## Batching Updates
- React **batches multiple state updates** into a single re-render for performance.
- Example: multiple `setState` or `setCount` calls inside the same event handler result in **one render**, not many.
- In React 18, batching works across **promises, async/await, and timeouts** as well.

---

## Key Interview Points
- Props are immutable, but state is local and mutable.
- State updates are **asynchronous**; never rely on immediate value after update.
- Use the **functional form** of state updates when the new state depends on the old one.
- Batching reduces unnecessary re-renders, improving performance.

---

## Code Examples

```jsx
// Functional Component with useState
function Counter() {
  const [count, setCount] = React.useState(0);

  return (
    <div>
      <p>Count: {count}</p>
      <button onClick={() => setCount(count + 1)}>Increment</button>
    </div>
  );
}

// Batching in functional component (React 18+)
function BatchExample() {
  const [count, setCount] = React.useState(0);
  const [text, setText] = React.useState("");

  const handleClick = () => {
    setCount(c => c + 1);
    setText("Updated");
    // React batches both updates → only 1 re-render
  };

  return <button onClick={handleClick}>Click Me</button>;
}

// Class Component with state and setState
class CounterClass extends React.Component {
  constructor(props) {
    super(props);
    this.state = { count: 0 };
  }

  increment = () => {
    this.setState(prevState => ({ count: prevState.count + 1 }));
  };

  render() {
    return (
      <div>
        <p>Count: {this.state.count}</p>
        <button onClick={this.increment}>Increment</button>
      </div>
    );
  }
}

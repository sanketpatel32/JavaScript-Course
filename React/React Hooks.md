# React Hooks

## Definition
- Hooks are special functions introduced in **React 16.8** that let functional components use **state and lifecycle features**.
- They replace the need for most class components.
- Rules of Hooks:
  - Only call hooks **at the top level** (not inside loops, conditions, or nested functions).
  - Only call hooks from **React functions** (components or custom hooks).

---

## Commonly Asked Hooks

### 1. useState
- Declares state in a functional component.
- Returns `[state, setState]`.
- State updates are asynchronous and may be batched.

### 2. useEffect
- Handles **side effects** (API calls, subscriptions, timers).
- Accepts dependencies to control when it runs.
  - `[]` → runs once on mount.
  - `[var]` → runs on mount + when `var` changes.
- Cleanup function removes listeners/subscriptions (like `componentWillUnmount`).

### 3. useContext
- Allows access to **Context API** values without prop drilling.
- Consumes values provided by `Context.Provider`.

### 4. useReducer
- Alternative to `useState` for complex state logic.
- Uses a **reducer function** `(state, action) => newState`.
- Common in state management patterns (similar to Redux).

### 5. useRef
- Creates a **mutable reference** that persists across renders.
- Common use cases:
  - Accessing DOM nodes.
  - Storing values that don’t trigger re-renders.

### 6. useMemo
- Memoizes the **result of a computation**.
- Prevents expensive recalculations unless dependencies change.

### 7. useCallback
- Memoizes a **function** definition.
- Prevents unnecessary re-creation of functions on re-renders.
- Useful when passing callbacks to child components (to prevent re-renders).

---

## Key Interview Points
- Hooks unify state and side-effects in functional components.
- `useState` for simple state; `useReducer` for complex logic.
- `useEffect` runs **after render**, not before.
- `useMemo` and `useCallback` are performance optimizations — don’t overuse.
- `useRef` does **not** cause re-renders when updated.
- React follows **Rules of Hooks** to maintain predictable behavior.

---

## Code Examples

```jsx
// useState
function Counter() {
  const [count, setCount] = React.useState(0);
  return <button onClick={() => setCount(count + 1)}>Count: {count}</button>;
}

// useEffect
function Timer() {
  const [time, setTime] = React.useState(0);

  React.useEffect(() => {
    const interval = setInterval(() => setTime(t => t + 1), 1000);
    return () => clearInterval(interval); // cleanup
  }, []);

  return <p>Time: {time}</p>;
}

// useContext
const ThemeContext = React.createContext("light");
function ThemedButton() {
  const theme = React.useContext(ThemeContext);
  return <button className={theme}>I am {theme}</button>;
}

// useReducer
function reducer(state, action) {
  switch (action.type) {
    case "increment": return { count: state.count + 1 };
    default: return state;
  }
}
function ReducerExample() {
  const [state, dispatch] = React.useReducer(reducer, { count: 0 });
  return <button onClick={() => dispatch({ type: "increment" })}>{state.count}</button>;
}

// useRef
function InputFocus() {
  const inputRef = React.useRef();
  return (
    <div>
      <input ref={inputRef} />
      <button onClick={() => inputRef.current.focus()}>Focus</button>
    </div>
  );
}

// useMemo
function ExpensiveCalc({ num }) {
  const result = React.useMemo(() => {
    console.log("Calculating...");
    return num * 2;
  }, [num]);
  return <p>Result: {result}</p>;
}

// useCallback
function Button({ onClick }) {
  return <button onClick={onClick}>Click</button>;
}
function Parent() {
  const [count, setCount] = React.useState(0);
  const handleClick = React.useCallback(() => setCount(c => c + 1), []);
  return <Button onClick={handleClick} />;
}

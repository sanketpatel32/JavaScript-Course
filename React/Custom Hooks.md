# Custom Hooks

## Definition
- **Custom Hooks** are user-defined functions in React that use built-in hooks (`useState`, `useEffect`, etc.) to encapsulate reusable logic.
- They let you **share logic between components** without duplicating code or restructuring components.

---

## Why Use Custom Hooks
- Encapsulate **stateful logic** (e.g., fetching data, form handling, timers).
- Promote **code reusability** and cleaner components.
- Improve **readability and testability**.
- Follow React’s **declarative** style by abstracting side-effects and state management.

---

## Conventions
- Must start with the prefix **`use`** (e.g., `useFetch`, `useToggle`).
- Can call other hooks inside (but must follow the **Rules of Hooks**).
- Return values (state, functions, refs) to be used in consuming components.

---

## Key Interview Points
- Custom Hooks do not add new functionality — they just **reuse existing hooks logic**.
- Useful for separating **UI logic vs business logic**.
- Naming convention (`useX`) helps React enforce hook rules.
- They don’t render UI; only manage logic/data.
- Custom Hooks can internally use multiple hooks (`useState`, `useEffect`, etc.).

---

## Code Examples

```jsx
// Custom Hook: useToggle
function useToggle(initialValue = false) {
  const [value, setValue] = React.useState(initialValue);
  const toggle = () => setValue(v => !v);
  return [value, toggle];
}

// Using useToggle in a component
function ToggleButton() {
  const [isOn, toggle] = useToggle();
  return <button onClick={toggle}>{isOn ? "ON" : "OFF"}</button>;
}

// Custom Hook: useFetch (for data fetching)
function useFetch(url) {
  const [data, setData] = React.useState(null);
  const [loading, setLoading] = React.useState(true);

  React.useEffect(() => {
    fetch(url)
      .then(res => res.json())
      .then(json => {
        setData(json);
        setLoading(false);
      });
  }, [url]);

  return { data, loading };
}

// Using useFetch
function Users() {
  const { data, loading } = useFetch("https://jsonplaceholder.typicode.com/users");
  if (loading) return <p>Loading...</p>;
  return <ul>{data.map(user => <li key={user.id}>{user.name}</li>)}</ul>;
}

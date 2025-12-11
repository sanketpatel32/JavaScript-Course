# JSX (JavaScript XML)

## Definition
- JSX is a **syntax extension** for JavaScript used in React.
- It looks like HTML but compiles down to `React.createElement()` calls.
- Not required to use React, but makes UI code cleaner and more readable.

---

## Why JSX is Used (Interview Focus)
- Makes UI **declarative** and closer to HTML structure.
- Easier to visualize the component’s structure.
- Allows embedding **JavaScript expressions** inside `{}`.
- Improves developer productivity compared to raw `React.createElement`.

---

## Rules of JSX
- Must return **one parent element** (wrap with `<div>` or `<>` fragment).
- **Attributes use camelCase** (e.g., `className`, `onClick`, `tabIndex`).
- **JavaScript expressions go inside `{}`**.
- Self-closing tags are required (`<img />`, `<br />`).
- JSX cannot contain `if`/`for` directly — must use ternary or map.

---

## Common Interview Points
- JSX is not HTML, it is syntactic sugar for `React.createElement`.
- Helps prevent **XSS attacks** — JSX escapes values by default.
- Expressions allowed: variables, functions, ternary operators, `map()`.
- Statements like `if`, `for`, or `switch` are not valid inside JSX.

---

## Code Examples

```jsx
// Basic JSX
const heading = <h1>Hello, React!</h1>;

// Embedding expressions
const name = "Isha";
const greeting = <p>Hello, {name}</p>;

// Must return one parent element
function App() {
  return (
    <>
      <h1>Title</h1>
      <p>Subtitle</p>
    </>
  );
}

// JSX compiles to React.createElement
const element = React.createElement("h1", null, "Hello, React!");

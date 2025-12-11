# Components in React

## Definition
- Components are the **building blocks** of React applications.
- A component is a reusable piece of UI logic that returns JSX.
- Two main types: **Functional Components** and **Class Components**.

---

## Functional Components
- Simple JavaScript functions that return JSX.
- Use React Hooks (`useState`, `useEffect`, etc.) for state and lifecycle.
- Preferred in modern React (lighter, easier to test, more readable).

---

## Class Components
- ES6 classes that extend `React.Component`.
- Use `this.state` for local state and lifecycle methods like `componentDidMount`.
- Less common in modern React (mostly legacy codebases).

---

## Props
- **Props (properties)** are used to pass data **from parent to child**.
- Props are **read-only** (cannot be modified by child).
- Can pass any type of data: strings, numbers, arrays, objects, functions, JSX.

---

## defaultProps
- Define **default values** for props if they are not provided by parent.
- Prevents `undefined` errors when props are missing.
- Can be set on functional or class components.

---

## Key Interview Points
- Functional components are now the **standard** (with Hooks).
- Props are immutable, while state is mutable.
- `defaultProps` help make components more robust.
- React components must start with **capital letters** (React treats lowercase as DOM tags).

---

## Code Examples

```jsx
// Functional Component with props
function Greeting({ name }) {
  return <h1>Hello, {name}</h1>;
}

// Using the component
<Greeting name="Isha" />

// Functional Component with defaultProps
function Welcome({ message }) {
  return <p>{message}</p>;
}
Welcome.defaultProps = {
  message: "Welcome to React!"
};

// Class Component with props and state
class Counter extends React.Component {
  constructor(props) {
    super(props);
    this.state = { count: 0 };
  }
  render() {
    return (
      <div>
        <p>{this.props.label}: {this.state.count}</p>
        <button onClick={() => this.setState({ count: this.state.count + 1 })}>
          Increment
        </button>
      </div>
    );
  }
}

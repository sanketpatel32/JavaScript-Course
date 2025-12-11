# State Management in React

## Definition
- **State management** in React is how data is stored, updated, and shared across components.
- State can live in:
  - **Local Component State** → managed with `useState` or `useReducer`.
  - **Global State** → shared across multiple components using Context or libraries like Redux, Zustand, Recoil.

---

## Types of State

### 1. Local State
- Managed inside a single component with `useState`.
- Best for UI-related state (form inputs, toggles, modals).

### 2. Global State
- Needed when multiple components require access to the same data (auth, theme, cart).
- Avoids **prop drilling**.

### 3. Server State
- Data fetched from an API (e.g., `useEffect` + `fetch`).
- Often managed with libraries like React Query or SWR.

---

## Approaches to State Management

### Context API
- Built-in solution for lightweight global state.
- Uses `Provider` + `useContext`.
- Good for themes, user auth, language.

### Redux
- Predictable **state container**.
- Uses actions, reducers, and a central store.
- Great for **complex apps** with strict state flows.
- Middleware like **Redux Thunk / Redux Saga** handle async logic.

### Zustand
- Lightweight state management library.
- Minimal boilerplate, uses hooks.
- Example: `const useStore = create(set => ({ count: 0, inc: () => set(s => ({ count: s.count + 1 })) }))`

### Recoil
- Experimental library from Facebook.
- State is broken into **atoms** and **selectors**.
- Good for apps needing fine-grained reactivity.

---

## Key Interview Points
- Local state is simplest, but **doesn’t scale well** for large apps.
- Context API is **not a full replacement** for Redux — can cause re-renders if overused.
- Redux is still widely asked in interviews because of its **predictable state flow**.
- Zustand and Recoil are modern alternatives, but less likely to be asked unless the company uses them.
- For server state, tools like React Query often complement global state libraries.

---

## Code Examples

```jsx
// Context API Example
const ThemeContext = React.createContext();

function App() {
  return (
    <ThemeContext.Provider value="dark">
      <Toolbar />
    </ThemeContext.Provider>
  );
}

function Toolbar() {
  const theme = React.useContext(ThemeContext);
  return <button className={theme}>Themed Button</button>;
}

// Redux Example (basic)
import { createStore } from "redux";
import { Provider, useDispatch, useSelector } from "react-redux";

const reducer = (state = { count: 0 }, action) => {
  switch (action.type) {
    case "INCREMENT": return { count: state.count + 1 };
    default: return state;
  }
};
const store = createStore(reducer);

function Counter() {
  const count = useSelector(state => state.count);
  const dispatch = useDispatch();
  return (
    <>
      <p>{count}</p>
      <button onClick={() => dispatch({ type: "INCREMENT" })}>+</button>
    </>
  );
}

function AppRedux() {
  return (
    <Provider store={store}>
      <Counter />
    </Provider>
  );
}

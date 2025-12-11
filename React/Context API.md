# Context API

## Definition
- The **Context API** is a built-in feature in React for sharing data across the component tree without passing props manually at every level (avoids **prop drilling**).
- Introduced in React 16.3 as a simpler alternative to libraries like Redux for lightweight global state.

---

## How It Works
1. **Create Context** → `React.createContext(defaultValue)`
2. **Provider** → Wraps components and provides the context value.
3. **Consumer / useContext** → Any component can access the value.

---

## Why Context API is Useful
- Solves **prop drilling** (passing props through multiple nested components that don’t need them).
- Good for global data: theme, user authentication, language, settings.
- Lightweight compared to external state management libraries.

---

## Key Interview Points
- Context API works well for **lightweight global state**, but not always a replacement for Redux in large apps.
- Using too many contexts can lead to **performance issues** (re-rendering all consumers when value changes).
- In functional components, `useContext` is used instead of `<Context.Consumer>`.

---

## Code Examples

```jsx
// 1. Create Context
const ThemeContext = React.createContext("light");

// 2. Provide Context
function App() {
  return (
    <ThemeContext.Provider value="dark">
      <Toolbar />
    </ThemeContext.Provider>
  );
}

// 3a. Consume with Consumer
function Toolbar() {
  return (
    <ThemeContext.Consumer>
      {theme => <button className={theme}>Button with {theme} theme</button>}
    </ThemeContext.Consumer>
  );
}

// 3b. Consume with useContext (modern way)
function ThemedButton() {
  const theme = React.useContext(ThemeContext);
  return <button className={theme}>I am {theme}</button>;
}

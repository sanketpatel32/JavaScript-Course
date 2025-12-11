# Prop Drilling & Solutions

## Definition
- **Prop drilling** happens when you pass props through multiple intermediate components that don’t need them, just to deliver data to a deeply nested child.
- It leads to **verbose code**, makes maintenance harder, and tightly couples components.

---

## Example of Prop Drilling
- Imagine passing `user` data from `App` → `Parent` → `Child` → `GrandChild` even though only `GrandChild` needs it.
- Intermediate components are forced to accept and forward props unnecessarily.

---

## Why It’s a Problem
- Creates **cluttered code** (extra props everywhere).
- Makes refactoring harder (breaking intermediate components).
- Reduces reusability (components depend on props they don’t use).

---

## Solutions

### 1. Context API
- Provides a way to **share values globally** without prop drilling.
- Components can access data using `useContext`.
- Best for lightweight global state (theme, auth, user info).

### 2. State Management Libraries
- Tools like **Redux, Zustand, Recoil, MobX** help manage **complex global state**.
- Provide centralized stores for predictable state updates.

### 3. Component Composition
- Instead of drilling props, use **composition patterns** (e.g., children or render props).
- Pass only what’s needed to specific components.

---

## Key Interview Points
- Prop drilling is a **symptom of poor state placement** → solution is often to **lift state up** or use **context**.
- Context API is not always a replacement for Redux; use it for simple cases.
- Overusing Context can cause unnecessary re-renders (use memoization or splitting contexts).
- Interviewers often ask you to **compare Context vs Redux**.

---

## Code Examples

```jsx
// ❌ Prop Drilling Example
function App() {
  const user = { name: "Isha" };
  return <Parent user={user} />;
}
function Parent({ user }) {
  return <Child user={user} />;
}
function Child({ user }) {
  return <GrandChild user={user} />;
}
function GrandChild({ user }) {
  return <p>Hello, {user.name}</p>;
}

// ✅ Using Context API to Fix Prop Drilling
const UserContext = React.createContext();

function App() {
  const user = { name: "Isha" };
  return (
    <UserContext.Provider value={user}>
      <GrandChild />
    </UserContext.Provider>
  );
}

function GrandChild() {
  const user = React.useContext(UserContext);
  return <p>Hello, {user.name}</p>;
}

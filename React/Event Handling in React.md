# Event Handling in React

## Definition
- Event handling in React is similar to handling events in plain JavaScript but with some differences:
  - Events are wrapped in **SyntheticEvent**, a cross-browser wrapper that normalizes event behavior.
  - Event handlers are written in **camelCase** (`onClick`, `onChange`) instead of lowercase.
  - Instead of passing a string, you pass a **function reference**.

---

## Synthetic Events
- React wraps native browser events inside **SyntheticEvent** for consistency across browsers.
- SyntheticEvents are **pooled** (reused for performance). Accessing event properties asynchronously requires calling `event.persist()`.

---

## Event Delegation
- React does not attach event listeners to each DOM element.
- Instead, it uses **event delegation**: events bubble up to the root and are handled there.
- This reduces memory usage and improves performance.

---

## Key Interview Points
- Difference between React events vs native DOM events:
  - React uses **camelCase** and function handlers.
  - Native events use lowercase and strings (`onclick="handler()"`).
- Event handlers receive the SyntheticEvent object.
- Always pass a function, not a function call → `onClick={handleClick}` ✅, not `onClick={handleClick()}` ❌.
- You can still access native events via `event.nativeEvent`.

---

## Code Examples

```jsx
// Basic Click Event
function ClickButton() {
  function handleClick() {
    alert("Button clicked!");
  }

  return <button onClick={handleClick}>Click Me</button>;
}

// Passing Arguments to Event Handler
function GreetingButton() {
  function greet(name) {
    alert(`Hello, ${name}`);
  }

  return <button onClick={() => greet("Isha")}>Greet</button>;
}

// Synthetic Event Example
function InputLogger() {
  function handleChange(event) {
    console.log("SyntheticEvent:", event);
    console.log("NativeEvent:", event.nativeEvent);
  }

  return <input type="text" onChange={handleChange} />;
}

// Event Delegation Demonstration
function List() {
  function handleClick(e) {
    if (e.target.tagName === "LI") {
      alert(`Clicked on ${e.target.innerText}`);
    }
  }

  return (
    <ul onClick={handleClick}>
      <li>Item 1</li>
      <li>Item 2</li>
      <li>Item 3</li>
    </ul>
  );
}

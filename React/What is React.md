# What is React

## Definition
- React is a **JavaScript library** (not a framework) developed by Facebook for building user interfaces.
- It is **declarative** (you describe *what* the UI should look like, React figures out *how* to update the DOM).
- It is **component-based** (UI is split into small, reusable building blocks).
- Uses a **Virtual DOM** to efficiently update only the parts of the UI that change.

---

## Why React is Popular (Interview Angle)
- **Declarative UI**: You describe the UI, React handles updates automatically.
- **Component-based architecture**: Reusability, easier testing, and maintainability.
- **Virtual DOM**: Faster updates compared to direct DOM manipulation.
- **Unidirectional data flow**: Predictable and easier to debug.
- Large ecosystem and community (React Router, Redux, Next.js).

---

## Key Interview Points
- React is not an MVC framework — it only handles the **View layer**.
- Virtual DOM reduces costly operations on the real DOM.
- Declarative approach makes code more predictable than imperative DOM updates.
- React uses **reconciliation algorithm (diffing)** to find minimal changes needed in the real DOM.

---

## Code Examples

```jsx
// Declarative example (React decides how to update UI)
function App() {
  const [count, setCount] = React.useState(0);
  return (
    <div>
      <p>You clicked {count} times</p>
      <button onClick={() => setCount(count + 1)}>Click me</button>
    </div>
  );
}

// Imperative example (vanilla JS: manually update DOM)
let count = 0;
const button = document.getElementById("btn");
const display = document.getElementById("display");

button.addEventListener("click", () => {
  count++;
  display.textContent = `You clicked ${count} times`;
});

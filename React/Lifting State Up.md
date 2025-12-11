# Lifting State Up in React

## Definition
- **Lifting State Up** means moving state to the **closest common ancestor** of components that need to share it.
- Instead of duplicating state in multiple components, you keep it in the parent and pass it down via **props**.

---

## Why It’s Needed
- Keeps data **synchronized** across components.
- Avoids **duplicate state** and inconsistencies.
- Enables **parent-child communication** (child triggers state change → parent updates → changes flow down as props).

---

## Key Interview Points
- Data in React flows **unidirectionally** (top-down, parent → child).
- If two components need the same data → lift state to their **common ancestor**.
- Children notify parents using **callback functions** passed via props.
- Prevents “prop drilling hell” when combined with Context API.

---

## Example Use Cases
- A form input and a display component both need the same data.
- A search bar and a filtered list.
- Multiple components depending on a single piece of state (like theme, auth status).

---

## Code Examples

```jsx
// Lifting State Up Example: Parent manages state
function Parent() {
  const [text, setText] = React.useState("");

  return (
    <div>
      <InputComponent text={text} setText={setText} />
      <DisplayComponent text={text} />
    </div>
  );
}

// Child Component: Input updates state in parent
function InputComponent({ text, setText }) {
  return (
    <input
      value={text}
      onChange={(e) => setText(e.target.value)}
      placeholder="Type something..."
    />
  );
}

// Child Component: Display reads state from parent
function DisplayComponent({ text }) {
  return <p>You typed: {text}</p>;
}

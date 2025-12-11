# Forms in React

## Definition
- Forms are used in React to handle **user input** (text fields, checkboxes, radios, etc.).
- Unlike plain HTML, React keeps form data in **state**, making inputs predictable and easier to control.

---

## Controlled Components
- The **input value is controlled by React state**.
- Each keystroke updates state via `onChange`.
- Ensures React is the **single source of truth**.
- Common for validation, dynamic inputs, and handling form data.

---

## Uncontrolled Components
- Form data is handled by the **DOM itself**, not React.
- Access values using `refs` (`useRef` in functional components).
- Simpler setup, but less control.
- Useful for quick, simple forms or integrating with non-React code.

---

## useForm Libraries
- Manually managing forms can get verbose.
- Libraries like **React Hook Form**, **Formik**, and **Yup** help:
  - Reduce boilerplate code.
  - Provide built-in validation.
  - Handle large, complex forms efficiently.

---

## Key Interview Points
- Controlled vs uncontrolled is a **very common interview question**:
  - Controlled → React manages the value.
  - Uncontrolled → DOM manages the value.
- Controlled forms are preferred for validation-heavy apps.
- `useRef` lets you read DOM values without triggering re-renders.
- Libraries like React Hook Form improve performance by reducing unnecessary re-renders.

---

## Code Examples

```jsx
// Controlled Component
function ControlledForm() {
  const [name, setName] = React.useState("");

  const handleSubmit = (e) => {
    e.preventDefault();
    alert(`Submitted: ${name}`);
  };

  return (
    <form onSubmit={handleSubmit}>
      <input
        type="text"
        value={name}
        onChange={(e) => setName(e.target.value)}
      />
      <button type="submit">Submit</button>
    </form>
  );
}

// Uncontrolled Component with useRef
function UncontrolledForm() {
  const inputRef = React.useRef();

  const handleSubmit = (e) => {
    e.preventDefault();
    alert(`Submitted: ${inputRef.current.value}`);
  };

  return (
    <form onSubmit={handleSubmit}>
      <input type="text" ref={inputRef} />
      <button type="submit">Submit</button>
    </form>
  );
}

// Using React Hook Form
import { useForm } from "react-hook-form";

function HookFormExample() {
  const { register, handleSubmit } = useForm();
  const onSubmit = (data) => console.log(data);

  return (
    <form onSubmit={handleSubmit(onSubmit)}>
      <input {...register("username")} placeholder="Username" />
      <input {...register("email")} placeholder="Email" />
      <button type="submit">Submit</button>
    </form>
  );
}

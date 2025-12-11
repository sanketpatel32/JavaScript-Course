# Testing React

## Definition
- Testing in React ensures components render correctly, handle user interactions, and behave as expected.
- Common tools:
  - **Jest** → JavaScript testing framework (unit + integration tests).
  - **React Testing Library (RTL)** → Focuses on testing UI from the user’s perspective.
  - **Snapshot Testing** → Ensures UI does not change unexpectedly.

---

## Types of Testing

### 1. Unit Testing
- Tests small, isolated pieces of code (like a function or component).
- Example: checking if a button renders correctly.

### 2. Integration Testing
- Tests how multiple components work together.
- Example: ensuring a form updates state and submits data properly.

### 3. End-to-End (E2E) Testing
- Simulates real user interactions (tools: Cypress, Playwright).
- Example: filling a form, clicking submit, and checking result.

---

## Jest
- Comes preconfigured with Create React App.
- Supports assertions (`expect`), mocks, and coverage.
- Used for running tests (`npm test`).

### Example Syntax
```js
test("adds numbers correctly", () => {
  expect(2 + 2).toBe(4);
});
```

## React Testing Library (RTL)

- Tests components by interacting with them the way users would.
    
- Avoids testing implementation details.
    
- Common functions:
    
    - `render()` → renders a component.
        
    - `screen.getByText()` → queries elements.
        
    - `fireEvent` / `userEvent` → simulate user actions.
        

---

## Snapshot Testing

- Captures a “snapshot” of a component’s rendered output.
    
- Future test runs compare against the snapshot to detect unintended changes.
    
- Works best for **static components** (not frequently changing UI).
    

---

## Key Interview Points

- RTL is preferred over Enzyme because it tests behavior, not internals.
    
- Snapshot tests are quick but can become noisy if overused.
    
- Good tests should check **what the user sees and does**, not internal implementation.
    
- Jest is the test runner; RTL provides React-specific utilities.

```jsx
// Component
function Greeting({ name }) {
  return <h1>Hello, {name}</h1>;
}

// Unit Test with RTL
import { render, screen } from "@testing-library/react";
test("renders greeting", () => {
  render(<Greeting name="Isha" />);
  expect(screen.getByText("Hello, Isha")).toBeInTheDocument();
});

// Event Test
function Counter() {
  const [count, setCount] = React.useState(0);
  return (
    <div>
      <p>Count: {count}</p>
      <button onClick={() => setCount(c => c + 1)}>Increment</button>
    </div>
  );
}

import { fireEvent } from "@testing-library/react";
test("increments counter", () => {
  render(<Counter />);
  fireEvent.click(screen.getByText("Increment"));
  expect(screen.getByText("Count: 1")).toBeInTheDocument();
});

// Snapshot Test
import renderer from "react-test-renderer";
test("Greeting snapshot", () => {
  const tree = renderer.create(<Greeting name="Isha" />).toJSON();
  expect(tree).toMatchSnapshot();
});

```
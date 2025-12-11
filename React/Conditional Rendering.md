# Conditional Rendering in React

## Definition
- **Conditional rendering** means showing different UI based on conditions (state, props, or logic).
- React uses **JavaScript expressions** for conditions — no special template syntax like Angular or Vue.

---

## Common Patterns

### 1. Ternary Operator
- Most common approach for toggling between two UI elements.
- Syntax: `condition ? <A /> : <B />`

### 2. Logical AND (`&&`)
- Renders something only if the condition is true.
- Syntax: `condition && <Component />`

### 3. Early Return
- Return `null` or skip rendering entirely when condition isn’t met.

### 4. IIFE (Immediately Invoked Function Expression)
- Used for handling multiple conditions inline (less common in practice).

---

## Why It’s Important
- Forms the basis of **dynamic UIs** (authentication, feature flags, hiding/showing content).
- Interviewers often check if you know **ternary vs && vs return** usage.
- Knowing when to use each improves **readability and maintainability**.

---

## Key Interview Points
- React ignores `false`, `null`, `undefined` → useful for conditionals.
- Avoid using `0 && <div>` → renders `0` (gotcha question in interviews).
- Early returns make complex components easier to read.
- Ternary operator is preferred when you have **two branches** of UI.

---

## Code Examples

```jsx
// 1. Ternary Operator
function Greeting({ isLoggedIn }) {
  return <h1>{isLoggedIn ? "Welcome back!" : "Please log in"}</h1>;
}

// 2. Logical AND (&&)
function Notifications({ notifications }) {
  return (
    <div>
      {notifications.length > 0 && <p>You have {notifications.length} messages</p>}
    </div>
  );
}

// 3. Early Return
function Profile({ user }) {
  if (!user) return <p>Loading...</p>;
  return <h2>{user.name}</h2>;
}

// 4. IIFE
function RoleBasedUI({ role }) {
  return (
    <div>
      {(() => {
        if (role === "admin") return <AdminPanel />;
        if (role === "user") return <UserPanel />;
        return <Guest />;
      })()}
    </div>
  );
}

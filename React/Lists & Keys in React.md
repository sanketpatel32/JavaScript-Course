# Lists & Keys in React

## Definition
- Rendering **lists** in React is typically done using JavaScript’s `.map()` function.
- Each element in the list requires a **unique `key` prop** so React can track changes efficiently.

---

## Why Keys Are Important
- Keys help React’s **reconciliation algorithm** identify which items have changed, been added, or removed.
- Without keys, React may re-render unnecessarily, causing performance issues or incorrect UI updates.

---

## Rules for Keys
- Keys must be **unique among siblings** (not globally unique).
- Avoid using array index as a key if items can **reorder, add, or remove** (causes bugs).
- Best practice: use a **stable unique identifier** (e.g., `id`).

---

## Key Interview Points
- `.map()` is the most common way to render dynamic lists in React.
- Keys help React update only the changed item instead of re-rendering the whole list.
- If no key is given, React defaults to using array indices (acceptable only if the list is static).
- React may reuse DOM nodes if keys are not stable → leading to subtle bugs (e.g., incorrect input states).

---

## Code Examples

```jsx
// Basic List Rendering
function FruitsList() {
  const fruits = ["Apple", "Banana", "Cherry"];
  return (
    <ul>
      {fruits.map((fruit, index) => (
        <li key={index}>{fruit}</li> // not ideal, index used
      ))}
    </ul>
  );
}

// Using Unique Keys (Best Practice)
function UsersList() {
  const users = [
    { id: 1, name: "Isha" },
    { id: 2, name: "Sanket" },
    { id: 3, name: "Aarav" }
  ];

  return (
    <ul>
      {users.map(user => (
        <li key={user.id}>{user.name}</li> // stable unique key
      ))}
    </ul>
  );
}

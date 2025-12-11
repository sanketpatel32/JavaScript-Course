# React Best Practices

## Why Best Practices Matter
- Following best practices ensures React apps are **scalable, maintainable, and performant**.
- Interviewers often ask about this to test if you can work on **large, real-world projects**, not just small apps.

---

## Core Best Practices

### 1. Folder Structure
- Organize by **feature/module**, not by file type.
- Keep reusable components in a `components/` folder.
- Example structure:
src/  
components/  
Button/  
Button.jsx  
Button.css  
pages/  
Home/  
Home.jsx  
hooks/  
useFetch.js  
context/  
AuthContext.js

---

### 2. Naming Conventions
- Components → **PascalCase** (`UserProfile`, `NavBar`).
- Hooks → **camelCase with `use` prefix** (`useAuth`, `useFetch`).
- Files should match component names (`Button.jsx` for `<Button />`).

---

### 3. Reusable Components
- Create generic, reusable components (e.g., `<Button />`, `<Modal />`).
- Keep components **small and focused** → one responsibility per component.
- Use props effectively (`children`, `onClick`, etc.).

---

### 4. State Management
- Keep state **local** when possible.
- Use **lifting state up** or **Context API** to avoid prop drilling.
- For large apps, use **Redux/Zustand/Recoil**.

---

### 5. Performance Optimization
- Use `React.memo`, `useMemo`, `useCallback` where necessary.
- Lazy load routes and heavy components with `React.lazy` + `Suspense`.
- Use list virtualization for large lists (`react-window`).

---

### 6. Code Quality
- Avoid deeply nested components → break them into smaller ones.
- Don’t duplicate logic → use **custom hooks**.
- Use **PropTypes** or **TypeScript** for type safety.
- Write **tests** for critical components (Jest + React Testing Library).

---

### 7. UI & Accessibility
- Always use semantic HTML (`<button>`, `<label>`) for accessibility.
- Manage focus properly (especially in modals and forms).
- Use ARIA attributes where necessary.

---

## Key Interview Points
- Organize code by **feature, not file type** → scales better.
- Component reusability and separation of concerns is crucial.
- Performance optimizations should be **measured**, not blindly added.
- Type safety (TypeScript or PropTypes) is becoming standard.
- Accessibility is often overlooked but highly valued in interviews.

---

## Code Examples

```jsx
// Reusable Button Component
function Button({ children, onClick, type = "button" }) {
  return (
    <button type={type} onClick={onClick} className="btn">
      {children}
    </button>
  );
}

// Custom Hook for Fetching Data
function useFetch(url) {
  const [data, setData] = React.useState(null);

  React.useEffect(() => {
    fetch(url)
      .then(res => res.json())
      .then(json => setData(json));
  }, [url]);

  return data;
}

// Using the Hook
function Users() {
  const data = useFetch("https://jsonplaceholder.typicode.com/users");
  if (!data) return <p>Loading...</p>;
  return <ul>{data.map(user => <li key={user.id}>{user.name}</li>)}</ul>;
}

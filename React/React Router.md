# React Router

## Definition
- **React Router** is the standard library for routing in React applications.
- It allows building **Single Page Applications (SPA)** by handling navigation without full page reloads.
- Current version widely used: **React Router v6**.

---

## Core Concepts

### BrowserRouter
- A wrapper that enables routing in the app using HTML5 history API.

### Route
- Defines which component should render for a given URL path.
- In v6, uses `element` prop instead of `component`.

### Link
- Used to navigate between routes without reloading the page.
- Replaces `<a>` tag (which triggers full reload).

### useParams
- A hook to access **dynamic route parameters** (e.g., `/users/:id`).

### useNavigate
- A hook to programmatically navigate to different routes (replaces `useHistory` from v5).

---

## Why React Router is Important
- Makes React apps behave like multi-page apps while still being SPA.
- Improves **user experience** (faster navigation).
- Common interview questions focus on differences between `Link`, `a`, and how dynamic routes work.

---

## Key Interview Points
- `BrowserRouter` should wrap your app once (usually in `index.js` or `App.js`).
- `Route` in v6 uses `element={<Component />}`, not `component={}` (breaking change from v5).
- `Link` avoids full page reload → better SPA performance.
- `useParams` is used for **reading URL parameters**.
- `useNavigate` allows **imperative navigation** (e.g., after form submit, redirect).

---

## Code Examples

```jsx
// Basic Setup
import { BrowserRouter, Routes, Route, Link, useParams, useNavigate } from "react-router-dom";

function App() {
  return (
    <BrowserRouter>
      <nav>
        <Link to="/">Home</Link>
        <Link to="/about">About</Link>
        <Link to="/user/42">User 42</Link>
      </nav>

      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/about" element={<About />} />
        <Route path="/user/:id" element={<User />} />
      </Routes>
    </BrowserRouter>
  );
}

function Home() {
  return <h1>Home Page</h1>;
}

function About() {
  return <h1>About Page</h1>;
}

// useParams Example
function User() {
  const { id } = useParams();
  return <h2>User ID: {id}</h2>;
}

// useNavigate Example
function About() {
  const navigate = useNavigate();
  return (
    <div>
      <h1>About Page</h1>
      <button onClick={() => navigate("/")}>Go Home</button>
    </div>
  );
}

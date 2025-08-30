# Browser Storage (localStorage, sessionStorage, cookies)

## 🔹 Concept
Browsers provide multiple mechanisms for storing data on the client side.  
The three main ones are **localStorage**, **sessionStorage**, and **cookies**.

---

## 🔹 Key Points
### localStorage
- Stores key-value pairs as strings.
- Persistent across browser sessions (until explicitly cleared).
- Max size ≈ 5–10 MB.
- API: `setItem`, `getItem`, `removeItem`, `clear`.

### sessionStorage
- Similar to localStorage, but data persists only for the **session** (tab/window).
- Cleared when tab is closed.
- API is the same as localStorage.

### cookies
- Small pieces of data (≈ 4 KB).
- Sent automatically with every HTTP request.
- Can be set to expire at a specific date/time.
- Used for authentication (e.g., sessions, JWT tokens).
- Accessible via `document.cookie`.

---

## 🔹 Interview Traps
- ❌ Forgetting size limits → cookies ≈ 4KB vs local/sessionStorage ≈ 5MB+.  
- ❌ Confusing persistence → localStorage persists, sessionStorage ends with tab, cookies expire based on settings.  
- ❌ Forgetting cookies are sent to server automatically, while localStorage/sessionStorage stay client-side.  
- ❌ Storing sensitive data in localStorage (not secure, accessible via JS).  

---

## 🔹 Code Examples
```js
// localStorage
localStorage.setItem("username", "Alice");
console.log(localStorage.getItem("username")); // "Alice"
localStorage.removeItem("username");

// sessionStorage
sessionStorage.setItem("token", "abc123");
console.log(sessionStorage.getItem("token")); // "abc123"

// cookies (basic)
document.cookie = "theme=dark; expires=Fri, 31 Dec 2025 23:59:59 GMT; path=/";
console.log(document.cookie);

// parse cookies
function getCookie(name) {
  return document.cookie
    .split("; ")
    .find(row => row.startsWith(name + "="))
    ?.split("=")[1];
}
console.log(getCookie("theme")); // "dark"
```


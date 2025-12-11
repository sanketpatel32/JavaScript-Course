# React Project Folder Structure (Scalable / Enterprise Style)

src/
│
├── assets/              # Images, fonts, icons, global static files
│   ├── images/
│   └── icons/
│
├── components/          # Reusable UI components (buttons, inputs, modals)
│   ├── Button/
│   │   ├── Button.jsx
│   │   ├── Button.css
│   │   └── index.js
│   └── Navbar/
│       ├── Navbar.jsx
│       └── Navbar.css
│
├── pages/               # Page-level components (mapped to routes)
│   ├── Home/
│   │   ├── Home.jsx
│   │   └── Home.css
│   └── Dashboard/
│       ├── Dashboard.jsx
│       └── Dashboard.css
│
├── layouts/             # Common layouts (SidebarLayout, AuthLayout, etc.)
│   └── MainLayout.jsx
│
├── hooks/               # Custom React hooks
│   ├── useAuth.js
│   ├── useFetch.js
│   └── useToggle.js
│
├── context/             # Context API providers
│   ├── AuthContext.js
│   └── ThemeContext.js
│
├── store/               # State management (Redux, Zustand, Recoil, etc.)
│   └── index.js
│
├── services/            # API calls, external services
│   ├── api.js
│   └── authService.js
│
├── utils/               # Helper functions & constants
│   ├── validators.js
│   └── constants.js
│
├── routes/              # App routing configuration
│   └── AppRoutes.jsx
│
├── styles/              # Global styles (CSS, SCSS, Tailwind config)
│   └── global.css
│
├── App.jsx              # Root component
├── index.js             # Entry point (ReactDOM.createRoot)
└── setupTests.js        # Jest/RTL test setup

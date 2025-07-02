import { useState } from "react";
import RegistrationForm from "./components/RegistrationForm";
import LoginForm from "./components/LoginForm";
import IngestForm from "./components/IngestForm";
import QueryForm from "./components/QueryForm";

import "./App.css";

export default function App() {
  const [token, setToken] = useState(() => localStorage.getItem("token") || null);
  const [showRegister, setShowRegister] = useState(false);

  function handleLogin(t) {
    setToken(t);
    localStorage.setItem("token", t);
  }
  function handleLogout() {
    setToken(null);
    localStorage.removeItem("token");
  }

  if (!token) {
    return (
      <>
        <h1>Welcome!</h1>
        {showRegister ? (
          <>
            <RegistrationForm onRegistered={() => setShowRegister(false)} />
            <p>
              Already have an account?{" "}
              <button onClick={() => setShowRegister(false)}>Login</button>
            </p>
          </>
        ) : (
          <>
            <LoginForm onLogin={handleLogin} />
            <p>
              No account?{" "}
              <button onClick={() => setShowRegister(true)}>Register</button>
            </p>
          </>
        )}
      </>
    );
  }

  return (
    <div>
      <h1>Concert RAG App</h1>
      <button className="log-out" onClick={handleLogout}>Log out</button>
      <IngestForm />
      <hr />
      <QueryForm />
    </div>
  );
}
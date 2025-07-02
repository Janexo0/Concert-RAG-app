import { useState } from "react";
import { api } from "../api";

export default function RegistrationForm({ onRegistered }) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [msg, setMsg] = useState("");

  async function handleRegister(e) {
    e.preventDefault();
    setMsg("");
    try {
      await api.post("/auth/", { username, password });
      setMsg("Registration successful! You can now log in.");
      setUsername("");
      setPassword("");
      if (onRegistered) onRegistered();
    } catch {
      setMsg("Registration failed.");
    }
  }

  return (
    <form onSubmit={handleRegister}>
      <h2>Register</h2>
      <input
        className="login-input"
        value={username}
        onChange={e => setUsername(e.target.value)}
        placeholder="Username"
        autoComplete="username"
      />
      <input
        className="login-input"
        value={password}
        onChange={e => setPassword(e.target.value)}
        type="password"
        placeholder="Password"
        autoComplete="new-password"
      />
      <button type="submit">Register</button>
      {msg && <div>{msg}</div>}
    </form>
  );
}
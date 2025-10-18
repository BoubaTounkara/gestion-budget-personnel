// App.jsx
import { BrowserRouter, Routes, Route, Navigate, Link } from "react-router-dom";
import Register from "./components/Register";
import Login from "./components/Login";
import ForgotPassword from "./components/ForgotPassword";
import ResetPassword from "./components/ResetPassword";
import Dashboard from "./components/Dashboard";

const link = { color:"#fff", marginRight:12, textDecoration:"none" };

export default function App() {
  return (
    <BrowserRouter>
      <nav style={{ padding:12, background:"#0f172a" }}>
        <Link to="/" style={link}>Inscription</Link>
        <Link to="/login" style={link}>Login</Link>
        <Link to="/forgot" style={link}>Mot de passe oublié</Link>
        <Link to="/dashboard" style={link}>Dashboard</Link>
      </nav>

      <Routes>
        {/* Page d’accueil */}
        <Route path="/" element={<Register />} />
        {/* Alias en minuscule ET majuscule */}
        <Route path="/register" element={<Register />} />
        <Route path="/Register" element={<Navigate to="/register" replace />} />

        {/* Auth */}
        <Route path="/login" element={<Login />} />
        <Route path="/forgot" element={<ForgotPassword />} />
        <Route path="/reset" element={<ResetPassword />} />

        {/* Après connexion */}
        <Route path="/dashboard" element={<Dashboard />} />

        {/* Inconnues → /register */}
        <Route path="*" element={<Navigate to="/register" replace />} />
      </Routes>
    </BrowserRouter>
  );
}

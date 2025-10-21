import React, { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

// Hash SHA-256 côté front (simulation pour la démo)
async function hashPassword(plain) {
  const enc = new TextEncoder().encode(plain);
  const buf = await window.crypto.subtle.digest("SHA-256", enc);
  const arr = Array.from(new Uint8Array(buf));
  return arr.map(b => b.toString(16).padStart(2, "0")).join("");
}

export default function Login() {
  const [email, setEmail] = useState("");
  const [pwd, setPwd] = useState("");
  const [error, setError] = useState("");
  const [success, setSuccess] = useState(false);
  const navigate = useNavigate();

  useEffect(() => {
    setEmail(""); setPwd(""); setError(""); setSuccess(false);
  }, []);

  const onSubmit = async (e) => {
    e.preventDefault();
    setError(""); setSuccess(false);

    // petites validations
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.trim())) {
      setError("Veuillez entrer un email valide.");
      return;
    }
    if (!pwd) {
      setError("Veuillez entrer votre mot de passe.");
      return;
    }

    const users = JSON.parse(localStorage.getItem("users") || "[]");
    const user = users.find(u => u.email === email.trim().toLowerCase());
    if (!user) {
      setError("Identifiants invalides.");
      return;
    }

    // si l'utilisateur a été créé avec Register mis à jour, on a passwordHash
    if (!user.passwordHash) {
      setError("Ce compte a été créé avant la mise à jour du système. Veuillez recréer le compte depuis la page d’inscription.");
      return;
    }

    const inputHash = await hashPassword(pwd);
    if (user.passwordHash !== inputHash) {
      setError("Identifiants invalides.");
      return;
    }

    // Connexion réussie : on ouvre une session (simulation front)
    const session = { email: user.email, loginAt: Date.now() };
    localStorage.setItem("session", JSON.stringify(session));
    setSuccess(true);

    // Redirection vers Dashboard après un léger délai
    setTimeout(() => navigate("/dashboard"), 600);
  };

  return (
    <div style={styles.page}>
      <div style={styles.card}>
        <h2 style={styles.title}>Se connecter 🔐</h2>
        <p style={styles.subtitle}>Entrez vos identifiants</p>

        <form onSubmit={onSubmit} style={styles.form} autoComplete="off">
          <div style={styles.field}>
            <label style={styles.label}>Email</label>
            <input
              style={styles.input}
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="exemple@mail.com"
              autoComplete="off"
            />
          </div>

          <div style={styles.field}>
            <label style={styles.label}>Mot de passe</label>
            <input
              style={styles.input}
              type="password"
              value={pwd}
              onChange={(e) => setPwd(e.target.value)}
              placeholder="********"
              autoComplete="current-password"
            />
          </div>

          {error && <div style={styles.error} aria-live="polite">{error}</div>}
          {success && <div style={styles.success} aria-live="polite">Connexion réussie ✅</div>}

          <button type="submit" style={styles.button}>Se connecter</button>
          // ...dans le return de Login.jsx, juste sous le bouton:
<button type="submit" style={styles.button}>Se connecter</button>

<div style={{ marginTop: 12 }}>
  <a href="/forgot" style={{ color: "#2563eb", textDecoration: "none" }}>
    Mot de passe oublié ?
  </a>
</div>

        </form>
      </div>
    </div>
  );
}

const styles = {
  page: { minHeight: "100vh", display: "flex", justifyContent: "center", alignItems: "center", background: "linear-gradient(135deg,#0f172a,#1e293b)", padding: 20 },
  card: { background: "#fff", padding: 36, borderRadius: 16, width: "100%", maxWidth: 420, boxShadow: "0 12px 40px rgba(0,0,0,.25)", textAlign: "center" },
  title: { marginBottom: 8, fontSize: 26, fontWeight: 700, color: "#1e293b" },
  subtitle: { marginBottom: 20, fontSize: 15, color: "#64748b" },
  form: { textAlign: "left" },
  field: { marginBottom: 16 },
  label: { display: "block", marginBottom: 6, color: "#334155", fontWeight: 600 },
  input: { width: "100%", padding: 12, borderRadius: 10, border: "1px solid #cbd5e1", background: "#f8fafc", color: "#1e293b", fontSize: 15 },
  button: { width: "100%", padding: 12, background: "#2563eb", color: "#fff", border: "none", borderRadius: 10, fontWeight: 600, cursor: "pointer" },
  error: { color: "#dc2626", marginTop: 6, fontSize: 13 },
  success: { color: "#16a34a", marginTop: 8, fontSize: 14, fontWeight: 600 }
};

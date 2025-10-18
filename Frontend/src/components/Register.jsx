import React, { useState, useEffect } from "react";

export default function Register() {
  
  const [lastName, setLastName] = useState("");   
  const [firstName, setFirstName] = useState(""); 
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirm, setConfirm] = useState("");
  const [errors, setErrors] = useState({});
  const [success, setSuccess] = useState(false);
  const [users, setUsers] = useState([]);

  
  useEffect(() => {
    const raw = localStorage.getItem("users");
    setUsers(raw ? JSON.parse(raw) : []);

    // ✅ Vider tous les champs au chargement
    setLastName("");
    setFirstName("");
    setEmail("");
    setPassword("");
    setConfirm("");
    setSuccess(false);
    setErrors({});
  }, []);

  
  const nameRegex = /^[A-Za-zÀ-ÖØ-öø-ÿ' -]{2,}$/; 
  const strongPass =
    /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&~#^+=._-]).{8,}$/;

  const handleSubmit = (e) => {
    e.preventDefault();
    const errs = {};

    // Nom / Prénom
    if (!nameRegex.test(lastName.trim()))
      errs.lastName = "Nom invalide (min. 2 lettres).";
    if (!nameRegex.test(firstName.trim()))
      errs.firstName = "Prénom invalide (min. 2 lettres).";

    // Email
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email))
      errs.email = "Veuillez entrer une adresse email valide.";

    // Mot de passe
    if (!strongPass.test(password))
      errs.password =
        "Mot de passe trop faible (8+ car., 1 maj, 1 min, 1 chiffre, 1 spécial).";

    if (password !== confirm)
      errs.confirm = "Les mots de passe ne correspondent pas.";

    // Email unique 
    const exists = users.some(
      (u) => u.email.trim().toLowerCase() === email.trim().toLowerCase()
    );
    if (exists) errs.emailUnique = "Cet email est déjà utilisé.";

    setErrors(errs);

    if (Object.keys(errs).length === 0) {
      const next = [
        ...users,
        {
          lastName: lastName.trim(),
          firstName: firstName.trim(),
          email: email.trim().toLowerCase(),
        },
      ];
      setUsers(next);
      localStorage.setItem("users", JSON.stringify(next));

      setSuccess(true);

      
      setLastName("");
      setFirstName("");
      setEmail("");
      setPassword("");
      setConfirm("");
    } else {
      setSuccess(false);
    }
  };

  return (
    <div style={styles.page}>
      <div style={styles.card}>
        <h2 style={styles.title}>Créer un compte ✨</h2>
        <p style={styles.subtitle}>Remplissez les champs pour vous inscrire</p>

        <form onSubmit={handleSubmit} style={styles.form} autoComplete="off">
          {/* NOM */}
          <div style={styles.field}>
            <label style={styles.label}>Nom</label>
            <input
              style={styles.input}
              type="text"
              placeholder=""
              value={lastName}
              onChange={(e) => setLastName(e.target.value)}
              autoComplete="off"
            />
            {errors.lastName && (
              <div style={styles.error}>{errors.lastName}</div>
            )}
          </div>

          {/* PRÉNOM */}
          <div style={styles.field}>
            <label style={styles.label}>Prénom</label>
            <input
              style={styles.input}
              type="text"
              placeholder=""
              value={firstName}
              onChange={(e) => setFirstName(e.target.value)}
              autoComplete="off"
            />
            {errors.firstName && (
              <div style={styles.error}>{errors.firstName}</div>
            )}
          </div>

          {/* EMAIL */}
          <div style={styles.field}>
            <label style={styles.label}>Adresse email</label>
            <input
              style={styles.input}
              type="email"
              placeholder="exemple@mail.com"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              autoComplete="off"
            />
            {errors.email && <div style={styles.error}>{errors.email}</div>}
            {errors.emailUnique && (
              <div style={styles.error}>{errors.emailUnique}</div>
            )}
          </div>

          {/* MOT DE PASSE */}
          <div style={styles.field}>
            <label style={styles.label}>Mot de passe</label>
            <input
              style={styles.input}
              type="password"
              placeholder=""
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              autoComplete="new-password"
            />
            <p style={styles.hint}>
              🔐 Min. 8 caractères, 1 maj, 1 min, 1 chiffre, 1 spécial.
            </p>
            {errors.password && (
              <div style={styles.error}>{errors.password}</div>
            )}
          </div>

          {/* CONFIRMATION */}
          <div style={styles.field}>
            <label style={styles.label}>Confirmer le mot de passe</label>
            <input
              style={styles.input}
              type="password"
              placeholder=""
              value={confirm}
              onChange={(e) => setConfirm(e.target.value)}
              autoComplete="new-password"
            />
            {errors.confirm && <div style={styles.error}>{errors.confirm}</div>}
          </div>

          <button type="submit" style={styles.button}>
            Créer mon compte 🚀
          </button>

          {success && (
            <div style={styles.success}>
              ✅ Compte créé avec succès .
            </div>
          )}
        </form>
      </div>
    </div>
  );
}

const styles = {
  page: {
    minHeight: "100vh",
    width: "100%",
    display: "flex",
    justifyContent: "center",
    alignItems: "center",
    background: "linear-gradient(135deg, #0f172a, #1e293b)",
    padding: "20px",
  },
  card: {
    background: "#fff",
    padding: "40px",
    borderRadius: "16px",
    width: "100%",
    maxWidth: "480px",
    boxShadow: "0 12px 40px rgba(0,0,0,0.3)",
    textAlign: "center",
  },
  title: {
    marginBottom: "8px",
    fontSize: "28px",
    fontWeight: "700",
    color: "#1e293b",
  },
  subtitle: {
    marginBottom: "25px",
    fontSize: "16px",
    color: "#64748b",
  },
  form: { textAlign: "left" },
  field: { marginBottom: "18px" },
  label: {
    fontWeight: 600,
    marginBottom: 6,
    display: "block",
    color: "#334155",
  },
  input: {
    width: "100%",
    padding: "14px",
    borderRadius: "10px",
    border: "1px solid #cbd5e1",
    fontSize: "15px",
    outline: "none",
    background: "#f8fafc",
    color: "#1e293b", // ✅ Texte foncé pour la saisie
    transition: "0.2s",
  },
  hint: { fontSize: 12, color: "#64748b", marginTop: 6 },
  button: {
    width: "100%",
    padding: "14px",
    background: "#2563eb",
    color: "#fff",
    fontSize: "16px",
    fontWeight: 600,
    border: "none",
    borderRadius: "10px",
    cursor: "pointer",
    marginTop: 6,
  },
  error: { color: "#dc2626", fontSize: 13, marginTop: 5 },
  success: {
    marginTop: 15,
    color: "#16a34a",
    fontWeight: 600,
    fontSize: 15,
    textAlign: "center",
  },
};

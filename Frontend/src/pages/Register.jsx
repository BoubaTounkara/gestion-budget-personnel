import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import { registerUser } from "../services/auth/serviceRegister";
import "../assets/public/Register.css";
import "bootstrap/dist/css/bootstrap.min.css";

export default function Register() {
  const [nom, setNom] = useState("");
  const [prenom, setPrenom] = useState("");
  const [dateNaissance, setDateNaissance] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirm, setConfirm] = useState("");
  const [message, setMessage] = useState("");
  const [type, setType] = useState("");
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setMessage("");
    setType("");

    if (password !== confirm) {
      setMessage("Les mots de passe ne correspondent pas ❌");
      setType("error");
      return;
    }

    try {
      const data = await registerUser(email, password, nom, prenom, dateNaissance);
      setMessage(data.message || "Compte créé avec succès 🎉");
      setType("success");
      setTimeout(() => navigate("/login"), 1200);
    } catch (err) {
      setMessage(err.message || "Erreur lors de l’inscription ⚠️");
      setType("error");
    }
  };

  return (
    <div className="register-wrapper d-flex align-items-center justify-content-center">
      <div className="register-container shadow-lg">
        <div className="text-center mb-4">
          <h2 className="fw-bold text-success">Créer un compte ✨</h2>
          <p className="text-muted">Remplissez les informations ci-dessous</p>
        </div>

        <form onSubmit={handleSubmit}>
          <div className="row">
            <div className="col-md-6 mb-3">
              <label className="form-label fw-semibold text-dark">Nom</label>
              <input
                type="text"
                className="form-control"
                placeholder="Dupont"
                value={nom}
                onChange={(e) => setNom(e.target.value)}
                required
              />
            </div>

            <div className="col-md-6 mb-3">
              <label className="form-label fw-semibold text-dark">Prénom</label>
              <input
                type="text"
                className="form-control"
                placeholder="Jean"
                value={prenom}
                onChange={(e) => setPrenom(e.target.value)}
                required
              />
            </div>
          </div>

          <div className="mb-3">
            <label className="form-label fw-semibold text-dark">Date de naissance</label>
            <input
              type="date"
              className="form-control"
              value={dateNaissance}
              onChange={(e) => setDateNaissance(e.target.value)}
              required
            />
          </div>

          <div className="mb-3">
            <label className="form-label fw-semibold text-dark">Adresse email</label>
            <input
              type="email"
              className="form-control"
              placeholder="exemple@mail.com"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
            />
          </div>

          <div className="mb-3">
            <label className="form-label fw-semibold text-dark">Mot de passe</label>
            <input
              type="password"
              className="form-control"
              placeholder="********"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />
            <small className="text-muted">
              🔒 8+ caractères, 1 majuscule, 1 chiffre, 1 symbole.
            </small>
          </div>

          <div className="mb-3">
            <label className="form-label fw-semibold text-dark">
              Confirmer le mot de passe
            </label>
            <input
              type="password"
              className="form-control"
              placeholder="********"
              value={confirm}
              onChange={(e) => setConfirm(e.target.value)}
              required
            />
          </div>

          {message && (
            <div
              className={`alert mt-3 ${
                type === "success" ? "alert-success" : "alert-danger"
              }`}
              role="alert"
            >
              {message}
            </div>
          )}

          <button type="submit" className="btn btn-success w-100 mt-3">
            S’inscrire
          </button>

          <div className="text-center mt-3">
            <p className="text-muted mb-0">
              Déjà un compte ?{" "}
              <a href="/login" className="link-green text-decoration-none fw-semibold">
                Se connecter
              </a>
            </p>
          </div>
        </form>
      </div>
    </div>
  );
}

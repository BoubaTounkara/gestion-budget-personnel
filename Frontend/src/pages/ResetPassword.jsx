import React, { useState, useMemo } from "react";
import { useSearchParams, useNavigate } from "react-router-dom";
import { resetPassword } from "../services/auth/serviceResetPassword";
import "../assets/public/ResetPassword.css";
import "bootstrap/dist/css/bootstrap.min.css";

export default function ResetPassword() {
  const [searchParams] = useSearchParams();
  const token = useMemo(() => searchParams.get("token") || "", [searchParams]);

  const [password, setPassword] = useState("");
  const [confirm, setConfirm] = useState("");
  const [message, setMessage] = useState("");
  const [type, setType] = useState("");
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setMessage("");
    setType("");

    if (!token) {
      setMessage("Lien invalide ou expiré ❌");
      setType("error");
      return;
    }

    if (password !== confirm) {
      setMessage("Les mots de passe ne correspondent pas ❌");
      setType("error");
      return;
    }

    try {
      const data = await resetPassword(token, password);
      setMessage(data.message || "Mot de passe mis à jour avec succès ✅");
      setType("success");

      setTimeout(() => navigate("/login"), 1200);
    } catch (err) {
      setMessage(err.message || "Erreur lors de la réinitialisation du mot de passe ⚠️");
      setType("error");
    }
  };

  return (
    <div className="reset-wrapper d-flex align-items-center justify-content-center">
      <div className="reset-container shadow-lg">
        <div className="text-center mb-4">
          <h2 className="fw-bold text-success">Réinitialiser le mot de passe 🔑</h2>
          <p className="text-muted">
            Entrez votre nouveau mot de passe pour continuer.
          </p>
        </div>

        <form onSubmit={handleSubmit}>
          <div className="mb-3">
            <label className="form-label fw-semibold text-dark">Nouveau mot de passe</label>
            <input
              type="password"
              className="form-control"
              placeholder="********"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />
            <small className="text-muted">
              🔐 8+ caractères, 1 majuscule, 1 chiffre, 1 symbole.
            </small>
          </div>

          <div className="mb-3">
            <label className="form-label fw-semibold text-dark">Confirmer le mot de passe</label>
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
            Valider
          </button>

          <div className="text-center mt-3">
            <a href="/forgot" className="link-green text-decoration-none fw-semibold">
              Refaire une demande
            </a>
          </div>
        </form>
      </div>
    </div>
  );
}
